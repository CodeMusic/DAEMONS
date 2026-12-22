#!/usr/bin/env python3
"""python3 tools/test_syncup.py -- T-835: a Field's SyncUp, from a slice of the export (no Redmine, no site, no voice)."""
import datetime
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import syncup as su  # noqa: E402
import testhome  # noqa: E402
import tickets as tk  # noqa: E402


def setUpModule():
    testhome.environ(DAEMONS_ORG="first")   # the org as first named, never the site's (T-911)


D = datetime.date


def issue(key, lane, status, title, closed=None, blocked=None):
    return {"id": int(key.split("-")[1]), "subject": f"{key} {title}", "status": {"name": status},
            "assigned_to": {"name": f"Lane {lane}"} if lane else None, "closed_on": closed,
            "custom_fields": [{"name": "Ticket", "value": key}, {"name": "Blocked on", "value": blocked}]}


ISSUES = [
    issue("T-1", "game", "In progress", "the pier: its boards, redrawn"),
    issue("T-2", "game", "Closed", "a fix -- older", closed="2026-12-14T23:00:00Z"),
    issue("T-3", "game", "Closed", "the bridge, rebuilt", closed="2026-12-15T09:00:00Z"),
    issue("T-4", "game", "Closed", "too late", closed="2026-12-16T09:00:00Z"),
    issue("T-5", "art", "In progress", "a sprite (DRAFT)", blocked="T-1"),
    issue("T-6", "audio", "Awaiting Feedback", "which key"),
    issue("T-7", "story", "Backlog", "not yet"),
    issue("T-8", None, "In progress", "nobody's"),
]


