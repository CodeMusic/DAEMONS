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
        self.assertEqual(json.loads(body), {"title": "T", "body_md": "words", "type": "daemon", "ticket": "T-1", "sources": [{"title": "a"}]})
        self.assertNotIn("wkey", out)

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

    def test_an_address_is_quoted(self):
        self.answer = (200, {"title": "t", "date": "2021-01-01T", "by": "x", "text": "y"})
        self.run_it("read", "seeing-sharp/a?b")
        self.assertEqual(self.asked[0][1], "/api/posts/seeing-sharp/a%3Fb")


if __name__ == "__main__":
    unittest.main()
