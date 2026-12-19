#!/usr/bin/env python3
"""python3 tools/test_workspace.py -- d-Suite 3.5: Markdown into DOCS' blocks, a doc read back, and write_doc never fatal."""
import sys
import unittest
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tickets as tk  # noqa: E402
import workspace as ws  # noqa: E402


class Blocks(unittest.TestCase):
    def test_markdown_into_blocks(self):
        md = "# Monday\n\nThe pier sings\nat night.\n\n- T-1 the pier\n- T-2 the lighthouse\n\n> said the fir\n\n| a | b |\n| 1 | 2 |\n\n## Next\nMore words."
        self.assertEqual(ws.blocks(md), [
            {"type": "heading", "text": "Monday"}, {"type": "paragraph", "text": "The pier sings at night."},
            {"type": "list", "text": "- T-1 the pier\n- T-2 the lighthouse"}, {"type": "quote", "text": "said the fir"},
            {"type": "table", "text": "| a | b |\n| 1 | 2 |"}, {"type": "heading", "text": "Next"}, {"type": "paragraph", "text": "More words."}])
        self.assertEqual(ws.blocks(""), [])
        self.assertEqual(ws.blocks(None), [])

    def test_read_back_numbered(self):
        doc = {"title": "Pier", "handle": "DOC-3", "maker": "agent:game", "folder": "WORLDS", "blocks": [
            {"id": "a", "type": "heading", "text": "Monday", "suggestions": [], "comments": []},
            {"id": "b", "type": "paragraph", "text": "It sings.", "held": {"by": "person:rowan"},
             "suggestions": [{"by": "agent:art", "text": "It hums."}], "comments": [{"by": "person:sam", "text": "Lovely."}]}]}
        out = ws.markdown(doc)
        self.assertIn("# Pier  (DOC-3, by agent:game, in WORLDS)", out)
        self.assertIn("[2] paragraph, person:rowan writing\nIt sings.", out)
        self.assertIn("SUGGESTED by agent:art: It hums.", out)
        self.assertIn("COMMENT by person:sam: Lovely.", out)
        self.assertEqual(ws.block_id(doc, 2), "b")
        with self.assertRaises(SystemExit):
            ws.block_id(doc, 3)

    def test_the_record_as_markdown(self):
        sync = {"seats": [{"lane": "game", "conductor": True, "lines": [{"speaker": "game", "text": "The pier is done."}]},
                          {"lane": "art", "conductor": False, "lines": []}],
                "hands": [{"by": "art", "presenter": "game", "kind": "question", "about": "T-1", "why": "which boards?"}]}
        md = ws.syncup_md(sync)
        self.assertEqual([b["text"] for b in ws.blocks(md)][:4], ["game (Conductor)", "The pier is done.", "art", "(nothing said)"])
        self.assertIn("- art at game (question, T-1): which boards?", md)
        self.assertEqual(ws.lines_md([{"speaker": "game", "text": "Hi."}, {"speaker": "hub", "text": "Hello."}]), "**game**: Hi.\n\n**hub**: Hello.")
        self.assertEqual(ws.liner_md({"lines": [{"section": "SOLOS", "text": "art shipped T-9."}, {"text": "Steady."}]}), "- [SOLOS] art shipped T-9.\n- Steady.")

    def test_share(self):
        sent = []
        def site(rm, base, path, body=None, **k):
            sent.append((path, body))
            return {"doc": {"share": {**body["share"], "fields": ["field-1"]}}}
        with mock.patch.object(ws.tk, "Redmine"), mock.patch.object(ws.tk, "site", site), mock.patch("builtins.print") as said:
            ws.main(["doc", "share", "--lane", "game", "DOC-3", "--field", "Worlds", "--band", "MANIFOLD", "--editor", "field:Worlds"])
        self.assertEqual(sent, [("/api/workspace/docs/DOC-3", {"do": "share", "share": {
            "everyone": False, "fields": ["Worlds"], "bands": ["MANIFOLD"], "actors": [], "editors": ["field:Worlds"]}})])
        said.assert_called_with("DOC-3: shared with MANIFOLD, field-1")

    def test_write_doc_is_never_fatal(self):
        sent = []
        real_site, real_rm = tk.site, tk.Redmine
        try:
            tk.Redmine = lambda lane: lane
            tk.site = lambda rm, base, path, body=None, timeout=30: sent.append((rm, path, body)) or {"handle": "DOC-9"}
            self.assertEqual(ws.write_doc("game", "Minutes", "# Hi\n\nThere.", folder="WORLDS"), "DOC-9")
            self.assertEqual(sent[0][1], "/api/workspace/docs")
            self.assertEqual(sent[0][2]["blocks"][0], {"type": "heading", "text": "Hi"})
            self.assertEqual(sent[0][2]["share"], {"everyone": True})

            def refused(*a, **k):
                raise SystemExit("503 This site keeps no DOCS.")
            tk.site = refused
            self.assertIsNone(ws.write_doc("game", "Minutes", "x"))
        finally:
            tk.site, tk.Redmine = real_site, real_rm


if __name__ == "__main__":
    unittest.main()
