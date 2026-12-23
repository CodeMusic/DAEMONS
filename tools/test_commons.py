#!/usr/bin/env python3
"""python3 tools/test_commons.py -- d-Suite stage 6: THE COMMONS from a lane (tools/commons.py), and FRM/COMMONS.md's KEEL."""
import contextlib
import io
import json
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import commons as cm  # noqa: E402
import testhome  # noqa: E402
import tickets as tk  # noqa: E402


def setUpModule():
    testhome.environ(DAEMONS_ORG="first")   # the org as first named, never the site's (T-911)


LINE = {"id": "CM-1", "kind": "norm", "line": "A design note first.", "from": "retro", "dial": None, "value": None, "trial": None, "state": "proposed", "keel": None}
VIEW = {"cultures": [{"id": "field-1", "name": "Worlds", "charter": [dict(LINE, id="CM-2", kind="word", line="BLOOM", trial="R2C2F", state="trial")],
                      "waiting": [], "table": [LINE]}, {"id": "manifold", "name": "MANIFOLD", "charter": [], "waiting": [], "table": []}]}


class Lane(unittest.TestCase):
    def setUp(self):
        self.sent = []
        self.old = (tk.site, tk.Redmine)
        tk.Redmine = lambda lane: object()

        def site(rm, base, path, body=None):
            self.sent.append((path, body))
            if body is None:
                return VIEW
            if body["do"] == "propose":
                return {"line": dict(LINE, state="refused" if "rank" in body["line"].lower() else "proposed", keel="nothing ranked")}
            return {"spread": [1, 2]} if body.get("to") == "kept" else {}
        tk.site = site

    def tearDown(self):
        tk.site, tk.Redmine = self.old

    def run_(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            cm.main(list(argv))
        return out.getvalue()

    def test_show_and_table(self):
        out = self.run_("show", "--lane", "game")
        self.assertIn("## Worlds", out)
        self.assertIn("- **WORD** BLOOM _(retro, on trial from R2C2F; CM-2)_", out)
        self.assertIn("_Nothing waits._", out)
        self.assertIn("## THE TABLE: Worlds", self.run_("table", "--lane", "game", "--culture", "Worlds"))
        with self.assertRaises(SystemExit):
            self.run_("show", "--lane", "game", "--culture", "nowhere")

    def test_propose_call_look_back(self):
        self.assertIn("on THE TABLE", self.run_("propose", "--lane", "game", "--culture", "field-1", "--kind", "norm", "--line", "A design note first.", "--from", "retro"))
        self.assertEqual(self.sent[-1][1]["from"], "retro")
        self.assertIn("REFUSED by THE KEEL", self.run_("propose", "--lane", "game", "--culture", "field-1", "--kind", "norm", "--line", "Rank the lanes."))
        with self.assertRaises(SystemExit):
            self.run_("propose", "--lane", "game", "--culture", "field-1", "--kind", "dial", "--line", "Shorter")
        self.assertIn("parked", self.run_("call", "--lane", "game", "CM-1", "--objection", "Too slow."))
        self.assertEqual(self.sent[-1][1], {"do": "call", "id": "CM-1", "passed": False, "objections": "Too slow."})
        self.assertIn("offered to 2 more", self.run_("look-back", "--lane", "game", "CM-2", "kept"))
        with self.assertRaises(SystemExit):
            self.run_("look-back", "--lane", "game", "CM-2", "changed")
        self.assertFalse(any(b and b.get("do") == "rule" for _, b in self.sent), "only the user rules")


class Talk(unittest.TestCase):
    def test_a_line_carries_each_members_hand(self):
        md = cm.line_md(dict(LINE, hands=[{"lane": "game", "say": "consent", "why": "open to trying it"},
                                          {"lane": "art", "say": "object", "why": "uneasy today"}]))
        self.assertIn("THE TALK: game consents (open to trying it); art OBJECTS (uneasy today)", md)
        self.assertNotIn("THE TALK", cm.line_md(LINE))


class Charter(unittest.TestCase):
    """6.3: a Field's CHARTER as words for a brief: the dials it holds read for it, norms, rituals and words; '' when empty"""
    def test_words(self):
        c = {"name": "Worlds", "charter": [dict(LINE, kind="norm"), dict(LINE, kind="word", line="BLOOM"), dict(LINE, kind="tool", line="A button")]}
        dials = [{"id": "retros", "name": "Retros", "kind": "choice", "choices": [["cycle", "Every cycle"], ["revolution", "One a Revolution"]],
                  "value": "revolution", "company": "cycle", "heldBy": "Worlds"},
                 {"id": "hands", "name": "Hands", "kind": "number", "value": 4, "company": 4, "heldBy": None}]
        w = cm.charter_words(c, dials)
        self.assertIn("The Worlds Field's CHARTER", w)
        self.assertIn("Its dials: Retros: One a Revolution (the company's: Every cycle)", w)
        self.assertIn("Spoken norms: A design note first.", w)
        self.assertIn("Its words: BLOOM", w)
        self.assertNotIn("Hands", w)
        self.assertNotIn("A button", w, "a TOOL is a ticket, not a line of the brief")
        self.assertEqual(cm.charter_words({"name": "Worlds", "charter": []}, dials[1:]), "")

    def test_unreachable_is_quiet(self):
        old = tk.Redmine
        try:
            tk.Redmine = lambda lane: (_ for _ in ()).throw(SystemExit("no key"))
            self.assertEqual(cm.field_charter("game", "Worlds"), "")
        finally:
            tk.Redmine = old
        self.assertEqual(cm.lane_field("game"), "Worlds")
        self.assertEqual(cm.lane_field("nobody"), "")


class Tools(unittest.TestCase):
    def test_a_passed_tool_becomes_a_ticket_once(self):
        said = []

        def say(body=None):
            if body is None:
                return {"cultures": [{"id": "field-1", "name": "Worlds"}]}
            said.append(body)
            return {"tools": [{"id": "CM-7", "culture": "field-1", "line": "A button | that plays the song"}]} if body["do"] == "tools" else {"tools": []}
        made = []
        ids = cm.file_tools(None, "ops", say, run=lambda o: made.append(o) or "T-900")
        self.assertEqual(ids, ["T-900"])
        self.assertEqual(made[0]["title"], "Worlds wants: A button / that plays the song")
        self.assertEqual(made[0]["project"], "daemons")
        self.assertEqual(made[0]["source"], "THE COMMONS, Worlds (CM-7)")
        self.assertEqual(said[-1], {"do": "filed", "id": "CM-7", "ticket": "T-900"})
        said.clear()
        self.assertEqual(cm.file_tools(None, "ops", say, run=lambda o: None), [])
        self.assertEqual([b["do"] for b in said], ["tools"], "not filed: not marked")


class Keel(unittest.TestCase):
    def test_the_keel_block_reads_and_refuses(self):
        s = (Path(__file__).resolve().parent.parent / "FRM" / "COMMONS.md").read_text(encoding="utf8")
        k = json.loads(re.search(r"```keel\s*\n([\s\S]*?)\n```", s).group(1))
        self.assertIn("reviewers", k["dials"])
        words = [(w["line"], re.compile(w["re"], re.I)) for w in k["words"]]
        self.assertEqual(len(words), 8)
        hit = lambda line: [l for l, r in words if r.search(line)]  # noqa: E731
        self.assertTrue(hit("Pay the Worlds lanes double."))
        self.assertTrue(hit("Rank the lanes by tickets closed."))
        self.assertEqual(hit("We write a design note before any ticket over three days."), [])


if __name__ == "__main__":
    unittest.main()
