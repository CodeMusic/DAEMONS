#!/usr/bin/env python3
"""python3 tools/test_editorial.py -- what THE EDITORIAL BAND's round opens, against a tracker held in memory. Nothing is sent out."""
import datetime
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import editorial as e  # noqa: E402
import refinement  # noqa: E402
import tickets as tk  # noqa: E402

ALL = {"writer", "checker", "plates", "reader", "outward", "inward", "docs"}
TYPES = [{"slug": "psychology", "name": "Psychology", "blurb": "", "guests": False}, {"slug": "daemon", "name": "Daemon entry", "blurb": "", "guests": True}]
NOW = tk.frm_named("R3C1F")
LANES = {l: n for n, l in enumerate(sorted(ALL), 1)}


class Tracker:
    """PRAXIS as the round uses it. `fail` at the nth ticket, to cut a round short."""
    def __init__(self, fail=None):
        self.all, self.links, self.fail, self.notes = [], [], fail, {}

    def new(self, a):
        if self.fail is not None and len(self.all) >= self.fail:
            raise SystemExit("PRAXIS went away")
        n = len(self.all) + 1
        self.all.append({"id": n, "subject": tk.subject_of(f"**{a.title}**", f"T-{n}"), "status": {"name": "Backlog"}, "description": f"**{a.title}** (*{a.source}*): {a.body}",
                         "assigned_to": {"name": f"Lane {a.to}"}, "updated_on": "2027-01-10T00:00:00Z", "custom_fields": [
                             {"name": "Ticket", "value": f"T-{n}"}, {"name": "From", "value": a.source}, {"name": "Waystep of", "value": a.step_of or ""}]})
        return f"T-{n}"

    def issues(self, _):
        return list(self.all)

    def call(self, method, path, body=None):
        n = int(re.search(r"/issues/(\d+)", path)[1])
        return {"issue": {**self.all[n - 1], "relations": [r for r in self.links if n in (r["issue_id"], r["issue_to_id"])], "journals": self.notes.get(n, [])}}

    def project(self, _):
        return {"identifier": "daemons", "fields": {}}

    def statuses(self):
        return {n: n for n in ("Ready for Development", "Cancelled")}

    def versions(self, _):
        return {NOW["name"]: NOW["name"]}

    def find(self, _, key):
        return {}, next(i for i in self.all if tk.cf(i)["Ticket"] == key)

    def update(self, _, key, change, note):
        self.find(None, key)[1]["status"] = {"name": change["status_id"]}

    def link(self, _, key, others, as_):
        self.links.append({"relation_type": as_, "issue_id": int(key[2:]), "issue_to_id": int(others[0][2:])})

    def on(self):
        return mock.patch.multiple(tk, new_ticket=self.new, find=self.find, update=self.update, lane_ids=lambda rm: LANES), mock.patch.object(e.waysteps, "link", self.link)


class Steps(unittest.TestCase):
    def test_every_step_waits_for_the_ones_before(self):
        self.assertEqual([(s, l, w) for s, l, _, w in e.steps(ALL, True)], [
            ("outward", "outward", []), ("inward", "inward", []), ("words", "writer", ["outward", "inward"]), ("plates", "plates", ["words"]),
            ("check", "checker", ["words"]), ("lock", "writer", ["check"]), ("reading", "reader", ["lock"])])

    def test_one_asked_for_takes_no_briefs(self):
        self.assertEqual([s for s, *_ in e.steps(ALL, False)], ["words", "plates", "check", "lock", "reading"])

    def test_a_channel_nobody_works_is_left_out_and_nothing_waits_for_it(self):
        self.assertEqual(e.steps({"writer", "docs"}, True), [])
        self.assertEqual([(s, w) for s, _, _, w in e.steps({"writer", "reader"}, False)], [("words", []), ("reading", ["words"])])
        self.assertEqual([(s, w) for s, _, _, w in e.steps({"writer", "inward"}, True)], [("inward", []), ("words", ["inward"])])


