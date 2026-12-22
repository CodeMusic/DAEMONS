#!/usr/bin/env python3
"""Tests for GAMEPLAN (T-894): the votes as a model writes them, what is in the cycle, TEMPO, and what fits."""
import datetime
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gameplan as g  # noqa: E402
import metronome as m  # noqa: E402
import refinement  # noqa: E402
import testhome  # noqa: E402
import tickets as tk  # noqa: E402


def setUpModule():
    testhome.isolate()   # a home of its own, only while this file's tests run (T-910)
    testhome.environ(DAEMONS_ORG="first")   # the org as first named, never the site's (T-911)


CY, PREV = tk.frm_named("R2C2F"), tk.frm_named("R2C1F")
UTC = datetime.timezone.utc


def ticket(key, held=False, own=None, **votes):
    return {"id": key, "issue": 1, "project": "daemons", "title": key, "about": "", "lane": "game", "field": "Worlds", "held": held, "own": own, "votes": votes}


def field(**more):
    return {"name": "Worlds", "by": "tickets", "tempo": 1, "room": 2, "typical": 1, **more}


def issue(key, status="Backlog", version=None, lane="game", **fields):
    return {"id": int(key[2:]), "subject": f"{key} about it", "status": {"name": status}, "assigned_to": {"name": f"Lane {lane}"} if lane else None,
            "fixed_version": {"name": version} if version else None, "custom_fields": [{"name": n, "value": v} for n, v in {"Ticket": key, **fields}.items()]}


class Fits(unittest.TestCase):
    """EUDAIMONIA's test/gameplan.test.ts holds the same cases for its own copy of the rule."""

    def test_in_tickets(self):
        self.assertEqual(g.fits(field(room=3), [ticket("T-9", True), ticket("T-1"), ticket("T-2"), ticket("T-3")], {}), ["T-1", "T-2"])
        self.assertEqual(g.fits(field(room=1), [ticket("T-8", True), ticket("T-9", True), ticket("T-1")], {}), [])
        self.assertEqual(g.fits(field(room=0), [ticket("T-1"), ticket("T-2")], {}), ["T-1"])
        self.assertEqual(g.fits(field(room=0), [], {}), [])

    def test_in_points(self):
        f = field(by="points", room=10, typical=3)
        self.assertEqual(g.fits(f, [ticket("T-9", True, "5"), ticket("T-1", game="8"), ticket("T-2"), ticket("T-3", game="2")], {}), ["T-2", "T-3"])
        self.assertEqual(g.fits(f, [ticket("T-9", True, "5"), ticket("T-1", game="8"), ticket("T-2")], {"T-1": "5"}), ["T-1"])


class Votes(unittest.TestCase):
    def test_the_most_picked_and_the_higher_on_a_tie(self):
        self.assertEqual(g.offered(["3", "5", "3"]), "3")
        self.assertEqual(g.offered(["2", "13"]), "13")
        self.assertIsNone(g.offered([]))

    def test_only_a_card_on_a_line_of_its_own_ticket(self):
        said = "Here you go!\n**T-1**: 5\n- C-2 = 13\nT-3: 4\nT-4: 2-3\nT-9: 3\nT-1: 8\nT-5 has 3 parts\nT-6: 8 (several parts)"
        self.assertEqual(g.cards_said(said, {"T-1", "C-2", "T-3", "T-4", "T-5", "T-6"}), {"T-1": "5", "C-2": "13", "T-6": "8"})

    def test_what_is_left_to_ask(self):
        plan = {"tickets": [ticket("T-9", True), ticket("T-1", game="3"), ticket("T-2", own="5")]}
        with mock.patch.dict(g.org.FIELDS, {"Worlds": ["game", "story", "audio"]}, clear=True):
            got = [(lane, [t["id"] for t in its]) for lane, its in g.batches(plan)]
        self.assertEqual(got, [("story", ["T-1"]), ("audio", ["T-1"]), ("game", ["T-9"]), ("story", ["T-9"]), ("audio", ["T-9"])])

    def test_a_silent_daemon_is_asked_once_and_the_others_still_vote(self):
        plan = {"cycle": "R2C2F", "fields": [field()], "tickets": [ticket(f"T-{n}") for n in range(1, 9)]}
        asked = []
        say = lambda d, how, about, **more: asked.append(d["name"]) or ("" if d["name"] == "story" else "\n".join(f"{t['id']}: 3" for t in plan["tickets"]))
        with mock.patch.object(g.retro, "Site") as site, mock.patch.object(g.retro, "say", say), mock.patch.object(g.retro, "go_on"), mock.patch.object(g, "tell") as tell:
            site.return_value.daemons.return_value = {l: {"species": 1, "name": l} for l in ("game", "story", "audio")}
            self.assertEqual(g.ask(plan, None), 16)
        self.assertEqual((asked.count("story"), tell.call_count), (1, 4))
        self.assertEqual(plan["tickets"][0]["votes"], {"game": "3", "audio": "3"})