class SyncUp(unittest.TestCase):
    def test_week_and_day(self):
        cy = tk.frm_named("R2C1F")                             # 21 Dec 2026 - 3 Jan 2027, from a Monday
        self.assertEqual(su.week_day(D(2026, 12, 21), cy), (1, 1))
        self.assertEqual(su.week_day(D(2026, 12, 27), cy), (1, 0))   # Sunday is 0, still the first week
        self.assertEqual(su.week_day(D(2026, 12, 28), cy), (2, 1))

    def test_clockwise_from_the_conductor(self):
        self.assertEqual(su.seats("Worlds", "audio"), ["audio", "art", "game", "story"])
        self.assertEqual(su.seats("Worlds"), ["game", "story", "audio", "art"])
        self.assertEqual(su.seats("Worlds", "app"), ["game", "story", "audio", "art"])

    def test_what_each_lane_says(self):
        cy = tk.frm_named("R1C3H")
        s = su.make(ISSUES, "Worlds", D(2026, 12, 16), cy, "game", since=D(2026, 12, 15))
        self.assertEqual((s["cycle"], s["week"], s["day"], s["since"]), ("R1C3H", 1, 3, "2026-12-15"))
        by = {x["lane"]: x for x in s["seats"]}
        self.assertEqual([x["lane"] for x in s["seats"]], ["game", "story", "audio", "art"])
        self.assertTrue(by["game"]["conductor"])
        self.assertEqual([r["id"] for r in by["game"]["working"]], ["T-1"])
        self.assertEqual([r["id"] for r in by["game"]["finished"]], ["T-3"])     # not before since, nor on the day
        self.assertEqual([t["text"] for t in by["game"]["lines"]],
                         ["I'm working on the pier.", "Since we last met I finished the bridge.", "Nothing is blocking me."])
        self.assertEqual(by["art"]["blocked"], [{"id": "T-5", "title": "a sprite (DRAFT)", "on": "T-1"}])
        self.assertEqual(by["art"]["working"], [])
        self.assertIn("waiting on T-1", by["art"]["lines"][-1]["text"])
        self.assertEqual(by["audio"]["blocked"][0]["on"], "an answer")
        self.assertEqual([t["text"] for t in by["story"]["lines"]], ["Nothing in progress for the story lane today, so I'll pass."])
        self.assertEqual(s["hands"], [{"presenter": "art", "by": "game", "kind": "unblock", "about": "T-5", "at": 1,
                                       "why": "art is blocked on T-1, which is game's", "rounds": [], "parked": False}])

    def test_kudos_and_similar_work_and_at_most_two(self):
        issues = [issue("T-10", "game", "Closed", "the harbour lights", closed="2026-12-15T10:00:00Z"),
                  issue("T-11", "art", "In progress", "harbour lights art", blocked="T-10"),
                  issue("T-12", "audio", "Backlog", "the harbour lights sound"),
                  issue("T-13", "story", "Backlog", "a ferry timetable")]
        s = su.make(issues, "Worlds", D(2026, 12, 16), tk.frm_named("R1C3H"), "game", since=D(2026, 12, 15))
        at_game = [(h["by"], h["kind"]) for h in s["hands"] if h["presenter"] == "game"]
        self.assertEqual(at_game, [("art", "kudos"), ("audio", "similar work")])   # two at most, kudos first

    def test_an_exchange_of_three_rounds_at_most_else_parked(self):
        hand = {"presenter": "art", "by": "game", "kind": "unblock", "about": "T-5", "why": "x", "rounds": [], "parked": False}
        said = "game: I can look.\nart: Thanks.\nsomeone: not them\ngame: Done by noon.\nart: Good.\nPARKED\ngame: never"
        h = su.talk(dict(hand), "a sprite", lambda system, user: said)
        self.assertEqual(len(h["rounds"]), 2)
        self.assertTrue(h["parked"])
        self.assertEqual(h["rounds"][0], [{"speaker": "game", "text": "I can look."}, {"speaker": "art", "text": "Thanks."}])
        many = "\n".join("game: q%d\nart: a%d" % (k, k) for k in range(5))
        h = su.talk(dict(hand), "a sprite", lambda system, user: many)
        self.assertEqual((len(h["rounds"]), h["parked"]), (3, True))
        h = su.talk(dict(hand), "a sprite", lambda system, user: "game: q\nart: settled")
        self.assertEqual((len(h["rounds"]), h["parked"]), (1, False))

    def test_a_parked_talk_between_daemons_opens_a_consult(self):   # T-837
        class R:
            def __init__(self, code, err=""):
                self.returncode, self.stderr, self.stdout = code, err, ""
        ran = []
        sync = {"field": "Worlds", "cycle": "R2C1F", "week": 1, "day": 2, "hands": [
            {"presenter": "art", "by": "game", "kind": "unblock", "about": "T-5", "why": "x", "parked": True,
             "rounds": [[{"speaker": "game", "text": "Can I\nhelp?"}, {"speaker": "art", "text": "Maybe."}]]},
            {"presenter": "art", "by": "story", "kind": "kudos", "about": "T-3", "why": "x", "parked": True, "rounds": []},
            {"presenter": "art", "by": "audio", "kind": "idea", "about": "T-6", "why": "x", "parked": False, "rounds": []},
            {"presenter": "game", "by": "art", "kind": "similar work", "about": "T-1", "why": "x", "parked": True, "rounds": []}]}
        su.park(sync, lambda cmd: (ran.append(cmd), R(0) if "T-5" in cmd else R(1, "T-1 is Closed"))[1])
        self.assertEqual([c[c.index("consult") + 1] for c in ran], ["T-5", "T-1"])   # kudos need no answer; unparked stays
        first = ran[0]
        self.assertEqual(first[first.index("--lane") + 1:first.index("--lane") + 4], ["game", "--to", "art"])
        self.assertEqual(first[first.index("--question") + 1], "Can I help?")
        self.assertNotIn("\n", first[first.index("--think") + 1])
        self.assertIn("game: Can I help? / art: Maybe.", first[first.index("--think") + 1])
        self.assertEqual(sync["hands"][0]["consult"], "T-5")
        self.assertNotIn("consult", sync["hands"][3])
        su.park(sync, lambda cmd: (ran.append(cmd), R(0))[1])   # once only
        self.assertEqual(len(ran), 3)

    def test_many_are_counted(self):
        rows = [{"id": f"T-{k}", "title": f"thing {k}"} for k in range(5)]
        self.assertEqual(su.listed(rows), "thing 0, thing 1, thing 2 and 2 more")
        self.assertEqual(su.listed(rows[:1]), "thing 0")

    def test_the_working_day_before(self):
        weekdays = lambda d: d.isoweekday() <= 5
        self.assertEqual(su.previous_working_day(D(2026, 12, 21), weekdays), D(2026, 12, 18))   # Monday: the Friday
        self.assertEqual(su.previous_working_day(D(2026, 12, 22), lambda d: True), D(2026, 12, 21))

    def test_written_where_the_site_reads_it_and_kept(self):
        with tempfile.TemporaryDirectory() as t:
            export = Path(t) / "export.json"
            export.write_text(json.dumps({"projects": {"daemons": {"issues": ISSUES, "versions": []}}}))
            was = su.ROOT
            su.ROOT = Path(t)
            try:
                args = ["--day", "2026-12-16", "--field", "worlds", "--offline", "--export", str(export), "--write"]
                self.assertEqual(su.main(args), 0)
                p = Path(t) / "FRM" / "R1C3H Horizon" / "syncups" / "Worlds" / "W1D3.json"
                got = json.loads(p.read_text())
                self.assertEqual(got["field"], "Worlds")
                self.assertTrue(got["draft"])
                p.write_text(json.dumps({**got, "edited": True}))
                su.main(args)                                   # a day's file is kept
                self.assertTrue(json.loads(p.read_text())["edited"])
                su.main(args + ["--again"])
                self.assertNotIn("edited", json.loads(p.read_text()))
            finally:
                su.ROOT = was


if __name__ == "__main__":
    unittest.main()