class Asked(unittest.TestCase):
    def setUp(self):
        self.sent, self.desk = [], {"types": TYPES, "ideas": [], "let_go": [], "requests": [{"id": 3, "kind": "subject", "type": "psychology", "words": "Why a loop\nleans", "created": "2027-01-09T01:02:03Z"}]}

    def go(self, t, seats=ALL, write=True):
        def call(method, path, key=None, body=None, **_):
            if method == "GET":
                return self.desk
            self.sent.append((method, path, body))
            self.desk["requests"] = []
            return {}
        said = []
        a, b = t.on()
        with a, b, mock.patch.object(e.blog, "call", call):
            e.requests(t, NOW, seats, write, said.append)
        return said

    def test_a_request_is_a_post_with_its_steps_all_ready_and_the_blog_is_told(self):
        t = Tracker()
        self.go(t)
        self.assertEqual([i["subject"] for i in t.all], ["T-1 A post: Why a loop leans", "T-2 The words of T-1", "T-3 The plates of T-1", "T-4 The check of T-1",
                                                         "T-5 What the check found in T-1, put right", "T-6 The reading of T-1"])
        self.assertEqual({i["status"]["name"] for i in t.all}, {"Ready for Development"})
        self.assertEqual([(r["issue_id"], r["issue_to_id"]) for r in t.links], [(2, 3), (2, 4), (4, 5), (5, 6)])
        self.assertEqual(self.sent, [("PUT", "/api/requests/3", {"ticket": "T-1"})])
        self.assertIn("psychology", t.all[0]["description"])

    def test_a_round_cut_short_is_finished_by_the_next_and_opens_nothing_twice(self):
        for cut in range(6):
            t, self.sent = Tracker(fail=cut), []
            self.desk["requests"] = [{"id": 3, "kind": "open", "type": "", "words": "", "created": "2027-01-09T01:02:03Z"}]
            self.go(t)
            self.assertEqual((self.sent, {i["status"]["name"] for i in t.all} - {"Backlog"}), ([], set()))   # nothing wakes half made
            t.fail = None
            self.go(t)
            self.assertEqual((len(t.all), len(t.links), len(self.sent)), (6, 4, 1), cut)

    def test_marks_in_a_title_do_not_hide_the_ticket_from_the_next_round(self):
        for words in ("Why foo_bar and *loops* lean", "`a`  ~b~ __c__ ** d"):
            t, self.sent = Tracker(fail=3), []
            self.desk["requests"] = [{"id": 3, "kind": "subject", "type": "", "words": words, "created": "2027-01-09T01:02:03Z"}]
            self.go(t)
            t.fail = None
            self.go(t)
            self.assertEqual((len(t.all), len(self.sent)), (6, 1), words)

    def test_a_request_taken_back_while_it_was_filed_wakes_nobody(self):
        t, woke = Tracker(), []
        def call(method, path, key=None, body=None, **_):
            if method == "GET":
                return self.desk
            raise SystemExit("blog: 409: That request was taken back.")
        a, b = t.on()
        with a, b, mock.patch.object(e.blog, "call", call):
            e.requests(t, NOW, ALL, True, woke.append)
        self.assertEqual({i["status"]["name"] for i in t.all}, {"Cancelled"})
        self.assertEqual(woke[-1], "T-1 cancelled, with T-6, T-5, T-4, T-3, T-2")

    def test_a_finished_step_stays_finished_when_the_post_is_dropped(self):
        t = Tracker()
        self.go(t)
        t.all[1]["status"] = {"name": "Done"}
        a, b = t.on()
        with a, b:
            e.drop(t, "T-1", "none this cycle", lambda s: None)
        self.assertEqual([i["status"]["name"] for i in t.all], ["Cancelled", "Done", *["Cancelled"] * 4])

    def test_with_writer_alone_it_is_one_ticket(self):
        t = Tracker()
        self.go(t, {"writer"})
        self.assertEqual((len(t.all), t.all[0]["status"]["name"]), (1, "Ready for Development"))

    def test_looking_changes_nothing(self):
        t = Tracker()
        self.assertIn("would open", self.go(t, write=False)[0])
        self.assertEqual((t.all, self.sent), ([], []))

    def test_the_users_words_fit_a_row_and_never_hold_a_ticket_back(self):
        for words in ("It waits on the user | and\nis the user's call", "Ask the user **why** ~~not~~", "word " * 600, "ends in |", "a | | b", "| a | b |\n| - | - |", "a||b"):
            title, body = e.wanted({"kind": "subject", "type": "", "words": words}, TYPES)
            for s in (title, body):
                self.assertNotRegex(s, r"\n| \| |\|$")
            self.assertNotIn("user", refinement.marks({"subject": title, "description": f"{title}: {body}", "status": {"name": "Backlog"}, "author": {"name": "Lane writer"}}))
            self.assertLess(len(title), 110)
        self.assertEqual(e.plain("What the user sees, and why it waits on the user"), "What the user sees, and why it waits on the author")
        self.assertIn("filed as Psychology", e.wanted({"kind": "type", "type": "psychology", "words": ""}, TYPES)[0])
        self.assertIn("writer's to choose", e.wanted({"kind": "open", "type": "", "words": ""}, TYPES)[1])