class InCycle(unittest.TestCase):
    PROPOSAL = {"tickets": [{"id": f"T-{n}", "lane": "game", "place": place, "version": v} for n, place, v in
                            [(1, "cycle", None), (2, "later", None), (3, "cycle", None), (4, "later", "R2C1F"), (5, "cycle", None), (6, "cycle", None)]]}
    ISSUES = [issue("T-1"), issue("T-2"), issue("T-3"), issue("T-4", "Cycle Backlog", "R2C1F"), issue("T-5", "In progress"), issue("T-6", version="R2C3H"),
              issue("T-7", "In progress", "R2C1F"), issue("T-8", "Deferred", "R2C1F"), issue("T-10", "Cycle Backlog", "R2C2F"), issue("T-11")]

    def here(self, issues, given):
        return [(t["id"], t["held"]) for t in g.in_cycle(issues, CY, PREV, self.PROPOSAL, given)]

    def test_before_refinement_is_applied_as_it_will_be(self):
        # carried first, then the user's own pick, then the proposal; T-3 was sent away, T-6 was put on a later cycle, T-5 moved on
        got = self.here(self.ISSUES, {"picks": {"T-2": {"place": "cycle", "lane": "art"}, "T-3": {"place": "later"}}})
        self.assertEqual(got, [("T-4", False), ("T-7", True), ("T-2", False), ("T-1", False), ("T-10", False)])

    def test_after_it_as_praxis_has_them(self):
        issues = [issue("T-1", "Cycle Backlog", "R2C2F"), issue("T-2", "Cycle Backlog", "R2C2F"), issue("T-3"), issue("T-4", "Cycle Backlog", "R2C2F"), issue("T-7", "In progress", "R2C2F")]
        got = self.here(issues, {"applied": "now", "picks": {"T-2": {"place": "cycle"}}})
        self.assertEqual(got, [("T-4", False), ("T-2", False), ("T-1", False), ("T-7", True)])


class Tempo(unittest.TestCase):
    def closed(self, *days):
        return [mock.Mock(id=f"T-{n}", done_at=lambda d=d: datetime.datetime.fromisoformat(d).replace(tzinfo=UTC)) for n, d in enumerate(days, 1)]

    def test_tickets_until_a_planned_cycle_is_over(self):
        tix = self.closed("2026-12-09", "2026-12-10", "2026-12-16", "2027-01-05")
        for now in (datetime.datetime(2027, 1, 4, 10, tzinfo=UTC), datetime.datetime(2027, 1, 11, 10, tzinfo=UTC)):
            self.assertEqual(g.tempo(tix, {"T-4": "8"}, 2, now)["by"], "tickets")
        self.assertEqual(g.tempo(tix, {}, 2, datetime.datetime(2027, 1, 4, 10, tzinfo=UTC)), {"by": "tickets", "tempo": 0.8, "room": 2, "typical": 1})

    def test_points_after_it_an_unestimated_one_as_a_usual_one(self):
        tix, now = self.closed("2026-12-30", "2027-01-05", "2027-01-12", "2027-01-13"), datetime.datetime(2027, 1, 18, 10, tzinfo=UTC)
        self.assertEqual(g.tempo(tix, {"T-1": "21", "T-2": "8", "T-3": "2"}, 2, now), {"by": "points", "tempo": 7.5, "room": 15, "typical": 5.0})
        self.assertEqual(g.tempo(tix, {}, 2, now)["by"], "tickets")


