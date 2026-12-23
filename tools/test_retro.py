#!/usr/bin/env python3
"""python3 tools/test_retro.py -- the daemons' retros on stand-ins: no Redmine, no hub, no site, no GitHub."""
import datetime
import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import retro as r  # noqa: E402
import testhome  # noqa: E402


def setUpModule():
    testhome.isolate()   # a home of its own, only while this file's tests run (T-910)
    testhome.environ(DAEMONS_ORG="first")   # the org as first named, never the site's (T-911)


at = lambda day, hour=9: datetime.datetime(2026, 12, day, hour).timestamp()  # noqa: E731


class Due(unittest.TestCase):
    def setUp(self):
        for f in r.KEPT.glob("*.json"):
            f.unlink()

    def test_the_first_is_R1C2F_on_its_monday_after(self):
        self.assertEqual(r.due(at(7))[0], "nothing")        # R1C1F ended yesterday: before FIRST
        self.assertEqual(r.due(at(13, 23))[0], "nothing")
        what, cy, _ = r.due(at(14, 0))
        self.assertEqual((what, cy["name"]), ("open", "R1C2F"))

    def test_open_then_tend_then_finish_then_nothing(self):
        st = {"cycle": "R1C2F", "began": at(14), "rooms": {}}
        r.save(st)
        self.assertEqual(r.due(at(14))[0], "open")          # a run that died part way carries on
        self.assertEqual(os.stat(r.KEPT / "R1C2F.json").st_mode & 0o777, 0o600)
        r.save({**st, "opened": at(14)})
        self.assertEqual(r.due(at(14, 20))[0], "tend")
        self.assertEqual(r.due(at(15, 5))[0], "finish")
        r.save({**st, "opened": at(14), "finished": at(15)})
        self.assertEqual(r.due(at(15, 6))[0], "nothing")

    def test_one_missed_for_days_is_let_be(self):
        self.assertEqual(r.due(at(18))[0], "nothing")


class Words(unittest.TestCase):
    def test_only_lines_as_asked(self):
        said = ("Sure!\n**START (T-1):** Write the tests first \u2014 always\n- keep [t-2]: Send the picture sheets\nSTOP: Guessing at things\n"
                "STOP (T-9): Guessing at others' tickets\nDIAL (T-1): One ticket a wake\nSTART (T-2): Another one entirely")
        ids = {"T-1", "T-2"}
        self.assertEqual(r.lines_said(said, "levelup", [], ids), {"start": "Write the tests first, always (T-1)", "keep": "Send the picture sheets (T-2)"})
        self.assertIn("dial", r.lines_said(said, "finetuning", [], ids))
        self.assertEqual(r.lines_said("START (T-1): the hidden number is here", "levelup", [re.compile("hidden number")], ids), {})

    def test_no_patterns_no_retro(self):
        was, r.MAIN = r.MAIN, Path(tempfile.mkdtemp())
        try:
            self.assertRaises(r.Trouble, r.secret_patterns)
        finally:
            r.MAIN = was

    def test_an_empty_patterns_file_is_none(self):
        was, r.MAIN = r.MAIN, Path(tempfile.mkdtemp())
        (r.MAIN / "docs/private").mkdir(parents=True)
        (r.MAIN / "docs/private/secrets_patterns.txt").write_text("# none\n## SECRETS 1\n")
        try:
            self.assertRaises(r.Trouble, r.secret_patterns)
        finally:
            r.MAIN = was

    def test_a_ticket_already_opened_is_taken_up(self):
        class RM:
            def __init__(self, lane):
                pass

            def issues(self, project):
                field = lambda k: [{"name": "Ticket", "value": k}]  # noqa: E731
                says = "**LevelUp++ for R1C2F: the daemons' retro** (*tools/retro.py*)"
                return [{"status": {"name": "Superseded"}, "description": says, "custom_fields": field("T-900-clash-1")},
                        {"status": {"name": "Backlog"}, "description": says, "custom_fields": field("T-901")}]
        was, r.tk.Redmine, asked, py = r.tk.Redmine, RM, [], r.tickets_py
        r.tickets_py = lambda *a: asked.append(a) or "T-902: opened, x"
        try:
            self.assertEqual(r.ticket_for({"cycle": "R1C2F", "kind": "levelup"}), "T-901")
            self.assertEqual(asked, [])
            self.assertEqual(r.ticket_for({"cycle": "R2C1F", "kind": "levelup"}), "T-902")
        finally:
            r.tk.Redmine, r.tickets_py = was, py

    def test_the_page_escapes(self):
        cy = r.tk.frm_named("R1C2F")
        st = {"kind": "levelup", "boards": {"Worlds": {"todo": ["<b>x</b>"], "entries": [{"column": "keep", "text": "<script>", "hearts": 2, "by": "A&B"}]}, "Platform": None}}
        p = r.page(cy, st)
        self.assertNotIn("<script>", p)
        self.assertIn("&lt;b&gt;x", p)
        self.assertIn("A&amp;B, 2", p)
        self.assertIn("was lost", p)


