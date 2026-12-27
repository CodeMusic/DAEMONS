#!/usr/bin/env python3
"""T-897: what counts, what tickets.py writes for Waysteps, links and a QA set, and whom THE METRONOME wakes for them."""
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gameplan as g  # noqa: E402
import metronome as m  # noqa: E402
import resonance  # noqa: E402
import testhome  # noqa: E402
import tickets as tk  # noqa: E402
import waysteps as w  # noqa: E402


def setUpModule():
    testhome.isolate()   # a home of its own, only while this file's tests run (T-910)
    testhome.environ(DAEMONS_ORG="first")   # the org as first named, never the site's (T-911)


F = {"Ticket": 1, "Testing": 106, "Estimate": 107, "Quest": 104, "Goal": 103, "Revolution": 105, w.OF: 110, w.TWIN: 111, w.TESTS: 112}
CYCLE = "R1C3H"


def issue(key, status="In progress", lane="game", version=CYCLE, **more):
    fields = {"Ticket": key, w.OF: more.pop("of", None), w.TESTS: more.pop("tests", None), **more.pop("fields", {})}
    return {"id": int(key[2:]), "subject": f"{key} about it", "status": {"name": status}, "updated_on": "2026-12-18T10:00:00Z", "description": "",
            "assigned_to": {"id": 6, "name": f"Lane {lane}"} if lane else None, "fixed_version": {"name": version} if version else None,
            "custom_fields": [{"name": n, "value": v} for n, v in fields.items()], **more}


class Counting(unittest.TestCase):
    """EUDAIMONIA's test/waysteps.test.ts holds the same cases for its own copy of the rule."""

    def test_nearest(self):
        self.assertEqual([w.nearest(x) for x in ([3], [3, 8], [2, 8], [1, 2], [21, 21], [13, 21])], ["3", "5", "5", "2", "21", "21"])

    def test_a_challenge_or_its_waysteps(self):
        rows = [("T-1", "In progress", None, "8"), ("T-2", "Backlog", "T-1", None), ("T-3", "Done", "T-1", None), ("T-9", "Backlog", None, None)]
        self.assertEqual(w.counted(rows), {"T-1": (True, "8"), "T-2": (False, None), "T-3": (False, None), "T-9": (True, None)})
        rows[2] = ("T-3", "Done", "T-1", "3")
        self.assertEqual(w.counted(rows), {"T-1": (False, "8"), "T-2": (True, "3"), "T-3": (True, "3"), "T-9": (True, None)})
        rows[2] = ("T-3", "Cancelled", "T-1", "3")   # set aside: as if it were not there
        self.assertEqual([w.counted(rows)[k][0] for k in ("T-1", "T-2")], [True, False])
        self.assertEqual(w.counted([("T-2", "Backlog", "T-77", "2")]), {"T-2": (True, "2")})

    def test_tempo_counts_it_once(self):
        def closed(key, **more):
            return resonance.Ticket({**issue(key, "Done", **more), "created_on": "2026-12-01T00:00:00Z", "closed_on": "2026-12-16T00:00:00Z"}, {}, {})
        tix = resonance.once([closed("T-1"), closed("T-2", of="T-1"), closed("T-3", of="T-1"), closed("T-4")])
        now = resonance.utc("2026-12-18T00:00:00Z")
        self.assertEqual(resonance.tempo_weeks(tix, now)[-1]["tickets"], ["T-1", "T-4"])


class Plan(unittest.TestCase):
    def plan(self, its, steps, **f):
        return {"fields": [{"name": "Worlds", "by": "points", "tempo": 1, "room": 5, "typical": 3, **f}], "cycle": "R2C2F", "tickets": g.once(its, steps)}

    def t(self, key, own=None, held=False, **votes):
        return {"id": key, "title": key, "lane": "game", "field": "Worlds", "held": held, "own": own, "votes": votes}

    def steps(self, *rows):
        return [(k, s, "T-1", e) for k, s, e in rows]

    def test_an_estimated_challenge_takes_its_steps_with_it(self):
        p = self.plan([self.t("T-1", "5"), self.t("T-2"), self.t("T-3"), self.t("T-4", "5")], self.steps(("T-2", "Backlog", None), ("T-3", "Backlog", None)))
        self.assertEqual([t.get("in") for t in p["tickets"]], [None, "T-1", "T-1", None])
        self.assertEqual(g.ready(p, {}), {"T-1", "T-2", "T-3"})
        self.assertEqual(list(g.batches(p)), [])

    def test_estimated_steps_count_and_the_challenge_goes_with_the_first(self):
        p = self.plan([self.t("T-1", "13"), self.t("T-2", "3"), self.t("T-3")], self.steps(("T-2", "Backlog", "3"), ("T-3", "Backlog", None)))
        self.assertEqual([(t["own"], t.get("in")) for t in p["tickets"]], [("13", "steps"), ("3", None), ("3", None)])
        self.assertEqual(g.ready(p, {}), {"T-1", "T-2"})   # 3 and 3 are more than 5
        self.assertEqual([t["id"] for t, *_ in g.changes(p, {})], ["T-1", "T-2"])

    def test_with_no_estimate_the_steps_are_voted_on(self):
        p = self.plan([self.t("T-1"), self.t("T-2"), self.t("T-3")], self.steps(("T-2", "Backlog", None), ("T-3", "Backlog", None)))
        with mock.patch.dict(g.org.FIELDS, {"Worlds": ["game"]}, clear=True):
            self.assertEqual([[t["id"] for t in its] for _, its in g.batches(p)], [["T-2", "T-3"]])

    def test_a_challenge_whose_steps_are_finished_goes_for_nothing(self):
        p = self.plan([self.t("T-1", "8"), self.t("T-4", "5")], self.steps(("T-2", "Done", "3")))
        self.assertEqual(g.ready(p, {}), {"T-1", "T-4"})