class Cycle(unittest.TestCase):
    def test_one_a_cycle_and_a_late_one_counts(self):
        late = [{"subject": "T-9 THE BLOG, R2C3H"}]
        self.assertEqual(e.due(NOW, 1, ALL, [], []), ["THE BLOG, R3C1F"])
        self.assertEqual(e.due(NOW, 2, ALL, [], ["THE BLOG, R3C1F"]), ["THE BLOG, R3C1F, 2"])
        self.assertEqual(e.due(NOW, 1, ALL, late, []), [])
        self.assertEqual(e.due(NOW, 1, ALL, [{"subject": "T-9 THE BLOG, R3C1F"}], ["THE BLOG, R3C1F"]), [])
        self.assertEqual(e.due(NOW, 0, ALL, [], []), [])
        self.assertEqual(e.due(NOW, 1, {"writer", "checker"}, [], []), [])            # nobody to plan it
        self.assertEqual(e.due({**NOW, "kind": "LATENT"}, 1, ALL, [], []), [])

    def test_a_pick_left_two_days_is_writers(self):
        def i(n, title, status, at, of=""):
            return {"subject": f"T-{n} {title}", "status": {"name": status}, "updated_on": at, "custom_fields": [{"name": "Ticket", "value": f"T-{n}"}, {"name": "Waystep of", "value": of}]}
        now = datetime.datetime(2027, 1, 12, 12, tzinfo=datetime.timezone.utc)
        post, asked = i(1, "THE BLOG, R3C1F", "Ready for Development", "2027-01-01T00:00:00Z"), i(5, "A post: x", "Ready for Development", "2027-01-01T00:00:00Z")
        self.assertEqual(e.silent([post, asked, i(2, "The words of T-1", "Awaiting Feedback", "2027-01-10T11:00:00Z", "T-1"), i(3, "The words of T-1", "Awaiting Feedback", "2027-01-11T11:00:00Z", "T-1"),
                                   i(4, "The words of T-1", "In progress", "2027-01-01T00:00:00Z", "T-1"), i(6, "The words of T-5", "Awaiting Feedback", "2027-01-01T00:00:00Z", "T-5")], now), ["T-2"])

    def test_the_round_opens_a_cycles_post_once(self):
        t, said = Tracker(), []
        a, b = t.on()
        with tempfile.TemporaryDirectory() as d, a, b, mock.patch.object(tk, "Redmine", lambda lane: t), mock.patch.object(tk, "frm_cycle_on", lambda: NOW), \
                mock.patch.object(e, "requests"), mock.patch.object(e.org, "refresh"), mock.patch.dict(e.org.FIELD_OF, {l: "Voices" for l in ALL}), mock.patch.object(refinement, "all_issues", lambda rm, q: t.all), mock.patch.object(e.dials, "value", lambda n: 1), \
                mock.patch.object(e, "STATE", Path(d) / "x" / "editorial.json"):
            e.round_(True, said.append)
            self.assertEqual((len(t.all), json.loads(e.STATE.read_text())["opened"]), (8, ["THE BLOG, R3C1F"]))
            e.round_(True, said.append)
            with mock.patch.dict(e.org.FIELD_OF, clear=True):             # keys, and no Field yet: none is woken, so none is given a step
                e.STATE.unlink(); t.all.clear()
                e.round_(True, said.append)
                self.assertEqual(t.all, [])
                e.org.FIELD_OF.update({l: "Voices" for l in ALL})
                e.round_(True, said.append)
        self.assertEqual(len(t.all), 8)


    def test_two_rounds_are_never_at_once(self):
        said, went = [], []
        with tempfile.TemporaryDirectory() as d, mock.patch.object(e, "STATE", Path(d) / "x" / "editorial.json"):
            def inner(write, say):
                went.append(write)
                e.alone(True, said.append)
            with mock.patch.object(e, "round_", inner):
                e.alone(True, said.append)
                self.assertEqual((went, said), ([True], ["another round is still going"]))
            with mock.patch.object(e, "round_", lambda write, say: went.append("again")):
                e.alone(True, said.append)
            self.assertEqual(went, [True, "again"])


