#!/usr/bin/env python3
"""python3 tools/test_push.py -- push.py on a stand-in plan: no build, no check, no git."""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

os.environ["PUSH_STATE"] = str(Path(tempfile.mkdtemp()) / "state.json")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import push as p  # noqa: E402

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
