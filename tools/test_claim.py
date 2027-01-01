#!/usr/bin/env python3
"""tickets.py claim: a post for the blog has no branch, so writer may claim one without naming any."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tickets as tk  # noqa: E402

P = {"fields": {"Branch": 7}}
READY = {"status": {"name": "Ready for Development"}}


class Claim(unittest.TestCase):
    def test_writer_needs_no_branch(self):
        self.assertEqual(tk.claimed(P, "T-1", READY, {"id": 12, "login": "lane-writer"}, None),
                         ({"assigned_to_id": 12}, "Claimed by lane-writer."))

    def test_nor_does_any_channel_of_the_blog(self):
        for lane in tk.BLOG_LANES:
            self.assertEqual(tk.claimed(P, "T-1", READY, {"id": 9, "login": f"lane-{lane}"}, None)[0], {"assigned_to_id": 9})

    def test_every_other_lane_names_one(self):
        game = {"id": 3, "login": "lane-game"}
        with self.assertRaises(SystemExit):
            tk.claimed(P, "T-1", READY, game, None)
        self.assertEqual(tk.claimed(P, "T-1", READY, game, "main"),
                         ({"assigned_to_id": 3, "custom_fields": [{"id": 7, "value": "main"}]}, "Claimed by lane-game on main."))

    def test_not_from_another_lane(self):
        taken = {"status": {"name": "In progress"}, "assigned_to": {"id": 3, "name": "Lane game"}}
        with self.assertRaises(SystemExit):
            tk.claimed(P, "T-1", taken, {"id": 12, "login": "lane-writer"}, None)


if __name__ == "__main__":
    unittest.main()
