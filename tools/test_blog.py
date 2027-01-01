#!/usr/bin/env python3
"""python3 tools/test_blog.py -- what a post becomes when it is said, and the blog's tool. Nothing is recorded or sent out."""
import contextlib
import io
import json
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import blog  # noqa: E402
import readpost as rp  # noqa: E402


class Said(unittest.TestCase):
    def is_said(self, md, *want):
        self.assertEqual(rp.said(md), list(want))

    def test_marks_are_never_said(self):
        self.is_said("## A *small* head ##\n\nIt is **very** [plain](https://x.org/a_b), `really`.", "A small head.", "It is very plain, really.")
        self.is_said("snake_case_name and _this_ and 2 * 3 * 4", "snake_case_name and this and 2 * 3 * 4.")
        self.is_said("***Both*** and ~~gone~~ &amp; \\*kept\\*", "Both and gone & *kept*.")

    def test_a_wrapped_paragraph_is_one_and_a_list_is_many(self):
        self.is_said("one\ntwo\n\n- a\n- b\n  more\n1. c", "one two.", "a.", "b more.", "c.")
        self.is_said("> quoted\n> on\n\nthen", "quoted on.", "then.")

    def test_what_is_for_the_eye_is_left_to_the_page(self):
        self.is_said("before\n\n```py\nprint('x')\n```\n\n---\n\nafter 🦎\n\n[a]: https://x.org\n<!-- note -->", "before.", "after.")
        self.is_said("![](a.png)\n\n![A lizard.](b.png)\n\nSee https://x.org/y for it.[^1]", "A picture: A lizard.", "See for it.")
        self.is_said("| a | b |\n|---|---|\n| 1 | 2 |", "a, b.", "1, 2.")

    def test_no_ordinary_words_are_lost(self):
        self.is_said("```npm test``` runs it.\n\nStill here.", "npm test runs it.", "Still here.")
        self.is_said("- one\n\n  ```js\n  code\n  ```\n\n> ```\n> code\n> ```\n\nafter", "one.", "after.")
        self.is_said("See https://x.org/a. Then we left. (https://x.org) Here.", "See. Then we left. Here.")
        self.is_said("The `<audio>` element and `a*b*c`.", "The <audio> element and a*b*c.")
        self.is_said("[Note]: this matters a great deal.\n\n[^1]: A footnote.", "[Note]: this matters a great deal.", "A footnote.")
        self.is_said("The answer is\n42. Then we left.", "The answer is 42. Then we left.")
        self.is_said("## About C#\n\n2. two\n3. three", "About C#.", "two.", "three.")
        self.assertEqual(rp.lines("3. Learning C#", "x")[0], "3. Learning C#.")
        self.is_said("It cost [five (5)](https://x.org/a_(b)) at 5 * 3 and 4 * 2.", "It cost five (5) at 5 * 3 and 4 * 2.")

    def test_no_marks_are_left_in(self):
        self.is_said("**bold *it* more** and *it **bold** more*", "bold it more and it bold more.")
        self.is_said("Title\n=====\n\nline\\\nnext", "Title.", "line next.")
        self.is_said("a | b\n--- | ---\n1 | 2\n\nx | y", "a, b.", "1, 2.", "x | y.")

    def test_a_browsers_line_ends(self):
        self.is_said("one\r\n\r\ntwo", "one.", "two.")

    def test_day_mons(self):
        got = " ".join(rp.lines("DAEMONS", "A daemon, and Daemons.\n\n**LANGMUSAI** is a daemon."))
        self.assertNotIn("aemon", got)
        self.assertIn("Daymons", got)

    def test_sentences(self):
        self.assertEqual(rp.sentences("Dr. Who left. Did he? Yes: gone."), ["Dr. Who left.", "Did he?", "Yes:", "gone."])

    def test_a_daemon_with_no_voice_is_refused(self):
        with self.assertRaises(SystemExit):
            rp.record("t", "x", 1, "/nowhere/x.mp3")


