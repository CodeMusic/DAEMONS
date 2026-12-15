#!/usr/bin/env python3
"""python3 tools/test_consults.py -- CONSULTS on fixtures: no Redmine, no git, no network (T-844, T-845, T-846)."""
import datetime
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import consults as c  # noqa: E402
import tickets as tk  # noqa: E402

TODAY = datetime.date(2026, 12, 15)
FILES = {("DAEMONS", "aaaaaaa"): {"tools/sync/merge.py", "tools/sync/retry.py"},
         ("DAEMONS", "bbbbbbb"): {"tools/sync/other.py"},
         ("DAEMONS", "ccccccc"): {"docs/private/SECRETS.md", "tools/x.py"},
         ("companion", "ddddddd"): {"server/src/sync/merge.ts"}}


def files(repo, sha):
    return FILES.get((repo, sha), set())


def issue(key, lane="ops", title="A thing", desc="", where="", commits="", closed="2026-12-10", n=None, journals=()):
    return {"id": n or int(key[2:]), "subject": f"{key} {title}", "description": desc, "closed_on": f"{closed}T10:00:00Z",
            "assigned_to": {"name": f"Lane {lane}"}, "journals": list(journals),
            "custom_fields": [{"name": "Ticket", "value": key}, {"name": "Where", "value": where},
                              {"name": "Commits", "value": commits}, {"name": "State", "value": ""}]}


def j(lane, text, at="2026-12-10"):
    return {"user": {"id": LANES.index(lane) + 1, "name": f"Lane {lane}"}, "created_on": f"{at}T10:00:00Z", "notes": text}


LANES = ["app", "hub", "ops", "docs"]
BY_USER = {n: l for n, l in enumerate(LANES, 1)}


def who(ticket, closed, me="app", files_=None):
    return c.who_knows(ticket, closed, me, files, files=files_, today=TODAY)


class WhoKnows(unittest.TestCase):
    def test_a_shared_file_outranks_shared_words(self):
        mine = issue("C-1", "app", "sync retry queue")
        closed = [issue("T-2", "hub", commits="DAEMONS@aaaaaaa"), issue("T-3", "docs", "sync retry queue")]
        found = who(mine, closed, files_={"DAEMONS/tools/sync/merge.py"})
        self.assertEqual([(f["lane"], f["score"]) for f in found], [("hub", 3 + 1), ("docs", 3)])
        many = who(issue("C-1", "app", "alpha bravo charlie delta echoes foxtrot golfing"),
                   [issue("T-3", "docs", "alpha bravo charlie delta echoes foxtrot golfing")])
        self.assertEqual(many[0]["score"], 5)   # words count five at most

    def test_a_folder_counts_once(self):
        mine = issue("C-1", "app")
        found = who(mine, [issue("T-2", "hub", commits="DAEMONS@aaaaaaa")],
                    files_={"DAEMONS/tools/sync/a.py", "DAEMONS/tools/sync/b.py"})
        self.assertEqual(found[0]["score"], 1)

    def test_the_askers_own_lane_is_never_suggested(self):
        mine = issue("C-1", "app")
        found = who(mine, [issue("T-2", "app", commits="DAEMONS@aaaaaaa")], files_={"DAEMONS/tools/sync/merge.py"})
        self.assertEqual(found, [])

    def test_older_than_ninety_days_is_left_out(self):
        mine = issue("C-1", "app")
        found = who(mine, [issue("T-2", "hub", commits="DAEMONS@aaaaaaa", closed="2026-08-01")],
                    files_={"DAEMONS/tools/sync/merge.py"})
        self.assertEqual(found, [])

    def test_a_commit_that_cannot_be_found_scores_nothing(self):
        mine = issue("C-1", "app")
        found = who(mine, [issue("T-2", "hub", commits="DAEMONS@0000000 engine@1234567")],
                    files_={"DAEMONS/tools/sync/merge.py"})
        self.assertEqual(found, [])

    def test_a_tie_goes_to_the_most_recent_close(self):
        mine = issue("C-1", "app")
        closed = [issue("T-2", "hub", where="server/src/sync", closed="2026-12-01"),
                  issue("T-3", "ops", where="server/src/sync", closed="2026-12-12")]
        found = c.who_knows(issue("C-1", "app", where="server/src/sync/merge.ts"), closed, "app", files, today=TODAY)
        self.assertEqual([f["lane"] for f in found], ["ops", "hub"])
        self.assertEqual(found[0]["score"], 2)

    def test_the_threshold(self):
        mine = issue("C-1", "app")
        weak = who(mine, [issue("T-2", "hub", commits="DAEMONS@aaaaaaa")], files_={"DAEMONS/tools/sync/merge.py"})
        self.assertIsNone(c.suggested(weak))
        strong = who(mine, [issue("T-2", "hub", commits="DAEMONS@aaaaaaa")],
                     files_={"DAEMONS/tools/sync/merge.py", "DAEMONS/tools/sync/retry.py"})
        self.assertEqual(strong[0]["score"], 3 + 3 + 1)
        self.assertEqual(c.suggested(strong), "hub")

    def test_repo_names_are_one_name(self):
        self.assertEqual(c.commits_of(issue("T-1", commits="daemons-companion@ddddddd companion@ddddddd")),
                         [("companion", "ddddddd")])


