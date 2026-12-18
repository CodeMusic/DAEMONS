#!/usr/bin/env python3
"""T-893: a ticket's final states, Re-Open and Testing, as tools/tickets.py writes them."""
import sys
import unittest
from argparse import Namespace
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tickets as tk  # noqa: E402

P = {"identifier": "daemons", "fields": {"Testing": 106}}
ST = {"In progress": 2, "Re-Open": 102, "Done": 103, "Cancelled": 105}


class Finish(unittest.TestCase):
    def run_(self, cmd, now, p=P, st=ST, **a):
        rm = mock.Mock()
        rm.versions.return_value = {tk.frm_cycle_on()["name"]: 41}
        with mock.patch.object(tk, "update") as up:
            tk.finish(rm, Namespace(cmd=cmd, **a), "T-1", p, now, st)
        return up.call_args[0][2:]

    def test_the_names(self):
        self.assertEqual(tk.DONE, ("Done", "Closed"))
        self.assertEqual(set(tk.CLOSED), {"Done", "Duplicate", "Cancelled", "Closed", "Superseded"})
        self.assertIn("Re-Open", tk.QUEUED)

    def test_reopen_puts_it_in_this_cycle(self):
        for was in ("Done", "Closed"):
            self.assertEqual(self.run_("reopen", was, reason="the door sticks"),
                             ({"status_id": 102, "fixed_version_id": 41}, "Re-Open: the door sticks"))

    def test_cancel_and_testing(self):
        self.assertEqual(self.run_("cancel", "In progress", reason="not needed"), ({"status_id": 105}, "Cancelled: not needed"))
        self.assertEqual(self.run_("testing", "Done", testing="none")[0], {"custom_fields": [{"id": 106, "value": "Does not require testing"}]})

    def test_refusals(self):
        for cmd, now, extra in (("reopen", "In progress", {"reason": "x"}), ("reopen", "Cancelled", {"reason": "x"}), ("cancel", "Done", {"reason": "x"}),
                                ("testing", "In progress", {"testing": "tested"})):
            with self.assertRaises(SystemExit):
                self.run_(cmd, now, **extra)
        with self.assertRaises(SystemExit):
            self.run_("testing", "Done", p={"identifier": "daemons", "fields": {}}, testing="tested")


if __name__ == "__main__":
    unittest.main()
