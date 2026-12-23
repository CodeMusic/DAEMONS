#!/usr/bin/env python3
"""python3 tools/test_tickets_mind.py -- T-905: what `tickets.py mind --let-go` lets go of. No PRAXIS, no site, no Redmine."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tickets  # noqa: E402


class LetGo(unittest.TestCase):
    def test_nothing_without_let_go(self):
        self.assertIsNone(tickets.let_go_of(None, None))
        self.assertIsNone(tickets.let_go_of(None, "E-155"), "--about alone, with no --let-go, lets go of nothing")

    def test_its_own_topic(self):
        self.assertEqual(tickets.let_go_of("E-155", None), "E-155")
        self.assertEqual(tickets.let_go_of("E-155", "E-155"), "E-155")

    def test_about_names_the_topic_of_a_bare_let_go(self):
        # `--let-go --about E-155`: argparse gives --let-go its const, "", and --about the topic
        self.assertEqual(tickets.let_go_of("", "E-155"), "E-155", "never everything the lane holds")

    def test_everything_only_when_bare_and_alone(self):
        self.assertEqual(tickets.let_go_of("", None), "")
        self.assertEqual(tickets.let_go_of("", ""), "")

    def test_two_topics_are_refused(self):
        with self.assertRaises(SystemExit):
            tickets.let_go_of("E-154", "E-155")

    def test_the_command_line_reads_them_so(self):
        """the command line as a session types it, with the lane and the site stood in for, so nothing is let go"""
        seen = []
        real_redmine, real_mind, real_argv = tickets.Redmine, tickets.mind, sys.argv
        tickets.Redmine = lambda lane=None: lane
        tickets.mind = lambda rm, hold, about, source, let_go, private: seen.append(tickets.let_go_of(let_go, about))
        try:
            for argv, want in ((["--let-go", "--about", "E-155"], "E-155"), (["--let-go", "E-155"], "E-155"),
                               (["--about", "E-155", "--let-go"], "E-155"), (["--let-go"], "")):
                seen.clear()
                sys.argv = ["tickets.py", "mind", "--lane", "playground", *argv]
                tickets.main()
                self.assertEqual(seen, [want], argv)
        finally:
            tickets.Redmine, tickets.mind, sys.argv = real_redmine, real_mind, real_argv


if __name__ == "__main__":
    unittest.main()