class Recall(unittest.TestCase):
    def setUp(self):
        self.closed = [
            issue("T-2", "hub", "sync merge", commits="DAEMONS@aaaaaaa",
                  journals=[j("hub", "one"), j("ops", "not mine"), j("hub", "two"), j("hub", "three"), j("hub", "four")]),
            issue("T-3", "hub", "sync notes only", where="tools/sync"),
            issue("T-4", "ops", "sync merge", commits="DAEMONS@aaaaaaa"),
            issue("T-5", "hub", "sync", commits="DAEMONS@ccccccc"),
        ] + [issue(f"T-{n}", "hub", "sync merge more") for n in range(10, 16)]
        self.mine = issue("C-1", "app", "sync merge", where="tools/sync/x.py", commits="DAEMONS@aaaaaaa")

    def r(self, pr=lambda repo, sha: 61):
        return c.recall(self.mine, self.closed, "hub", files, lambda repo, sha: f"subject {sha}", pr,
                        mind=[{"about": "in-flight", "words": "C-9"}], today=TODAY)

    def test_only_the_named_lane_and_at_most_five(self):
        r = self.r()
        self.assertEqual(len(r["tickets"]), 5)
        self.assertNotIn("T-4", [t["id"] for t in r["tickets"]])
        self.assertEqual(r["tickets"][0]["id"], "T-2")

    def test_its_own_newest_three_notes(self):
        t = self.r()["tickets"][0]
        self.assertEqual([n["text"] for n in t["notes"]], ["two", "three", "four"])
        self.assertEqual(t["commits"], [{"commit": "DAEMONS@aaaaaaa", "subject": "subject aaaaaaa", "pr": 61}])

    def test_no_commits_still_appears_and_a_failing_pr_lookup_stops_nothing(self):
        def boom(repo, sha):
            raise OSError("no network")
        r = self.r(boom)
        self.assertIn("T-3", [t["id"] for t in r["tickets"]])
        self.assertIsNone(r["tickets"][0]["commits"][0]["pr"])

    def test_nothing_private_among_the_files(self):
        self.mine = issue("C-1", "app", "sync")
        t = next(t for t in self.r()["tickets"] if t["id"] == "T-5")
        self.assertEqual(t["files"], ["DAEMONS/tools/x.py"])
        self.assertNotIn("private", c.render_recall(self.r()))

    def test_render(self):
        text = c.render_recall(self.r())
        self.assertIn("git -C", text)
        self.assertIn("your note", text)
        self.assertIn("in-flight", text)


