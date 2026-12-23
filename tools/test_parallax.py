#!/usr/bin/env python3
"""python3 tools/test_parallax.py -- T-841, T-842: PARALLAX: who pairs, the year's rotation (coverage, the dose, no
reporting line, the same plan every time), the user's swaps and drops, repeats for a spark, and what is written."""
import collections
import datetime
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import parallax as px  # noqa: E402
import testhome  # noqa: E402
import tickets as tk  # noqa: E402


def setUpModule():
    testhome.environ(DAEMONS_ORG="first")   # the org as first named, never the site's (T-911)


from test_brief import ISSUES  # noqa: E402

D = datetime.date
NOW = datetime.datetime(2026, 12, 14, 12, tzinfo=datetime.timezone.utc)
LINES = [{"report": "story", "manager": "game", "group": "CONDUCTORS"}, {"report": "audio", "manager": "game", "group": "CONDUCTORS"},
         {"report": "game", "manager": "navigator", "group": "NAVIGATORS"}, {"report": "hub", "manager": "ops", "group": "CONDUCTORS"}]
TALK = """game: The harbour surprised me: players linger there.
hub: On the hub, the night builds surprised me.
status: we shipped three tickets
game: A pattern from yours: build at night, look in the morning.
hub: I'll carry that home.
ABOUT: night work, morning eyes
CARRY game: try a nightly playtest build
CARRY hub: watch where players linger
SPARKED: yes"""


class Parallax(unittest.TestCase):
    def plan(self, freq="month", sparked=()):
        return px.plan(freq, D(2026, 12, 14), px.lanes(), LINES, ISSUES, sparked=sparked)

    def test_no_reporting_line_any_direction(self):
        pairs = px.eligible(px.lanes(), LINES)
        self.assertNotIn(("game", "story"), pairs)
        self.assertNotIn(("audio", "game"), pairs)
        self.assertNotIn(("hub", "ops"), pairs)
        self.assertIn(("audio", "story"), pairs)                         # two reports of one manager may meet
        self.assertEqual(len(pairs), 66 - 3)
        self.assertTrue(all(a < b for a, b in pairs))

    def test_every_pair_within_the_year_and_the_dose(self):
        for freq in ("month", "revolution", "harvest"):
            p = self.plan(freq)
            self.assertEqual(p["uncovered"], [], freq)
            met = {(s["a"], s["b"]) for s in p["slots"]}
            self.assertEqual(met, set(px.eligible(px.lanes(), LINES)), freq)
            for per in p["periods"]:
                n = collections.Counter(x for s in p["slots"] if s["period"] == per["name"] for x in (s["a"], s["b"]))
                self.assertLessEqual(max(n.values(), default=0), p["dose"], freq)
                self.assertTrue(all(per["from"] <= s["date"] <= per["to"] for s in p["slots"] if s["period"] == per["name"]))
        self.assertEqual(self.plan("month")["dose"], 2)
        self.assertTrue(all(D.fromisoformat(s["date"]) >= D(2026, 12, 14) for s in self.plan()["slots"]))  # never before it was made

    def test_a_revolution_meets_in_its_horizon(self):
        for s in self.plan("revolution")["slots"]:
            self.assertTrue(tk.frm_cycle_on(D.fromisoformat(s["date"]))["name"].endswith("H"), s)
            self.assertIn(D.fromisoformat(s["date"]).isoweekday(), range(1, 6))

    def test_the_same_plan_every_time(self):
        self.assertEqual(self.plan(), self.plan())

    def test_nearest_first(self):
        near = px.nearness(ISSUES, px.lanes())
        first = self.plan()["slots"]
        dec = [s for s in first if s["period"] == "December 2026"]
        self.assertEqual(max(s["near"] for s in first), max(s["near"] for s in dec))
        self.assertGreaterEqual(near[("game", "story")], 0.5)            # a Field in common

    def test_a_spark_meets_again_once_all_have_met(self):
        once = self.plan()
        again = self.plan(sparked=[("app", "hub")])
        n = lambda p: sum(1 for s in p["slots"] if (s["a"], s["b"]) == ("app", "hub"))
        self.assertEqual(n(once), 1)
        self.assertEqual(n(again), 2)
        names = [per["name"] for per in again["periods"]]
        repeat = [s for s in again["slots"] if (s["a"], s["b"]) == ("app", "hub")][-1]
        firsts = {names.index(s["period"]) for s in once["slots"]}
        self.assertGreater(names.index(repeat["period"]), max(firsts))

    def test_the_users_swaps_and_drops(self):
        slots = self.plan()["slots"]
        x, y = slots[0], slots[-1]
        got = px.apply(slots, {"dropped": [["story", "audio"]], "swapped": [[[x["b"], x["a"]], [y["a"], y["b"]]]]})
        self.assertNotIn(("audio", "story"), {(s["a"], s["b"]) for s in got})
        gx = next(s for s in got if (s["a"], s["b"]) == (x["a"], x["b"]))
        self.assertEqual((gx["date"], gx["period"]), (y["date"], y["period"]))

    def test_what_is_written(self):
        cy = tk.frm_cycle_on(D(2026, 12, 14))
        o = px.make("game", "hub", ISSUES, D(2026, 12, 14), cy, NOW, {}, think=lambda s, u: TALK, conductors={"Worlds": "game"})
        self.assertEqual([l["speaker"] for l in o["lines"]], ["game", "hub", "game", "hub"])
        self.assertEqual(o["carry"], [{"who": "game", "text": "try a nightly playtest build"}, {"who": "hub", "text": "watch where players linger"}])
        self.assertTrue(o["sparked"])
        self.assertEqual(o["group"], "CONDUCTORS <-> PLATFORM")
        self.assertEqual((o["week"], o["day"], o["live"]), (1, 1, False))
        self.assertEqual(len(o["questions"]), 3)
        with_you = px.make("art", "navigator", ISSUES, D(2026, 12, 14), cy, NOW, {}, think=lambda s, u: "art: Hello! The harbour art surprised me.")
        self.assertTrue(with_you["live"])
        self.assertEqual(with_you["group"], "NAVIGATORS <-> WORLDS")
        self.assertEqual([l["text"] for l in with_you["lines"]], ["Hello! The harbour art surprised me."])
        self.assertEqual(px.make("art", "hub", ISSUES, D(2026, 12, 14), cy, NOW, requested=True)["group"], "REQUESTED")


if __name__ == "__main__":
    unittest.main()
