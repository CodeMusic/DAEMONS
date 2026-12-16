#!/usr/bin/env python3
"""python3 tools/test_reposync.py -- reposync's decisions, on real git repositories in temporary folders only."""
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

os.environ["DAEMONS_HOME"] = tempfile.mkdtemp()
os.environ.update(GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null", GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t",
                  GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import reposync as r  # noqa: E402

LATER = time.time() + 3600


def g(d, *a):
    return subprocess.run(["git", "-C", str(d), *a], check=True, capture_output=True, text=True).stdout.strip()


class Sync(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.t = Path(t.name)
        g(self.t, "init", "-q", "--bare", "-b", "main", "hub.git")
        g(self.t, "clone", "-q", "hub.git", "a")
        self.a, self.b = self.t / "a", self.t / "b"
        g(self.a, "checkout", "-q", "-B", "main")
        self.commit(self.a, "one", "1\n")
        (self.a / ".gitignore").write_text("*.ign\n")
        self.commit(self.a, "two", "2\n")
        g(self.a, "push", "-q", "-u", "origin", "main")
        g(self.t, "clone", "-q", "hub.git", "b")

    def commit(self, d, name, text):
        (d / name).write_text(text)
        g(d, "add", "-A", "-f")
        g(d, "commit", "-q", "-m", name)

    def theirs(self, name="theirs", text="x\n"):
        self.commit(self.b, name, text)
        g(self.b, "push", "-q", "origin", "main")

    def sync(self, act=True, ours=True, secrets=True, now=LATER, **k):
        return r.sync(self.a, ours, act, secrets=lambda: secrets, now=now, **k)

    def state(self):
        files = {str(p.relative_to(self.a)): p.read_text() for p in self.a.rglob("*") if p.is_file() and ".git" not in p.parts}
        return g(self.a, "rev-parse", "HEAD"), g(self.a, "status", "--porcelain"), files, g(self.t / "hub.git", "rev-parse", "main")

    def needs(self, text, **k):
        before = self.state()
        with self.assertRaisesRegex(r.Person, text):
            self.sync(**k)
        self.assertEqual(self.state(), before)
        self.assertEqual(len(g(self.a, "worktree", "list").splitlines()), 1)

    def hub(self):
        return g(self.t / "hub.git", "rev-parse", "main")

    def test_in_step(self):
        self.assertEqual(self.sync(), "in step")

    def test_behind_is_fast_forwarded_round_other_work(self):
        self.theirs()
        (self.a / "one").write_text("mine\n")
        self.assertEqual(self.sync(), "fast-forwarded 1")
        self.assertEqual((self.a / "one").read_text(), "mine\n")
        self.assertTrue((self.a / "theirs").exists())

    def test_behind_never_overwrites(self):
        self.theirs("one", "theirs\n")
        (self.a / "one").write_text("mine\n")
        self.needs("in the way: one")

    def test_behind_never_overwrites_untracked(self):
        self.theirs("new", "theirs\n")
        (self.a / "new").write_text("mine\n")
        self.needs("in the way")

    def test_behind_never_overwrites_ignored(self):
        self.theirs("k.ign", "theirs\n")
        (self.a / "k.ign").write_text("mine\n")
        self.needs("in the way")

    def test_ahead_is_pushed_once_quiet(self):
        self.commit(self.a, "mine", "m\n")
        before = self.state()
        self.assertIn("waiting", self.sync(now=time.time()))
        self.assertEqual(self.sync(act=False), "push 1")
        self.assertEqual(self.state(), before)
        self.assertEqual(self.sync(), "pushed 1")
        self.assertEqual(self.hub(), g(self.a, "rev-parse", "HEAD"))

    def test_ahead_is_held(self):
        self.commit(self.a, "mine", "m\n")
        self.needs("check_secrets", secrets=False)
        self.needs("only pulls", may_push=False)

    def test_both_is_rebased_and_pushed(self):
        self.commit(self.a, "mine", "m\n")
        self.theirs()
        (self.a / "loose").write_text("untracked\n")
        old = g(self.a, "rev-parse", "HEAD")
        self.assertEqual(self.sync(), "rebased 1 onto 1 new, and pushed")
        self.assertEqual(self.hub(), g(self.a, "rev-parse", "HEAD"))
        self.assertEqual(g(self.a, "branch", "--show-current"), "main")
        self.assertEqual((self.a / "loose").read_text(), "untracked\n")
        self.assertTrue((self.a / "mine").exists() and (self.a / "theirs").exists())
        self.assertIn(old, g(self.a, "for-each-ref", "refs/reposync"))
        self.assertEqual(self.sync(), "in step")

    def test_both_conflicting(self):
        self.commit(self.a, "one", "mine\n")
        self.theirs("one", "theirs\n")
        self.needs("conflict with GitHub's in one")

    def test_both_with_uncommitted_work(self):
        self.commit(self.a, "mine", "m\n")
        self.theirs()
        (self.a / "one").write_text("editing\n")
        self.needs("uncommitted work")

    def test_both_with_an_ignored_file_in_the_way(self):
        self.commit(self.a, "mine", "m\n")
        self.theirs("k.ign", "theirs\n")
        (self.a / "k.ign").write_text("mine\n")
        self.needs("untracked files are in the way: k.ign")

    def test_both_with_a_branch_built_on_it(self):
        self.commit(self.a, "mine", "m\n")
        g(self.a, "branch", "lane")
        self.theirs()
        self.needs("lane is built on")

    def test_both_already_on_another_branch(self):
        self.commit(self.a, "mine", "m\n")
        g(self.a, "push", "-q", "origin", "HEAD:lane")
        self.theirs()
        self.needs("another GitHub branch")

    def test_both_with_a_merge(self):
        g(self.a, "checkout", "-q", "-b", "side")
        self.commit(self.a, "s", "s\n")
        g(self.a, "checkout", "-q", "main")
        g(self.a, "merge", "-q", "--no-ff", "-m", "m", "side")
        g(self.a, "branch", "-D", "side")
        self.theirs()
        self.needs("include a merge")

    def test_push_refused(self):
        self.commit(self.a, "mine", "m\n")
        hook = self.t / "hub.git/hooks/pre-receive"
        hook.write_text("#!/bin/sh\nexit 1\n")
        hook.chmod(0o755)
        self.needs("refused")

    def test_nothing_checked_out(self):
        g(self.t, "init", "-q", "-b", "main", "c")
        g(self.t / "c", "remote", "add", "origin", str(self.t / "hub.git"))
        with self.assertRaisesRegex(r.Person, "nothing is checked out"):
            r.sync(self.t / "c", True, True)

    def test_a_problem_is_told_once(self):
        with mock.patch.object(r, "repos", return_value=[(self.a, True)]), mock.patch.object(r, "building", return_value=""), \
                mock.patch.object(sys, "argv", ["reposync.py", "--act"]), mock.patch.object(r.caretaker, "warn") as warn, \
                mock.patch("builtins.print"), mock.patch.object(r, "sync") as sync:
            for said, times in (("3 to push, and x", 1), ("4 to push, and x", 1), ("fatal: unable to access y", 1),
                                ("4 to push, and x", 1), ("z", 2)):
                sync.side_effect = r.Person(said)
                r.main()
                self.assertEqual(warn.call_count, times, said)

    def test_left_alone(self):
        self.theirs()
        before = self.state()
        (self.a / ".git/MERGE_HEAD").write_text("")
        self.assertIn("middle of", self.sync())
        (self.a / ".git/MERGE_HEAD").unlink()
        self.assertIn("only reported", self.sync(ours=False))
        self.assertEqual(self.state(), before)
        g(self.a, "checkout", "-q", "-b", "lane")
        self.assertIn("on lane", self.sync())

    def test_which_repositories(self):
        p = self.t / "P"
        for name, url in (("DAEMONS", "CodeMusic/DAEMONS.git"), ("dc-1", "CodeMusic/daemons-companion"),
                          ("Musai", "CodeMusic/Musai.git"), ("work", "someone/work.git"), ("daemons-kit", "CodeMusic/daemons-kit")):
            g(self.t, "init", "-q", str(p / name))
            g(p / name, "remote", "add", "origin", "https://github.com/" + url)
        with mock.patch.object(r, "PROJECTS", p):
            self.assertEqual([(d.name, o) for d, o in r.repos({})], [("DAEMONS", True), ("Musai", False), ("daemons-kit", True)])
            self.assertEqual([(d.name, o) for d, o in r.repos({"also": ["Musai"], "skip": ["DAEMONS"]})],
                             [("Musai", True), ("daemons-kit", True)])


if __name__ == "__main__":
    unittest.main()
