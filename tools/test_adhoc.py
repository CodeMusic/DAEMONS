#!/usr/bin/env python3
"""python3 tools/test_adhoc.py -- T-843: an ad-hoc meeting: who is invited, the ticket's lane first, the caller's question
the first hand, and what is refused."""
import datetime
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adhoc as ah  # noqa: E402
import testhome  # noqa: E402
import tickets as tk  # noqa: E402


def setUpModule():
    testhome.environ(DAEMONS_ORG="first")   # the org as first named, never the site's (T-911)


from test_brief import ISSUES  # noqa: E402

D = datetime.date(2026, 12, 14)


class AdHoc(unittest.TestCase):
    def test_who_is_invited(self):
        self.assertEqual(ah.invited(["Worlds", "hub", "game"]), ["game", "story", "audio", "art", "hub"])
        self.assertEqual(ah.invited(["platform"]), ["hub", "playground", "docs", "ops", "writer"])
        for bad in (["nowhere"], ["../game"], [""]):
            with self.assertRaises(SystemExit):
                ah.invited(bad)

    def test_the_ticket_lane_first_and_the_question_first_hand(self):
        m = ah.make(ISSUES, "the pier", "Is it the boards?", "Chris", ["art", "story", "game"], D, tk.frm_cycle_on(D), "T-1",
                    think=lambda s, u: "game: The boards, yes: T-1 is in progress.")
        self.assertEqual([s["lane"] for s in m["seats"]], ["game", "art", "story"])
        first = m["hands"][0]
        self.assertEqual((first["by"], first["presenter"], first["kind"], first["about"], first["caller"]), ("Chris", "game", "question", "T-1", True))
        self.assertEqual([l["speaker"] for l in first["rounds"][0]], ["Chris", "game"])
        self.assertEqual(first["rounds"][0][1]["text"], "The boards, yes: T-1 is in progress.")
        self.assertIn("is blocked on T-1", " ".join(h["why"] for h in m["hands"][1:]))     # the daemons' own hands follow
        self.assertEqual((m["field"], m["topic"], m["ticketTitle"], m["week"], m["day"]), ("AD-HOC", "the pier", "the pier: boards", 1, 1))
        self.assertTrue(any("the pier" in l["text"] for l in m["seats"][0]["lines"]))

    def test_no_model_the_question_alone(self):
        m = ah.make(ISSUES, "x", "Why?", "Chris", ["story"], D, tk.frm_cycle_on(D))
        self.assertEqual(m["hands"][0]["rounds"], [[{"speaker": "Chris", "text": "Why?"}]])
        self.assertEqual(m["hands"][0]["presenter"], "story")

    def test_refused(self):
        for argv in (["--topic", "t", "--question", "q", "--invite", "game", "--ticket", "rm -rf"],
                     ["--topic", "t", "--question", "q", "--invite", "game", "--id", "../x", "--day", "2026-12-14"]):
            with self.assertRaises(SystemExit):
                ah.main(argv)


if __name__ == "__main__":
    unittest.main()