class Brief(unittest.TestCase):
    def test_what_is_done_in_hand_and_next_and_nothing_private(self):
        def t(n, status, updated, closed=None):
            return {"subject": f"T-{n} Thing {n}", "status": {"name": status}, "updated_on": f"{updated}T00:00:00Z", "closed_on": closed and f"{closed}T00:00:00Z"}
        issues = [t(1, "Done", "2026-12-30", "2026-12-30"), t(2, "Done", "2026-12-01", "2026-12-01"), t(3, "In progress", "2026-12-20"),
                  t(4, "Ready for Development", "2026-12-20"), t(5, "Backlog", "2026-12-20"), t(6, "Cancelled", "2026-12-30", "2026-12-30")]
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "docs/tickets").mkdir(parents=True)
            (root / "docs/tickets/redmine-export.json").write_text(json.dumps({"projects": {"daemons": {"issues": issues}, "secretive": {"issues": [t(9, "Done", "2026-12-30", "2026-12-30")]}}}))
            (root / "docs/CHANGELOG.md").write_text("# C\n\n## v2 \u2014 2026-12-30\n\n- **New** thing\n\n## v1 \u2014 2026-01-01\n\n- old thing\n")
            (root / "REPOSYMMAP.md").write_text("| `blog/` | [daemons-blog](https://github.com/x/daemons-blog) | THE BLOG |\n| `p/` | [perspective](https://github.com/x/perspective) | unannounced |\n")
            for v in ("v1.9.x/v1.9.1", "v1.10.x/v1.10.2"):
                (root / "ROM RELEASE" / v).mkdir(parents=True)
                (root / "ROM RELEASE" / v / "RELEASE_NOTES.md").write_text(f"# {v}\n\n*Released on a day*\n")
            b = blog.brief(14, blog.datetime.date(2026, 12, 31), root)
        done, doing, after = (b.split(f"## {h}")[1].split("\n## ")[0] for h in ("Done", "Being worked on", "Next in line"))
        self.assertEqual([[n for n in range(1, 10) if f"Thing {n}" in part] for part in (done, doing, after)], [[1], [3], [4]])
        self.assertIn("dashboard#ticket=T-1", done)
        for says in ("New thing", "v1.10.2", "Released on a day", "daemons-blog: THE BLOG"):
            self.assertIn(says, b)
        for never in ("old thing", "unannounced", "v1.9.1", "Thing 9"):
            self.assertNotIn(never, b)


