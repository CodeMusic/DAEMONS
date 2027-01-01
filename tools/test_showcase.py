#!/usr/bin/env python3
"""Tests for the ShowCase (T-930): which finished tickets each channel presents, and which are only listed."""
import sys
import types
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import showcase as s  # noqa: E402
import testhome  # noqa: E402


def setUpModule():
    testhome.isolate()   # a home of its own, only while this file's tests run (T-910)
    testhome.environ(DAEMONS_ORG="first")   # the org as first named, never the site's (T-911)


def f(ticket, lead="game", estimate="", title=None):
    return {"ticket": ticket, "title": title or ticket, "lead": lead, "estimate": estimate}


class Chosen(unittest.TestCase):
    def test_two_a_channel_pictures_first(self):
        shown, also = s.chosen([f("T-1"), f("T-2"), f("T-3"), f("E-9", "hub")], {"T-3"})
        self.assertEqual([x["ticket"] for x in shown], ["T-3", "T-1", "E-9"])
        self.assertEqual([x["ticket"] for x in also], ["T-2"])

    def test_then_the_larger_estimate(self):
        shown, _ = s.chosen([f("T-1", estimate="2"), f("T-2", estimate="8"), f("T-3", estimate="5")], set())
        self.assertEqual([x["ticket"] for x in shown], ["T-2", "T-3"])

    def test_a_tie_goes_by_ticket_order(self):          # Review Focus 5
        every = [f("C-4"), f("T-30"), f("T-4"), f("E-1")]
        self.assertEqual([x["ticket"] for x in s.chosen(every, set())[0]], ["T-4", "T-30"])
        self.assertEqual(s.chosen(every, set()), s.chosen(list(reversed(every)), set()))

    def test_no_channel_is_only_listed(self):
        shown, also = s.chosen([f("T-1", lead=None)], {"T-1"})
        self.assertEqual((shown, [x["ticket"] for x in also]), ([], ["T-1"]))

    def test_a_showcases_own_title(self):
        self.assertEqual(s.SUBJECT.match("ShowCase R2C1F: what the cycle finished").group(1), "R2C1F")
        self.assertEqual(s.SUBJECT.match("ShowCase R3L: what").group(1), "R3L")
        self.assertIsNone(s.SUBJECT.match("The ShowCase page"))


class Listing(unittest.TestCase):
    def test_what_is_presented_and_what_is_also_finished(self):
        demo = types.ModuleType("demoaudio")   # a stand-in: the real one needs numpy and the companion
        demo.features = lambda cy: [f("T-1"), f("T-2"), f("T-3"), f("C-5", "docs"), f("E-9", None)]
        demo.pictures = lambda ticket: ["a.png"] if ticket in ("T-3", "C-5") else []
        demo.daemon_of = lambda lane: None if lane == "docs" else ("NAME", 1)
        with mock.patch.dict(sys.modules, {"demoaudio": demo}):
            got = s.listing({"name": "R2C1F"})
        self.assertEqual(got, {"cycle": "R2C1F", "presented": ["T-3", "T-1"], "also": [
            {"ticket": "T-2", "title": "T-2", "lane": "game"},
            {"ticket": "C-5", "title": "C-5", "lane": "docs"},   # its channel has no daemon: listed, still its own
            {"ticket": "E-9", "title": "E-9", "lane": None}]})


if __name__ == "__main__":
    unittest.main()