class Board:
    """One room as the site keeps it: a person (the user) has written too."""
    def __init__(self):
        self.entries = [{"id": "a", "by": "game", "column": "start", "text": "Test first every time"}, {"id": "b", "by": "art", "column": "keep", "text": "The picture sheets"},
                        {"id": "u", "by": "user", "column": "stop", "text": "my private thing"}]
        self.loves, self.actions, self.ended, self.phase, self.runner, self.signed = {}, [], None, "write", None, True

    def call(self, lane, path, body=None, cookie=""):
        if path.endswith("/view"):
            es = [{**e, "mine": cookie == e["by"], "under": None, "loved": e["id"] in self.loves.get(cookie, []),
                   "hearts": sum(e["id"] in v for v in self.loves.values()) if self.phase == "talk" else None} for e in self.entries]
            people = [{"id": n, "name": n, "host": n == "ops", "runner": n == self.runner, "signed": n == "user" and self.signed} for n in ("ops", "GAME", "ART", "user")]
            return {"ended": self.ended, "people": people, "file": "all of it", "retro": {"entries": es, "left": 3 - len(self.loves.get(cookie, [])), "actions": self.actions}}, ""
        do = body["do"]
        if do == "phase":
            self.phase = body["to"]
        elif do == "love":
            self.loves.setdefault(cookie, []).append(body["id"])
        elif do == "action":
            self.actions.append({"from": body["id"]})
        elif do == "run":
            self.runner = body["id"]
        elif do == "end":
            self.ended = 1
        return {"ok": True}, ""


class Finish(unittest.TestCase):
    room = {"code": "ABCDEF", "cookie": "ops", "lanes": {"game": {"cookie": "game", "name": "GAME", "species": 1}, "art": {"cookie": "art", "name": "ART", "species": 2}}}

    def test_hearts_make_action_items_and_a_persons_words_stay_private(self):
        site, was = Board(), r.say
        r.say = lambda *a, **k: "1, 2, 99"
        try:
            b = r.finish_room(site, self.room, [])
        finally:
            r.say = was
        self.assertEqual(site.ended, 1)
        self.assertEqual({len(v) for v in site.loves.values()}, {2})
        self.assertEqual(b["todo"], ["Test first every time"])
        self.assertEqual([e["by"] for e in b["entries"]], ["GAME", "ART"])
        self.assertNotIn("private", str(b))
        self.assertEqual(b["people"], 1)

    def test_a_silent_hub_still_finishes(self):
        site, was = Board(), r.say
        r.say = lambda *a, **k: ""
        try:
            self.assertEqual(r.finish_room(site, self.room, [])["todo"], [])
        finally:
            r.say = was

    def test_the_first_person_signed_in_may_run_it(self):
        site = Board()
        r.welcome({"rooms": {"Worlds": self.room}}, site)
        self.assertEqual(site.runner, "user")

    def test_a_stranger_with_the_link_may_not(self):
        site = Board()
        site.signed = False
        r.welcome({"rooms": {"Worlds": self.room}}, site)
        self.assertIsNone(site.runner)


class Stop(unittest.TestCase):
    def test_stop_stops_every_post(self):
        for f in ("STOP", "STOP-ops"):
            at_ = r.KEPT.parent / f
            at_.touch()
            try:
                with self.assertRaises(r.Trouble):
                    r.Site().call("ops", "/api/play", {"kind": "levelup"})
                with self.assertRaises(r.Trouble):
                    r.tickets_py("ask", "T-1")
            finally:
                at_.unlink()
        r.go_on()


if __name__ == "__main__":
    unittest.main()
