#!/usr/bin/env python3
"""python3 tools/test_route.py -- THE ROUTE in tickets.py on fakes: no Redmine, no network."""
import contextlib
import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import testhome  # noqa: E402
import tickets as tk  # noqa: E402


def setUpModule():
    testhome.environ(DAEMONS_ORG="first")   # the org as first named, never the site's (T-911)


class Rm:
    lane, _key = "story", "k"

    def __init__(self):
        self.calls = []

    def call(self, method, path, body=None):
        self.calls.append((method, path, body))
        return {"user": {"id": 7, "login": "lane-story"}}


PLAIN = {"lane": "story", "sent": {"count": 0, "tickets": []}, "field": None}
CONDUCTOR = {"lane": "hub", "sent": {"count": 0, "tickets": []},
             "field": {"id": "field-3", "name": "Platform", "waiting": {"count": 1, "tickets": [{"id": "T-9", "title": "x"}]}}}


class Route(unittest.TestCase):
    def setUp(self):
        self.site, self.asked = tk.site, []

    def tearDown(self):
        tk.site = self.site

    def answer(self, got):
        def site(rm, base, path, body=None, timeout=30):
            self.asked.append((path, body))
            if isinstance(got, BaseException):
                raise got
            return got
        tk.site = site

    def test_mine_says_what_waits_at_a_conductors_field(self):
        self.answer(PLAIN)
        self.assertEqual(tk.route_lines("story", tk.routed(Rm())), [])
        self.answer(CONDUCTOR)
        lines = tk.route_lines("hub", tk.routed(Rm()))
        self.assertEqual(len(lines), 1)
        self.assertIn("1 ticket(s) wait at Platform for its Conductor (T-9)", lines[0])

    def test_a_site_that_is_away_never_stops_mine(self):
        self.answer(SystemExit(3))
        self.assertIsNone(tk.routed(Rm()))
        self.assertEqual(tk.route_lines("story", None), [])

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