class Tool(unittest.TestCase):
    def setUp(self):
        test = self
        self.asked, self.answer = [], (200, {})

        class H(BaseHTTPRequestHandler):
            def go(self):
                body = self.rfile.read(int(self.headers.get("content-length") or 0))
                test.asked.append((self.command, self.path, self.headers.get("authorization"), body))
                status, out = test.answer
                self.send_response(status)
                if status == 302:
                    self.send_header("location", "/elsewhere")
                self.end_headers()
                self.wfile.write(json.dumps(out).encode())
            do_GET = do_POST = do_PUT = do_DELETE = go

            def log_message(self, *_):
                pass
        self.server = HTTPServer(("127.0.0.1", 0), H)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.dir = Path(t.name)
        env = self.dir / "blog.env"
        env.write_text(f"BLOG_URL=http://127.0.0.1:{self.server.server_port}\nBLOG_WRITER_KEY=wkey\n")
        p = mock.patch.object(blog, "ENV", env)
        p.start()
        self.addCleanup(p.stop)

    def run_it(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            blog.main(list(argv))
        return out.getvalue()

    def test_a_draft_is_sent_with_its_sources_and_the_writers_key(self):
        (self.dir / "d.md").write_text("words"); (self.dir / "s.json").write_text('[{"title": "a"}]')
        self.answer = (201, {"id": 4, "title": "T", "state": "waiting"})
        out = self.run_it("draft", "--title", "T", "--file", str(self.dir / "d.md"), "--sources", str(self.dir / "s.json"), "--ticket", "T-1")
        method, path, key, body = self.asked[0]
        self.assertEqual((method, path, key), ("POST", "/api/drafts", "Bearer wkey"))
        self.assertEqual(json.loads(body), {"title": "T", "body_md": "words", "type": "", "ticket": "T-1", "sources": [{"title": "a"}]})
        self.assertNotIn("wkey", out)

    def test_the_one_reader_reads_a_waiting_draft_with_its_sources(self):
        env = self.dir / "blog.env"
        env.write_text(env.read_text() + "BLOG_READER_KEY=rkey\n")
        self.answer = (200, {"id": 4, "title": "T", "by": "LANGMUSAI", "state": "waiting", "text": "the words",
                             "sources": [{"title": "a", "url": "https://x.org", "note": "why"}, {"title": "b", "url": "https://y.org"}]})
        out = self.run_it("read", "--draft", "4")
        self.assertEqual(self.asked[0][:3], ("GET", "/api/drafts/4", "Bearer rkey"))
        for says in ("the words", "- a  https://x.org  why", "- b  https://y.org\n", "never its words"):
            self.assertIn(says, out)
        self.assertNotIn("rkey", out)
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            self.run_it("read")

    def test_the_plan_a_check_and_a_cover(self):
        env = self.dir / "blog.env"
        env.write_text(env.read_text() + "BLOG_READER_KEY=rkey\n")
        self.answer = (200, {"types": [{"slug": "psychology", "name": "Psychology", "blurb": "Minds.", "guests": False}, {"slug": "daemon", "name": "Daemon entry", "blurb": "x", "guests": True}],
                             "requests": [], "ideas": [{"id": 1, "title": "Loops", "about": "why", "type": "psychology", "note": "Shorter."}], "let_go": [{"title": "Old", "note": ""}]})
        out = self.run_it("desk")
        for says in ("psychology: Psychology. Minds.", "(For guests.)", "Loops: why (Psychology) The user says: Shorter.", "- Old"):
            self.assertIn(says, out)
        (self.dir / "f.json").write_text('[{"kind": "must", "why": "w"}]')
        self.answer = (201, {"must": 1, "suggest": 0})
        self.assertIn("not passed", self.run_it("check", "4", "--mark", "m", "--findings", str(self.dir / "f.json"), "--by", "PROOF"))
        self.assertEqual((self.asked[1][:3], json.loads(self.asked[1][3])), (("PUT", "/api/checks/4", "Bearer rkey"), {"mark": "m", "by": "PROOF", "findings": [{"kind": "must", "why": "w"}]}))
        self.answer = (201, {"id": 2, "entry": 4, "state": "waiting"})
        self.run_it("cover", "4", "--alt", "A door", "--paint", "a door at dusk")
        self.assertEqual((self.asked[2][:2], json.loads(self.asked[2][3])), (("POST", "/api/covers/4"), {"prompt": "a door at dusk", "alt": "A door"}))
        (self.dir / "c.png").write_bytes(b"png")
        self.run_it("cover", "4", "--alt", "A door & a cat", "--file", str(self.dir / "c.png"))
        self.assertEqual(self.asked[3][1::2], ("/api/covers/4?alt=A+door+%26+a+cat", b"png"))
        for bad in (["--paint", "x"], ["--alt", "a"], ["--alt", "a", "--paint", "x", "--file", "y"]):
            with self.assertRaises(SystemExit):
                self.run_it("cover", "4", *bad)
        self.answer = (200, {"file": "4-2.webp", "alt": "A door", "state": "waiting", "picture": "cG5n"})
        self.run_it("cover", "4", "--keep", str(self.dir / "look"))
        self.assertEqual((self.dir / "look.webp").read_bytes(), b"png")

    def test_mine_says_what_each_lacks(self):
        self.answer = (200, {"drafts": [{"id": 4, "state": "waiting", "title": "T", "ticket": "T-1", "whole": {"words": True, "check": False, "cover": False, "reading": False}}]})
        self.assertIn("still without: check, cover, reading", self.run_it("mine"))

    def test_the_blogs_reason_is_given(self):
        self.answer = (409, {"error": "That draft is the author's now."})
        with self.assertRaisesRegex(SystemExit, "409: That draft is the author's now"):
            self.run_it("withdraw", "3")

    def test_a_missing_key_says_where_one_comes_from(self):
        with self.assertRaisesRegex(SystemExit, "BLOG_READER_KEY.*NAMES"):
            self.run_it("reading", "3")
        self.assertEqual(self.asked, [])

    def test_a_redirect_does_not_carry_the_key_on(self):
        self.answer = (302, {})
        with self.assertRaises(SystemExit):
            self.run_it("mine")
        self.assertEqual(len(self.asked), 1)

    def reader_key(self):
        env = self.dir / "blog.env"
        env.write_text(env.read_text() + "BLOG_READER_KEY=rkey\n")

    def test_an_archive_post_is_read_by_langmusai_and_says_so(self):
        self.reader_key()
        self.answer = (201, {"kind": "archive", "id": 40, "title": "Balance", "voice": "author", "own": False, "by": "LANGMUSAI",
                             "text": "Words of the past.", "mark": "abc", "state": "waiting"})
        out = self.run_it("reading", "archive/40")
        self.assertEqual(self.asked[0][:3], ("GET", "/api/aloud/archive/40", "Bearer rkey"))
        self.assertIn("Read by LANGMUSAI, its own voice", out)

        def record(title, text, number, out, name, say):
            Path(out).write_bytes(b"ID3" + b"x" * 2000)
            self.assertEqual((number, name), (blog.READER, "LANGMUSAI"))
            return 61.0
        with mock.patch("readpost.record", record):
            out = self.run_it("reading", "archive/40", "--record")
        method, path, key, body = self.asked[-1]
        self.assertEqual((method, key), ("PUT", "Bearer rkey"))
        self.assertTrue(path.startswith("/api/readings/archive/40?"))
        self.assertIn("by=daemon%3A399", path)
        self.assertIn("mark=abc", path)
        self.assertIn("61 seconds", out)

    def test_a_daemons_own_post_is_read_in_its_own_voice(self):
        self.reader_key()
        self.answer = (201, {"kind": "entry", "id": 3, "title": "T", "voice": "daemon:399", "own": True, "by": "LANGMUSAI", "text": "w", "mark": "m", "state": "waiting"})
        with mock.patch("readpost.record", lambda title, text, number, out, name, say: (Path(out).write_bytes(b"ID3"), 30.0)[1]):
            self.run_it("reading", "3", "--record")
        self.assertTrue(self.asked[-1][1].startswith("/api/readings/3?"))

    def test_what_is_due_is_listed_and_a_post_is_said_plainly(self):
        self.reader_key()
        self.answer = (200, {"every": False, "total": 1, "due": [{"kind": "entry", "id": 3, "title": "T", "by": "LANGMUSAI", "own": True, "chars": 900}]})
        out = self.run_it("readings", "--most", "2")
        self.assertEqual(self.asked[0][:2], ("GET", "/api/readings/due?most=2"))
        self.assertIn("only the daemons' own posts", out)
        self.assertIn("entry/3  T", out)
        with self.assertRaisesRegex(SystemExit, "not a post"):
            blog.target("drafts/3")
        self.assertEqual(blog.target("archive/40"), ("archive", 40))

    def test_an_address_is_quoted(self):
        self.answer = (200, {"title": "t", "date": "2021-01-01T", "by": "x", "text": "y"})
        self.run_it("read", "seeing-sharp/a?b")
        self.assertEqual(self.asked[0][1], "/api/posts/seeing-sharp/a%3Fb")


if __name__ == "__main__":
    unittest.main()