class Metronome(unittest.TestCase):
    STATE = {"since": 0, "wakes": []}

    def due(self, issues, ended=(), state=None, in_review=()):
        got, kept = m.candidates(issues, {}, [], {6: "game"}, CYCLE, state or self.STATE, m.stamp("2026-12-25T00:00:00Z"), in_review, {}, ended)
        return [(c["kind"], c["ticket"]) for c in got], kept

    def test_a_challenge_waits_for_its_steps(self):
        its = [issue("T-1"), issue("T-2", "Ready for Development", of="T-1")]
        self.assertEqual(self.due(its)[0], [("ready", "T-2")])
        self.assertEqual(self.due(its, state={"since": 0, "wakes": [{"lane": "game", "ticket": "T-1", "kind": "ready", "key": "k"}]})[0], [("ready", "T-2")])
        self.assertEqual(m.in_hand([issue("T-1"), issue("T-2", "Cycle Backlog", of="T-1")], CYCLE), set())

    def test_and_is_woken_once_they_are_finished(self):
        done = [issue("T-2", "Done", of="T-1", closed_on="2026-12-18T09:00:00Z"), issue("T-3", "Cancelled", of="T-1", closed_on="2026-12-18T11:00:00Z")]
        for status in ("In progress", "Cycle Backlog", "Ready for Development"):
            self.assertEqual(self.due([issue("T-1", status)], done)[0], [("integrate", "T-1")])
        self.assertEqual(self.due([issue("T-1", "Code Review")], done)[0], [])
        self.assertEqual(self.due([issue("T-1", "Cycle Backlog", version="R2C1F")], done)[0], [])
        self.assertEqual(self.due([issue("T-1")], done, in_review={"T-1"})[0], [])
        self.assertEqual(self.due([issue("T-1"), issue("T-4", "Ready for Development", of="T-1")], done)[0], [("ready", "T-4")])
        self.assertNotIn(("integrate", "T-1"), self.due([issue("T-1")], done[1:])[0])   # only a cancelled one: nothing to put together

    def test_the_brief_says_why(self):
        self.assertIn("Waysteps are all finished", m.brief({"lane": "game", "ticket": "T-1", "title": "x", "kind": "integrate"}))