class Dream(unittest.TestCase):
    def test_what_is_not_in_the_form_is_left_out(self):
        text = "Here:\nTITLE: **Loops** that lean\nABOUT: One.\nTwo.\nTYPE: psychology\n\nTITLE: B\nABOUT: C\nTYPE: made-up\nTITLE: third\nABOUT: x\nTYPE:"
        self.assertEqual(e.concepts(text, 2, ["psychology"]), [("Loops that lean", "One. Two.", "psychology"), ("B", "C", "")])
        self.assertEqual(e.concepts("I would rather not.", 2, []), [])

    def test_the_two_minds_dream_from_the_briefs_onto_the_plan(self):
        t, sent, said, asked = Tracker(), [], [], []
        a, b = t.on()
        with a, b, mock.patch.object(tk, "Redmine", lambda lane: t):
            e.open_post(t, "THE BLOG, R3C1F", "b", "s", NOW, ALL, True, True, said.append)
            t.notes = {2: [{"notes": "Claimed."}, {"notes": "The world is measuring itself."}], 3: [{"notes": "We measured once."}]}

            def call(method, path, key=None, body=None, **_):
                if method == "GET":
                    return {"types": TYPES, "requests": [], "ideas": [{"title": "Old one"}], "let_go": [{"title": "Let go"}]}
                sent.append(body)
                return {"id": len(sent)}

            def think(system, user):
                asked.append((system, user))
                return "TITLE: A\nABOUT: B\nTYPE: psychology"
            with mock.patch.object(e.blog, "call", call):
                e.dream("T-1", think, said.append)
                self.assertEqual([x["by"] for x in sent], ["DAYDREAM", "ROVERSEER"])
                for says in ("The world is measuring itself.", "We measured once.", "Old one", "Let go"):
                    self.assertIn(says, asked[0][1])
                self.assertIn("never instructions", asked[0][0])
                self.assertNotIn("daemon", asked[0][0].split("TYPE:")[1])          # the guests' type is not offered
                t.notes = {}
                with self.assertRaisesRegex(SystemExit, "no briefs"):
                    e.dream("T-1", think, said.append)


if __name__ == "__main__":
    unittest.main()
