#!/usr/bin/env python3
"""python3 tools/test_oneone.py -- T-839: the 1:1s: when they fall, who meets whom, and the shape of what is written."""
import datetime
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import oneone as oo  # noqa: E402
import syncup as su  # noqa: E402
import testhome  # noqa: E402
import tickets as tk  # noqa: E402


def setUpModule():
    testhome.environ(DAEMONS_ORG="first")   # the org as first named, never the site's (T-911)


from test_brief import ISSUES  # noqa: E402

D = datetime.date
NOW = datetime.datetime(2026, 12, 22, 12, tzinfo=datetime.timezone.utc)
TALK = """game: I finished the harbour, and the pier is next.
audio: Good. Anything stuck?
game: The bridge waits on review.
someone else: not in the room
audio: I'll find a reviewer today.
ABOUT: the pier next, the bridge waiting on review
COMMITMENTS: audio finds a reviewer | game starts the pier"""


class OneOne(unittest.TestCase):
    def test_every_other_week(self):
        r2c1 = tk.frm_named("R2C1F")                                     # two weeks: 21 Dec - 3 Jan
        self.assertTrue(oo.due(D(2026, 12, 22), r2c1))                  # week 1
        self.assertFalse(oo.due(D(2026, 12, 29), r2c1))                 # week 2, the ShowCase's
        self.assertTrue(oo.due(D(2026, 11, 30), tk.frm_named("R1C1F")))  # one-week cycles: every other one
        self.assertFalse(oo.due(D(2026, 12, 7), tk.frm_named("R1C2F")))
        self.assertTrue(oo.due(D(2026, 12, 14), tk.frm_named("R1C3H")))

    def test_the_talk_its_faces_and_commitments(self):
        line = {"report": "game", "manager": "audio", "group": "CONDUCTORS"}
        o = oo.make(line, ISSUES, D(2026, 12, 22), tk.frm_named("R2C1F"), NOW, {}, think=lambda s, u: TALK, last="the lighthouse")
        self.assertEqual([l["speaker"] for l in o["lines"]], ["game", "audio", "game", "audio"])
        self.assertEqual([l["face"] for l in o["lines"]], ["proud", "worried", "neutral", "neutral"])
        self.assertEqual(o["about"], "the pier next, the bridge waiting on review")
        self.assertEqual(o["commitments"], ["audio finds a reviewer", "game starts the pier"])
        self.assertEqual((o["week"], o["day"], o["live"], o["group"]), (1, 2, False, "CONDUCTORS"))
        self.assertIn("The game lane's own work", o["briefs"]["report"])
        self.assertIn("The Worlds Field, as its Conductor sees it", o["briefs"]["manager"])

    def test_a_daemon_navigator_brings_the_whole_cycle(self):   # E-147
        line = {"report": "game", "manager": "hub", "group": "NAVIGATORS"}
        o = oo.make(line, ISSUES, D(2026, 12, 22), tk.frm_named("R2C1F"), NOW, {}, think=lambda s, u: TALK.replace("audio:", "hub:"))
        self.assertEqual((o["live"], o["briefs"]["manager"]), (False, oo.brief_of(ISSUES, "navigator", NOW, {}, tk.frm_named("R2C1F"))))
        self.assertTrue(o["lines"])

    def test_with_a_person_only_the_opener(self):
        line = {"report": "game", "manager": "navigator", "group": "NAVIGATORS"}
        o = oo.make(line, ISSUES, D(2026, 12, 22), tk.frm_named("R2C1F"), NOW, {}, think=lambda s, u: "game: Hi! The pier, mostly.\nmore")
        self.assertTrue(o["live"])
        self.assertEqual(o["lines"], [{"speaker": "game", "text": "Hi! The pier, mostly.", "face": "neutral"}])
        self.assertFalse(oo.write_back(o))                               # a live one's notes are the site's to write

    def test_written_and_kept_offline(self):
        with tempfile.TemporaryDirectory() as t:
            export = Path(t) / "export.json"
            export.write_text(json.dumps({"projects": {"daemons": {"issues": ISSUES, "versions": []}}}))
            was = su.ROOT
            su.ROOT = Path(t)
            try:
                self.assertEqual(oo.main(["--day", "2026-12-22", "--offline", "--write", "--export", str(export)]), 0)
                p = Path(t) / "FRM" / "R2C1F Forward" / "oneones" / "navigator-game.json"
                got = json.loads(p.read_text())
                self.assertEqual((got["manager"], got["report"], got["lines"]), ("navigator", "game", []))
                self.assertEqual(len(list(p.parent.glob("*.json"))), 12)
                self.assertEqual(oo.main(["--day", "2026-12-29", "--offline", "--write", "--export", str(export)]), 0)   # not due
                self.assertEqual(oo.main(["--day", "2026-12-29", "--offline", "--write", "--again", "--request", "game",
                                          "--export", str(export)]), 0)                                                     # asked for
                self.assertEqual(json.loads(p.read_text())["group"], "REQUESTED")
                with self.assertRaises(SystemExit):
                    oo.main(["--day", "2026-12-29", "--offline", "--request", "game", "--with", "art", "--export", str(export)])
            finally:
                su.ROOT = was


class Moves(unittest.TestCase):
    """T-858: a commitment names the number it means to move"""

    def test_marks_become_watches(self):
        clean, watch = oo.watches(["game will split big tickets [moves SUSTAIN]", "cadence will check in Friday",
                                   "game will close the old ones [moves tie]", "game will try [moves VIBES]"], "game")
        self.assertEqual(clean, ["game will split big tickets", "cadence will check in Friday",
                                 "game will close the old ones", "game will try"])
        self.assertEqual(watch, [{"commitment": "game will split big tickets", "watch": "lanes.game.sustain"},
                                 {"commitment": "game will close the old ones", "watch": "lanes.game.ties"}])

    def test_the_talk_asks_for_the_mark(self):
        self.assertIn("[moves WORD]", oo.TALK)


if __name__ == "__main__":
    unittest.main()