class Writes(unittest.TestCase):
    def world(self, *issues):
        self.sent, by = [], {tk.cf(i)["Ticket"]: i for i in issues}
        rm = mock.Mock(lane="game")
        rm.versions.return_value = {tk.frm_cycle_on()["name"]: 41, CYCLE: 42}
        rm.statuses.return_value = {"Re-Open": 102}
        rm.call.side_effect = lambda method, path, body=None: self.sent.append((path, body))
        self.p = {"identifier": "daemons", "fields": F}
        for name, f in (("find", lambda _, k: (self.p, by[k])), ("update", lambda _, k, change, note: self.sent.append((k, change, note)))):
            x = mock.patch.object(tk, name, f)
            x.start()
            self.addCleanup(x.stop)
        return rm

    def test_a_waystep_starts_where_its_challenge_is(self):
        rm = self.world(issue("T-1", "Cycle Backlog", fields={"Quest": "Q-4"}), issue("T-2"), issue("T-3", "Done"))
        self.assertEqual(w.starts_with(rm, "T-1", self.p, "game"), ({"status": "Cycle Backlog", "fields": {w.OF: "T-1", "Quest": "Q-4"}, "version": 42}, 6))
        self.assertEqual(w.starts_with(rm, "T-2", self.p, "game")[0]["status"], "Ready for Development")
        self.assertEqual(w.starts_with(rm, "T-2", self.p, "hermes")[0]["status"], "Backlog")
        with self.assertRaises(SystemExit):
            w.starts_with(rm, "T-3", self.p, "game")
        with self.assertRaises(SystemExit):
            w.starts_with(rm, "T-1", {"identifier": "daemons", "fields": {}}, "game")

    def test_moved_inside_and_out(self):
        rm = self.world(issue("T-1"), issue("T-2"), issue("T-3", of="T-1"))
        w.waystep(rm, "T-2", "T-1")
        w.waystep(rm, "T-3", "T-1")
        w.waystep(rm, "T-3", "")
        self.assertEqual([(k, c["custom_fields"][0]["value"]) for k, c, _ in self.sent], [("T-2", "T-1"), ("T-3", "")])

    def test_links(self):
        rm = self.world(issue("T-1", tests="T-2"), issue("T-2"), issue("T-3"))
        w.link(rm, "T-1", ["T-2", "T-3"], "tests")
        self.assertEqual(self.sent.pop()[1]["custom_fields"][0]["value"], "T-2 T-3")
        w.link(rm, "T-1", ["T-2"], "tests", True)
        self.assertEqual(self.sent.pop()[1]["custom_fields"][0]["value"], "")
        w.link(rm, "T-1", ["T-3"], "follows")
        self.assertEqual(self.sent.pop(), ("/issues/3/relations.json", {"relation": {"issue_to_id": 1, "relation_type": "precedes"}}))
        w.link(rm, "T-1", ["T-3"], "relates", True)
        self.assertEqual(self.sent.pop()[0], "/issues/1/unrelate.json")
        with self.assertRaises(SystemExit):
            w.link(rm, "T-1", ["T-1"], "relates")

    def test_a_set_is_updated_together(self):
        def rm(last="Done"):
            return self.world(issue("T-1", tests="T-2 T-3 T-4 T-5"), issue("T-2", "Done"), issue("T-3", "Done", fields={"Testing": "Does not require testing"}),
                              issue("T-4", "Cancelled"), issue("T-5", last))
        said = lambda: [(k, (c.get("custom_fields") or [{}])[0].get("value") or c.get("status_id")) for k, c, _ in self.sent]
        w.qa(rm("In progress"), "T-1", "start")
        self.assertEqual(said(), [("T-2", "Testing in progress"), ("T-1", None)])
        self.assertIn("Not finished yet: T-5", self.sent[-1][2])
        for do, failed, why in (("passed", (), ""), ("failed", ["T-2"], "broken")):
            with self.assertRaises(SystemExit):
                w.qa(rm("In progress"), "T-1", do, failed, why)
            self.assertEqual(self.sent, [])
        w.qa(rm(), "T-1", "passed")
        self.assertEqual(said(), [("T-2", "Tested"), ("T-5", "Tested"), ("T-1", None)])
        w.qa(rm(), "T-1", "failed", ["T-5"], "the door sticks")
        self.assertEqual(said(), [("T-2", "Tested"), ("T-5", 102), ("T-1", None)])
        for failed, why in ((["T-9"], "x"), (["T-5"], ""), ([], "x")):
            with self.assertRaises(SystemExit):
                w.qa(rm(), "T-1", "failed", failed, why)

    def test_the_doors_note_answers_nothing(self):
        def note(uid, text, n):
            return {"user": {"id": uid, "name": "x"}, "notes": text, "created_on": f"2026-12-18T10:0{n}:00Z"}
        i = {"journals": [note(7, "Requesting Feedback From: @lane-game\nWhich?", 1), note(6, f"{tk.WHOLE} (T-2): check.", 2)]}
        self.assertIsNone(tk.questions(i, {6: "game", 7: "art"}, {"game": 6, "art": 7})[0]["answer"])


class Blocked(unittest.TestCase):   # T-924
    def said(self, issues, *blocks):
        return w.blocked(issues, [{"issue_id": a, "issue_to_id": b, "relation_type": kind} for a, kind, b in blocks])

    def test_by_an_open_ticket_only(self):
        two = [issue("T-1"), issue("T-2")]
        self.assertEqual(self.said(two, (1, "blocks", 2), (1, "blocks", 2)), {"T-2": ["T-1"]})   # each ticket tells of it
        self.assertEqual(self.said(two, (9, "blocks", 2)), {})   # T-9 is finished, so not among the open ones
        self.assertEqual(self.said(two, (1, "relates", 2), (1, "precedes", 2)), {})

    def test_a_challenges_waysteps_wait_with_it(self):
        all_ = [issue("T-1"), issue("T-2", of="T-1"), issue("T-3", of="T-1"), issue("T-9")]
        self.assertEqual(self.said(all_, (9, "blocks", 1)), {k: ["T-9"] for k in ("T-1", "T-2", "T-3")})

    def test_but_never_for_its_own_waysteps(self):
        all_ = [issue("T-1"), issue("T-2", of="T-1"), issue("T-3", of="T-1")]
        self.assertEqual(self.said(all_, (2, "blocks", 1)), {"T-1": ["T-2"]})
        self.assertEqual(self.said(all_, (2, "blocks", 3)), {"T-3": ["T-2"]})

    def test_read_from_each_ticket(self):
        rm = mock.Mock()
        rm.call.side_effect = lambda method, path: {"issue": {"relations": [path]} if path.startswith("/issues/1.") else {}}
        self.assertEqual(w.relations(rm, [issue("T-1"), issue("T-2")]), ["/issues/1.json?include=relations"])


if __name__ == "__main__":
    unittest.main()