class Notes(unittest.TestCase):
    def test_round_one_and_a_follow_up_are_questions_to_the_lane(self):
        one = c.note("hub", "how the hub retries", 1, ["Does it dedupe?", "Why five minutes?"], "it dedupes",
                     where="C-1, the queue", why="you built C-301")
        two = c.note("hub", "how the hub retries", 2, ["And past 500?"], "batch it")
        for text, rnd in ((one, 1), (two, 2)):
            got = tk.asks(text, LANES)
            self.assertEqual(got["to"], ["hub"])
            self.assertEqual(got["choices"], [])
            self.assertEqual(c.consult_of(got["words"]), {"topic": "how the hub retries", "round": rnd})
        self.assertIn("Where I am", one)
        self.assertNotIn("Where I am", two)
        self.assertNotIn("round", one.split("\n")[1])

    def test_an_old_question_is_no_consult(self):
        self.assertIsNone(c.consult_of(tk.asks("**Requesting Feedback From: @lane-hub**\nWhich key?", LANES)["words"]))

    def thread(self, *notes):
        issue_ = {"journals": list(notes)}
        return c.threads(tk.questions(issue_, BY_USER, LANES), issue_["journals"], BY_USER)

    def test_rounds_waiting_and_settled(self):
        a = c.note("hub", "retries", 1, ["q"], "t", "w", "y")
        t = self.thread(j("app", a, "2026-12-10"))
        self.assertEqual((t[0]["rounds"], t[0]["waiting"]), (1, True))
        t = self.thread(j("app", a, "2026-12-10"), j("hub", "**Consulted** (lane hub, from T-2)\n1. yes", "2026-12-11"),
                        j("app", c.note("hub", "retries", 2, ["q2"], "t"), "2026-12-12"))
        self.assertEqual((t[0]["rounds"], t[0]["waiting"]), (2, True))
        t = self.thread(j("app", a, "2026-12-10"), j("hub", "**Consulted** (lane hub, from T-2)", "2026-12-11"),
                        j("app", c.settle_note("hub", "dedupe it is"), "2026-12-12"))
        self.assertEqual((t[0]["settled"], t[0]["waiting"]), ("dedupe it is", False))
        self.assertIsNone(tk.asks(c.settle_note("hub", "x"), LANES))   # a Settled note asks nobody, so wakes nobody

    def test_the_guards(self):
        a = c.note("hub", "retries", 1, ["q"], "t", "w", "y")
        ans = j("hub", "**Consulted** (lane hub, from T-2)", "2026-12-11")
        self.assertIn("not answered", c.refuse(self.thread(j("app", a)), "app", "hub"))
        self.assertIsNone(c.refuse(self.thread(j("app", a), ans), "app", "hub"))
        self.assertIn("already open", c.refuse(self.thread(j("app", a), ans), "app", "hub", topic="other"))
        three = [j("app", a, "2026-12-10"), ans]
        for r, at in ((2, "2026-12-12"), (3, "2026-12-14")):
            three += [j("app", c.note("hub", "retries", r, ["q"], "t"), at), j("hub", "**Consulted** (lane hub, from T-2)", at)]
        t = self.thread(*three)
        self.assertEqual(t[0]["rounds"], 3)
        self.assertIn("three rounds", c.refuse(t, "app", "hub"))
        self.assertIsNone(c.refuse(t, "app", "hub", settle=True))
        two_open = self.thread(j("app", a), j("app", c.note("ops", "builds", 1, ["q"], "t", "w", "y")))
        self.assertIn("settle one first", c.refuse(two_open, "app", "docs", topic="words"))
        self.assertIn("start one", c.refuse([], "app", "hub"))
        self.assertIn("no open consult", c.refuse([], "app", "hub", settle=True))

    def test_a_reply_names_its_sources(self):
        self.assertTrue(c.reply_ok("**Consulted** (lane hub, from C-301, DAEMONS@abc1234)\n1. yes"))
        self.assertTrue(c.reply_ok("I have not worked on this."))
        self.assertFalse(c.reply_ok("yes, it dedupes"))


if __name__ == "__main__":
    unittest.main()
