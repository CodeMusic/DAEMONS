#!/usr/bin/env python3
"""python3 tools/test_caretaker.py -- the caretaker's decisions, in temporary folders only."""
import os
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import caretaker as c  # noqa: E402
import testhome  # noqa: E402


def setUpModule():
    testhome.isolate()   # a home of its own, only while this file's tests run (T-910)


LATER = time.time() + 40 * c.DAY      # new files can't be given an old birth time, so the clock moves instead


class Caretaker(unittest.TestCase):
    def setUp(self):
        c.ACT = True
        self.t = Path(tempfile.mkdtemp())
        self.down, self.drive = self.t / "Downloads", self.t / "drive"
        self.down.mkdir(), self.drive.mkdir()
        self.conf = {"volume": str(self.drive), "archive": str(self.drive / "Downloads")}
        mock.patch.object(c, "say").start()
        mock.patch.object(c.os.path, "ismount", return_value=True).start()
        self.addCleanup(mock.patch.stopall)

    def file(self, now=LATER):
        if c.drive(self.conf):
            c.downloads(self.conf, self.down, now)

    def filed(self):
        return sorted(str(p.relative_to(self.drive / "Downloads")).split("/", 1)[1]
                      for p in self.drive.rglob("*") if p.is_file())

    def test_old_downloads_move(self):
        (self.down / "a.txt").write_text("a")
        (self.down / "d").mkdir()
        (self.down / "d" / "b.txt").write_text("b")
        self.file()
        self.assertEqual(self.filed(), ["a.txt", "d/b.txt"])
        self.assertEqual(list(self.down.iterdir()), [])

    def test_new_ones_stay(self):
        (self.down / "a.txt").write_text("a")
        self.file(time.time())
        self.assertTrue((self.down / "a.txt").exists())

    def test_private_linked_and_unfinished_stay(self):
        for n in ("Backup-codes-x.txt", "key.pem", "x.crdownload", ".hidden"):
            (self.down / n).write_text("x")
        for n in ("repo/.git", "linked", "secret"):
            (self.down / n).mkdir(parents=True)
        (self.down / "linked" / "l").symlink_to("/etc/hosts")
        (self.down / "secret" / "my.p12").write_text("x")
        before = sorted(self.down.iterdir())
        self.file()
        self.assertEqual(sorted(self.down.iterdir()), before)

    def test_a_bad_copy_keeps_the_original(self):
        (self.down / "a.txt").write_text("good")
        with mock.patch.object(c.shutil, "copy2", lambda s, d: Path(d).write_text("bad!")):
            self.file()
        self.assertEqual((self.down / "a.txt").read_text(), "good")

    def test_a_drive_that_refuses_keeps_the_original(self):
        (self.down / "a.txt").write_text("a")
        with mock.patch.object(c.os, "makedirs", side_effect=PermissionError(1, "Operation not permitted")):
            self.file()
        self.assertTrue((self.down / "a.txt").exists())

    def test_the_same_name_twice_keeps_both(self):
        for text in "12":
            (self.down / "a.txt").write_text(text)
            self.file()
        self.assertEqual(self.filed(), ["a (2).txt", "a.txt"])

    def test_no_drive_moves_nothing(self):
        (self.down / "a.txt").write_text("a")
        c.os.path.ismount.return_value = False
        self.file()
        self.assertTrue((self.down / "a.txt").exists())

    def test_a_share_is_mounted_first(self):
        c.os.path.ismount.side_effect = [False, True]
        with mock.patch.object(c, "run") as run:
            self.assertTrue(c.drive({**self.conf, "share": "smb://u@h/X"}))
        self.assertEqual(run.call_args[0][-1], "smb://u@h/X")

    def test_a_share_that_hangs_waits(self):
        c.os.path.ismount.return_value = False
        with mock.patch.object(c, "run", side_effect=c.subprocess.TimeoutExpired("osascript", 60)):
            self.assertFalse(c.drive({**self.conf, "share": "smb://u@h/X"}))

    def test_old_xcode_archives_move_with_their_profile(self):
        app = self.t / "Archives" / "2026-12-01" / "A-1.xcarchive"
        app.mkdir(parents=True)
        (app / "embedded.mobileprovision").write_text("p")
        c.xcode_archives(self.conf, self.t / "Archives", time.time())
        self.assertTrue(app.exists())
        c.xcode_archives(self.conf, self.t / "Archives", LATER)
        self.assertFalse(app.exists())
        self.assertTrue((self.drive / "XCODE ARCHIVES/2026-12-01/A-1.xcarchive/embedded.mobileprovision").exists())

    def worktrees(self, *names):
        """A repository with these worktrees, all finished; and git, to change one."""
        def git(*a, at):
            c.subprocess.run(("git", "-C", str(at), "-c", "user.name=t", "-c", "user.email=t@t", *a), check=True, capture_output=True)
        root = self.t / "repo"
        root.mkdir()
        git("init", "-q", "-b", "main", at=root)
        git("commit", "-q", "--allow-empty", "-m", "x", at=root)
        git("update-ref", "refs/remotes/origin/main", "HEAD", at=root)
        trees = root / ".claude" / "worktrees"
        for n in names:
            git("worktree", "add", "-q", "-b", n, str(trees / n), at=root)
        mock.patch.object(c, "ROOT", root).start()
        return trees, git

    def left(self, trees, hours, opened=()):
        with mock.patch.object(c.time, "time", return_value=time.time() + hours * 3600):
            c.clear_trees(opened)
        return sorted(p.name for p in trees.iterdir())

    def test_finished_worktrees(self):
        trees, git = self.worktrees("lane-a", "story-b", "open-c", "dirty-d", "ahead-e")
        (trees / "dirty-d" / "new.txt").write_text("x")
        git("commit", "-q", "--allow-empty", "-m", "y", at=trees / "ahead-e")
        opened = {os.path.realpath(trees / "open-c")}
        self.assertEqual(self.left(trees, 4 * 24, opened), ["ahead-e", "dirty-d", "open-c", "story-b"])
        self.assertEqual(self.left(trees, 8 * 24, opened), ["ahead-e", "dirty-d", "open-c"])

    def test_a_lanes_finished_worktree_goes_after_a_day(self):
        own = ["goal-loop-4f400e", "hub-notes", "my-hub-T-4"]
        lanes = ["docs-T-2-review", "hub-T-1", "lane-game-C-3"]
        trees, _ = self.worktrees(*own, *lanes)
        self.assertEqual(self.left(trees, 23), sorted(own + lanes))
        self.assertEqual(self.left(trees, 25), own)

    def test_a_lanes_unfinished_worktree_stays(self):
        trees, git = self.worktrees("art-T-1", "hub-T-2", "ops-T-3")
        (trees / "art-T-1" / "new.txt").write_text("x")
        git("commit", "-q", "--allow-empty", "-m", "y", at=trees / "hub-T-2")
        opened = {os.path.realpath(trees / "ops-T-3")}
        self.assertEqual(self.left(trees, 30 * 24, opened), ["art-T-1", "hub-T-2", "ops-T-3"])

    def test_the_lanes_are_the_metronomes(self):
        import metronome
        self.assertEqual(sorted(c.LANES), sorted(metronome.DESK))

    def test_scratch(self):
        for n in ("111", "222", "notes"):
            (self.t / "s" / n).mkdir(parents=True)
        c.clear_scratch({"/x"}, self.t / "s", time.time())
        self.assertEqual(len(list((self.t / "s").iterdir())), 3)
        c.clear_scratch({os.path.realpath(self.t / "s" / "222") + "/open"}, self.t / "s", LATER)
        self.assertEqual(sorted(p.name for p in (self.t / "s").iterdir()), ["222", "notes"])

    def test_song_maker(self):
        on, off, idle = {"models_initialized": True}, {}, {"total": 1, "running": 0, "queued": 0}
        s = {}
        self.assertFalse(c.song_idle(s, on, idle, 1000))
        self.assertFalse(c.song_idle(s, on, idle, 1000 + 60))
        self.assertTrue(c.song_idle(s, on, idle, 1000 + c.SONG_IDLE))
        self.assertFalse(c.song_idle(s, on, {**idle, "running": 1}, 9000))
        self.assertFalse(c.song_idle(s, on, idle, 9060))
        self.assertFalse(c.song_idle(s, on, {**idle, "total": 2}, 90000))
        self.assertFalse(c.song_idle(s, off, idle, 990000))
        self.assertFalse(c.song_idle(s, on, {**idle, "total": 2}, 999999))

    def test_low_space(self):
        flag, s = c.HOME / "LOW-SPACE", {}
        with mock.patch.object(c, "warn") as warn:
            c.low_space({}, s, 10, 1e9)
            c.low_space({}, s, 10, 1e9 + 1800)
            self.assertEqual(warn.call_count, 1)
            self.assertTrue(flag.exists())
            c.low_space({}, s, 22, 1e9 + 3600)
            self.assertTrue(flag.exists())
            c.low_space({}, s, 30, 1e9 + 5400)
            self.assertFalse(flag.exists())


if __name__ == "__main__":
    unittest.main()