class TheMonday(unittest.TestCase):
    def test_the_notes_say_what_changed(self):
        plan = {"cycle": "R2C2F", "fields": [field(room=2)], "tickets": [ticket("T-9", True, game="3"), ticket("T-1", game="5", story="5"), ticket("T-2", game="1"), ticket("T-3")]}
        got = {t["id"]: (new, goes, note) for t, new, goes, note in g.changes(plan, {"T-2": "2"})}
        self.assertEqual(got["T-1"], ("5", True, "GAMEPLAN for R2C2F: estimate 5 (game 5, story 5). Ready for Development, for channel game."))
        self.assertEqual(got["T-2"], ("2", False, "GAMEPLAN for R2C2F: estimate 2 (the user's). Stays in the Cycle Backlog: Worlds's TEMPO is full."))
        self.assertEqual(got["T-9"][:2], ("3", False))
        self.assertNotIn("T-3", got)

    def test_it_begins_with_its_first_cycle_and_never_before_the_monday(self):
        with self.assertRaisesRegex(SystemExit, "begins with"):
            g.apply("R2C1F", True)
        with self.assertRaisesRegex(SystemExit, "wait for the Monday"):
            g.apply("R2C2F", True, datetime.date(2027, 1, 3))

    def test_the_metronome_holds_it_after_refinement_once(self):
        self.assertIsNone(m.to_plan("R2C2F", {}))
        self.assertEqual(m.to_plan("R2C2F", {"refined": ["R2C2F"]}), "R2C2F")
        self.assertIsNone(m.to_plan("R2C2F", {"refined": ["R2C2F"], "planned": ["R2C2F"]}))
        self.assertIsNone(m.to_plan("R2C1F", {"refined": ["R2C1F"]}))


class Refinement(unittest.TestCase):
    """What its apply writes for a pick of this cycle: Ready up to R2C1F, the Cycle Backlog from R2C2F on."""

    def written(self, cycle):
        puts, names = [], {s["name"]: n for n, s in enumerate(tk.STATUSES, 1)}
        rm = mock.Mock(statuses=lambda: names, versions=lambda p: {"R2C1F": 1, "R2C2F": 2}, project=lambda p: {"fields": {}})
        rm.call = lambda method, path, body=None: puts.append(body["issue"]["status_id"])
        page = mock.Mock(read_text=lambda encoding: '{"revolution": "R2", "tickets": [{"id": "T-1", "issue": 1, "project": "daemons", "lane": "game", "place": "cycle"}]}')
        with mock.patch.object(tk, "Redmine", return_value=rm), mock.patch.object(tk, "site", return_value={"picks": {}}), mock.patch.object(tk, "lane_ids", return_value={"game": 9}), \
                mock.patch.object(refinement, "cycle_folder", return_value=mock.MagicMock(__truediv__=lambda s, n: page)), \
                mock.patch.object(refinement, "all_issues", lambda rm, q: [issue("T-1")] if "project_id=daemons&status_id" in q else []):
            refinement.apply(cycle, None, True, early=True)
        return [next(n for n, i in names.items() if i == p) for p in puts]

    def test_where_a_pick_of_this_cycle_goes(self):
        self.assertEqual(self.written("R2C1F"), ["Ready for Development"])
        self.assertEqual(self.written("R2C2F"), ["Cycle Backlog"])


if __name__ == "__main__":
    unittest.main()
