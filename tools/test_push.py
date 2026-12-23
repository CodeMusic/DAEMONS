#!/usr/bin/env python3
"""python3 tools/test_push.py -- push.py on a stand-in plan: no build, no check, no git."""
import contextlib
import io
import json
import math
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import push as p  # noqa: E402
import testhome  # noqa: E402


def setUpModule():
    testhome.environ(PUSH_STATE=str(Path(tempfile.mkdtemp()) / "state.json"))   # never the real push's state (T-913)


REAL = json.loads(p.PLAN.read_text())
STEPS = [{"id": "a", "part": 1, "run": "true"}, {"id": "b", "part": 2, "run": "test -e \"$PUSH_STATE.ok\""},
         {"id": "c", "part": 3, "hand": "look"}, {"id": "d", "part": 4, "run": "true", "asks": True}]


def ids(kinds, release=False):
    return [s["id"] for s in p.wanted(REAL, kinds, release)]


class Risk(unittest.TestCase):
    def of(self, *files):
        return p.risk(files, REAL)

    def test_documents_alone_build_nothing(self):
        found, score = self.of(("DAEMONS", "docs/CHANGELOG.md"))
        self.assertEqual((found, score), ({}, 0))
        self.assertFalse({"build", "generators", "reach"} & set(ids(found)))
        self.assertIn("secrets", ids(found))

    def test_a_map_asks_for_reach_and_a_sheet(self):
        found, score = self.of(("engineGba", "data/maps/Route1/map.json"))
        self.assertEqual(score, 3)
        self.assertTrue({"build", "reach", "sheets", "chart"} <= set(ids(found)))
        self.assertNotIn("smoke", ids(found))

    def test_a_save_structure_asks_for_the_smoke_test(self):
        found, _ = self.of(("engineGba", "include/global.h"))
        self.assertTrue({"guardrails", "smoke"} <= set(ids(found)))

    def test_a_release_runs_everything(self):
        self.assertEqual(ids({}, True), [s["id"] for s in REAL["steps"]])


class Question(unittest.TestCase):
    ENGINE = {"engine": ["src/a.c"]}

    def setUp(self):
        self.kept = p.git, p.noul.noul, p.ASK_FOR
        p.git = lambda repo, *a: "a1 T-1: takes a byte\nb2 T-2: new words\nc3 T-1: and moves it\nd4 a tidy"

    def tearDown(self):
        p.git, p.noul.noul, p.ASK_FOR = self.kept

    def ask(self, answer, found=None):
        p.noul.noul = answer
        return p.question(found or self.ENGINE, {"engineGba": "x"})

    def test_a_yes_adds_the_saves_checks_and_takes_nothing_away(self):
        q = self.ask(lambda ask, state, *a: 0.9 if "byte" in state and "moves it" in state else 0.1)
        self.assertEqual((q["flagged"], q["asked"], q["of"]), ({"T-1": 0.9}, 3, 3))
        before, after = ids(self.ENGINE), ids(p.with_question(self.ENGINE, q))
        self.assertEqual(set(after) - set(before), {"guardrails", "smoke"})
        self.assertFalse(set(before) - set(after))

    def test_a_no_changes_nothing(self):
        self.assertEqual(p.with_question(self.ENGINE, self.ask(lambda *a: 0.49)), self.ENGINE)

    def test_it_is_not_asked_when_the_files_already_say_so_or_no_engine_changed(self):
        never = lambda *a: self.fail("asked")
        self.assertIsNone(self.ask(never, {"engine": ["x"], "save": ["y"]}))
        self.assertIsNone(self.ask(never, {"tools": ["x"]}))

    def test_with_no_tiiny_the_files_decide_alone(self):
        def away(*a):
            raise p.noul.Away("gone")
        q = self.ask(away)
        self.assertEqual((q["flagged"], q["asked"], q["why"]), ({}, 0, "gone"))
        self.assertEqual(p.with_question(self.ENGINE, q), self.ENGINE)

    def test_it_stops_when_its_seconds_are_up(self):
        p.ASK_FOR = 0
        self.assertEqual(self.ask(lambda *a: self.fail("asked"))["asked"], 0)


class Noul(unittest.TestCase):
    def setUp(self):
        self.kept = p.noul.post

    def tearDown(self):
        p.noul.post = self.kept

    def says(self, model="tiiny-35b", **odds):
        def post(body, timeout):
            self.assertIs(body["disable_fallbacks"], True)
            return {"model": model, "choices": [{"logprobs": {"content": [{"top_logprobs": [
                {"token": t.replace("_", " "), "logprob": math.log(v)} for t, v in odds.items()]}]}}]}
        p.noul.post = post
        return p.noul.noul("?", "x")

    def test_the_odds_of_yes_however_it_is_written(self):
        self.assertAlmostEqual(self.says(Yes=.4, _yes=.2, No=.2), .75)

    def test_another_minds_answer_is_refused(self):
        with self.assertRaises(p.noul.Away):
            self.says(model="openrouter/anything", Yes=1)

    def test_no_answer_is_away_not_a_crash(self):
        with self.assertRaises(p.noul.Away):
            self.says(Maybe=1)
        p.noul.post = lambda *a: (_ for _ in ()).throw(TimeoutError())
        with self.assertRaises(p.noul.Away):
            p.noul.noul("?", "x")


class Run(unittest.TestCase):
    def test_it_stops_says_where_and_carries_on(self):
        st = {"now": {"id": "1", "lane": "ops", "release": False, "risk": 0, "steps": STEPS, "did": {}}, "past": []}
        p.save(st)
        p.heads = lambda: {"DAEMONS": "x", "engineGba": "y"}
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(p.run(p.load(), False), 1)
            self.assertEqual(p.at(p.load()["now"])["id"], "b")
            Path(os.environ["PUSH_STATE"] + ".ok").touch()
            self.assertEqual(p.run(p.load(), False), 0)
            self.assertEqual(p.at(p.load()["now"])["id"], "c")
            p.mark(p.load(), "c", "done")
            p.run(p.load(), False)                                  # goes out to the world: not without a yes
            self.assertEqual(p.at(p.load()["now"])["id"], "d")
            p.run(p.load(), True)
        st = p.load()
        self.assertIsNone(st["now"])
        self.assertEqual(st["past"][-1]["to"]["engineGba"], "y")
        self.assertEqual(st["past"][-1]["did"]["a"]["lane"], "ops")


if __name__ == "__main__":
    unittest.main()
