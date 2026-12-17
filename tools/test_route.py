#!/usr/bin/env python3
"""python3 tools/test_route.py -- THE ROUTE in tickets.py on fakes: no Redmine, no network."""
import contextlib
import io
import os
import sys
import unittest
from pathlib import Path

os.environ["DAEMONS_ORG"] = "first"   # the org as first named, never the site's
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tickets as tk  # noqa: E402


class Rm:
    lane, _key = "story", "k"

    def __init__(self):
        self.calls = []

    def call(self, method, path, body=None):
        self.calls.append((method, path, body))
        return {"user": {"id": 7, "login": "lane-story"}}


SENT = {"lane": "story", "field": None,
        "sent": {"count": 2, "tickets": [{"id": "T-801", "title": "A spec", "status": "Backlog", "by": "person:admin"},
                                         {"id": "E-120", "title": "The roster", "status": "Backlog", "by": "lane:hub"}]}}
CONDUCTOR = {"lane": "hub", "sent": {"count": 0, "tickets": []},
             "field": {"id": "field-3", "name": "Platform", "waiting": {"count": 1, "tickets": [{"id": "T-9", "title": "x"}]}}}


class Route(unittest.TestCase):
    def setUp(self):
        self.site, self.update, self.updated, self.asked = tk.site, tk.update, [], []
        tk.update = lambda rm, key, issue, note: self.updated.append((key, issue, note))

    def tearDown(self):
        tk.site, tk.update = self.site, self.update

    def answer(self, got):
        def site(rm, base, path, body=None, timeout=30):
            self.asked.append((path, body))
            if isinstance(got, BaseException):
                raise got
            return got
        tk.site = site

    def test_mine_says_what_was_sent_and_what_waits(self):
        self.answer(SENT)
        self.assertEqual(tk.route_lines("story", tk.routed(Rm())),
                         ["2 ticket(s) were sent to lane story on THE ROUTE (T-801, E-120): python3 tools/tickets.py take --lane story"])
        self.answer(CONDUCTOR)
        lines = tk.route_lines("hub", tk.routed(Rm()))
        self.assertEqual(len(lines), 1)
        self.assertIn("1 ticket(s) wait at Platform for its Conductor (T-9)", lines[0])

    def test_a_site_that_is_away_never_stops_mine(self):
        self.answer(SystemExit(3))
        self.assertIsNone(tk.routed(Rm()))
        self.assertEqual(tk.route_lines("story", None), [])

    def test_take_makes_each_its_own_and_leaves_its_status(self):
        self.answer(SENT)
        with contextlib.redirect_stdout(io.StringIO()) as out:
            took = tk.take(Rm())
        self.assertEqual(took, ["T-801", "E-120"])
        self.assertEqual(self.updated[0], ("T-801", {"assigned_to_id": 7}, "Taken by lane-story from THE ROUTE (sent by admin)."))
        self.assertEqual(self.updated[1][2], "Taken by lane-story from THE ROUTE (sent by hub).")
        self.assertIn("T-801: lane-story's now", out.getvalue())

    def test_take_only_what_was_named_and_only_what_was_sent(self):
        self.answer(SENT)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(tk.take(Rm(), ["e-120"]), ["E-120"])
        with self.assertRaises(SystemExit) as e:
            tk.take(Rm(), ["T-5"])
        self.assertIn("not sent to lane story", str(e.exception))
        self.answer(SystemExit(3))
        with self.assertRaises(SystemExit):
            tk.take(Rm())
        self.assertEqual(len(self.updated), 1)

    def test_a_conductor_routes_or_sends_back(self):
        self.answer({})
        with contextlib.redirect_stdout(io.StringIO()):
            tk.route(Rm(), "T-9", to="ops")
            tk.route(Rm(), "T-9", back=True)
        self.assertEqual(self.asked, [("/api/routing", {"ticket": "T-9", "lane": "ops"}), ("/api/routing", {"ticket": "T-9", "back": True})])
        for bad in ({}, {"to": "ops", "back": True}):
            with self.assertRaises(SystemExit):
                tk.route(Rm(), "T-9", **bad)


if __name__ == "__main__":
    unittest.main()
