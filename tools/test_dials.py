#!/usr/bin/env python3
"""python3 tools/test_dials.py -- a dial's value from the site, else the last read, else its start. Nothing is asked."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dials as d  # noqa: E402
import resonance as rs  # noqa: E402


class Values(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.last = Path(t.name) / "new" / "dials.json"
        for p in (mock.patch.object(d, "LAST", self.last), mock.patch.object(d.tk, "Redmine")):
            p.start()
            self.addCleanup(p.stop)

    def site(self, *answer):
        got = {"dials": [{"id": k, "value": v} for k, v in answer]}
        return mock.patch.object(d.tk, "site", return_value=got)

    def away(self, how=3):
        return mock.patch.object(d.tk, "site", side_effect=SystemExit(how))

    def test_the_site_then_the_last_read_then_the_start(self):
        with self.away():
            self.assertEqual((d.value("at-once"), d.values()[1]), (2, "where it starts"))
        with self.site(("at-once", 3)):
            self.assertEqual((d.value("at-once"), d.values()[1]), (3, "EUDAIMONIA"))
        with self.away():
            self.assertEqual((d.value("at-once"), d.values()[1]), (3, "the last value read"))
            self.assertEqual(d.value("parallax"), "month")   # one the site never named

    def test_a_broken_last_read_is_the_start(self):
        self.last.parent.mkdir()
        self.last.write_text("{")
        with self.away("500"):
            self.assertEqual(d.value("at-once"), 2)

    def test_a_dial_the_list_does_not_hold_is_left_out(self):
        with self.site(("gone", 1)):
            self.assertNotIn("gone", d.values()[0])
            self.assertEqual(json.loads(self.last.read_text()), {"gone": 1})

    def test_resonance_reads_what_it_is_set_to(self):
        with self.site(("at-once", 4)):
            self.assertEqual(rs.at_once_dial(), 4)


if __name__ == "__main__":
    unittest.main()
