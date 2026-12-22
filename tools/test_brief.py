#!/usr/bin/env python3
"""python3 tools/test_brief.py -- T-838: the role briefs, from a slice of the export (no Redmine, gh or site)."""
import datetime
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import brief as br  # noqa: E402
import testhome  # noqa: E402
import tickets as tk  # noqa: E402


def setUpModule():
    testhome.environ(DAEMONS_ORG="first")   # the org as first named, never the site's (T-911)


NOW = datetime.datetime(2026, 12, 16, 12, tzinfo=datetime.timezone.utc)


def issue(key, lane, status, title, closed=None, blocked=None, cycle=None, commits=None, journals=(), project="DAEMONS"):
    return {"id": int(key.split("-")[1]), "subject": f"{key} {title}", "status": {"name": status}, "project": {"name": project},
            "assigned_to": {"name": f"Lane {lane}"} if lane else None, "closed_on": closed,
            **({"fixed_version": {"name": cycle}} if cycle else {}), "journals": list(journals),
            "custom_fields": [{"name": "Ticket", "value": key}, {"name": "Blocked on", "value": blocked}, {"name": "Commits", "value": commits}]}


def note(lane, text, at="2026-12-15T10:00:00Z"):
    return {"user": {"name": f"Lane {lane}"}, "notes": text, "created_on": at}


ISSUES = [
    issue("T-1", "game", "In progress", "the pier: boards", cycle="R1C3H"),
    issue("T-2", "game", "Code Review", "the bridge"),
    issue("T-3", "game", "Cycle Backlog", "the lighthouse", cycle="R1C3H"),
    issue("T-4", "game", "Closed", "the harbour", closed="2026-12-10T10:00:00Z", commits="engineGba@abc DAEMONS@def", cycle="R1C3H"),
    issue("T-5", "game", "Closed", "long ago", closed="2026-11-01T10:00:00Z", commits="DAEMONS@old"),
    issue("T-6", "art", "In progress", "a sprite", blocked="T-1", cycle="R1C3H",
          journals=[note("game", "**Approve** -- looks right"), note("game", "The layout here couples the menu to the map; keep them apart."),
                    note("game", "The user said: the design is fine"), note("game", "**Changes needed**", at="2026-11-01T10:00:00Z")]),
    issue("T-7", "story", "Awaiting Feedback", "which ending"),
    issue("C-8", "app", "In progress", "a phone thing", project="COMPANION"),
]
DUE = {"R1C3H": "2026-12-20"}


class Briefs(unittest.TestCase):
    def test_engineer(self):
        b = br.engineer(ISSUES, "game", NOW, DUE, prs=[{"lane": "game", "url": "u1"}, {"lane": "art", "url": "u2"}], on=True)
        self.assertEqual([r["id"] for r in b["working"]["shown"]], ["T-1"])
        self.assertEqual(b["working"]["shown"][0]["expected"], "2026-12-20")
        self.assertEqual([r["id"] for r in b["waiting"]["shown"]], ["T-2"])
        self.assertEqual([r["id"] for r in b["cycle backlog"]["shown"]], ["T-3"])
        self.assertEqual([r["id"] for r in b["finished"]["shown"]], ["T-4"])           # not the one long ago
        self.assertNotIn("expected", b["finished"]["shown"][0])
        self.assertEqual(b["commits"], ["engineGba@abc", "DAEMONS@def"])
        self.assertEqual(b["prs"], [{"lane": "game", "url": "u1"}])
        self.assertEqual(b["reviews"], [{"id": "T-6", "said": "Approve"}])              # the old one is not lately
        self.assertEqual([a["id"] for a in b["architecture"]], ["T-6"])                 # its own word, not the user's passed on
        self.assertEqual((b["load"], b["projects"]), (3, {"DAEMONS": 3}))
        w = br.words(b)
        self.assertIn("(on shift now)", w)
        self.assertIn("T-1 the pier (expected 2026-12-20)", w)
        self.assertIn("Reviews it gave: T-6 Approve.", w)

    def test_conductor(self):
        b = br.conductor(ISSUES, "Worlds", NOW, DUE, on={"game": True, "art": False})
        self.assertEqual([l["lane"] for l in b["lanes"]], ["game", "story", "audio", "art"])
        self.assertEqual([(r["id"], r["on"]) for r in b["blocked"]["shown"]], [("T-6", "T-1"), ("T-7", "an answer")])
        self.assertEqual([r["id"] for r in b["cycle backlog"]["shown"]], ["T-3"])
        self.assertIsNone(b["initiative"])
        w = br.words(b)
        self.assertIn("No Initiative is recorded yet.", w)
        self.assertIn("The art lane (off shift or away now)", w)
        self.assertNotIn("C-8", w)                                                    # another Field's

    def test_navigator(self):
        b = br.navigator(ISSUES, NOW, tk.frm_named("R1C3H"))
        worlds = b["fields"][0]
        self.assertEqual((worlds["field"], worlds["cycle tickets"], worlds["closed"]), ("Worlds", 4, 1))
        self.assertEqual(worlds["who is on what"]["game"], ["T-1"])
        self.assertIsNone(b["score"])
        self.assertIn("THE SCORE (its Quests and Initiatives) is not kept anywhere yet.", br.words(b))

    def test_from_the_command_line(self):
        with tempfile.TemporaryDirectory() as t:
            export = Path(t) / "export.json"
            export.write_text(json.dumps({"projects": {"daemons": {"issues": ISSUES, "versions": [{"name": "R1C3H", "due_date": "2026-12-20"}]}}}))
            out = StringIO()
            with redirect_stdout(out):
                self.assertEqual(br.main(["engineer", "game", "--offline", "--json", "--export", str(export)]), 0)
            self.assertEqual(json.loads(out.getvalue())["lane"], "game")
            with self.assertRaises(SystemExit):
                br.main(["engineer", "nobody", "--offline", "--export", str(export)])


class Resonance(unittest.TestCase):
    """T-855: each brief carries only the LINER NOTES lines routed to it"""
    NOTES = {"cycle": "R1C2F", "lines": [
        {"part": "SOLOS", "text": "hub answered its reviews in two hours.", "routes": ["oneone:hub", "conductor:Platform", "hr:hub"]},
        {"part": "TUNING", "text": "What keeps Worlds' tickets resting?", "routes": ["navigator", "conductor:Worlds"]}]}

    def test_each_brief_takes_its_own_lines(self):
        self.assertEqual(br.liner("oneone:hub", self.NOTES)["lines"], [{"part": "SOLOS", "text": "hub answered its reviews in two hours."}])
        self.assertEqual([l["text"] for l in br.liner("conductor:Worlds", self.NOTES)["lines"]], ["What keeps Worlds' tickets resting?"])
        self.assertEqual(br.liner("oneone:game", self.NOTES)["lines"], [])

    def test_words_say_kudos_and_questions(self):
        self.assertIn("Kudos to say aloud: hub answered", br.resonance_words(br.liner("oneone:hub", self.NOTES)))
        self.assertIn("as a question, never a verdict", br.resonance_words(br.liner("navigator", self.NOTES)))
        self.assertEqual(br.resonance_words(br.liner("oneone:game", self.NOTES)), "")


if __name__ == "__main__":
    unittest.main()
