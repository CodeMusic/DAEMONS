#!/usr/bin/env python3
"""python3 tools/test_archive_copies.py -- the second copy, between temporary folders only."""
import json
import os
import shutil
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import archive_copies as a  # noqa: E402


class Copies(unittest.TestCase):
    def setUp(self):
        self.t = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.t)
        self.src, self.dst = self.t / "one" / "ARCHIVES", self.t / "two" / "ARCHIVES"
        (self.src / "ROM ARCHIVE" / "v1.x").mkdir(parents=True)
        (self.t / "two").mkdir()
        (self.src / "ROM ARCHIVE" / "v1.x" / "it's a game.gba").write_bytes(b"rom")
        (self.src / "PRIVATE").mkdir()
        (self.src / "PRIVATE" / "week.7z").write_bytes(b"sealed")
        self.away = set()
        mock.patch.object(a, "HOME", self.t / "home").start()
        mock.patch.object(a, "say").start()
        mock.patch.object(a, "mounted", side_effect=lambda p: p["volume"] not in self.away).start()
        self.addCleanup(mock.patch.stopall)
        (self.t / "home").mkdir()
        self.conf({"from": {"volume": str(self.t / "one"), "path": "ARCHIVES"}, "folders": ["ROM ARCHIVE", "PRIVATE"],
                   "to": [{"name": "TWO", "volume": str(self.t / "two"), "path": "ARCHIVES"}]})

    def conf(self, c):
        (self.t / "home" / "drives.json").write_text(json.dumps(c))

    def there(self):
        return sorted(str(p.relative_to(self.dst)) for p in self.dst.rglob("*") if p.is_file())

    def alerts(self):
        d = self.t / "home" / "caretaker" / "alerts"
        return [p.read_text() for p in d.iterdir()] if d.exists() else []

    ALL = ["PRIVATE/week.7z", "ROM ARCHIVE/v1.x/it's a game.gba"]

    def test_copies_and_records(self):
        self.assertEqual(a.main(["--act"]), 0)
        self.assertEqual(self.there(), self.ALL)
        state = json.loads((self.t / "home/archive_copies/TWO.json").read_text())
        self.assertEqual(sorted(state["files"]), self.ALL)
        self.assertTrue(state["done"])
        self.assertEqual(self.alerts(), [])

    def test_a_report_changes_nothing(self):
        self.assertEqual(a.main([]), 0)
        self.assertFalse(self.dst.exists())
        self.assertFalse((self.t / "home/archive_copies").exists())

    def test_removes_nothing_there(self):
        a.main(["--act"])
        (self.src / "PRIVATE" / "week.7z").unlink()
        self.assertEqual(a.main(["--act"]), 0)
        self.assertEqual(self.there(), self.ALL)

    def test_leaves_out_unfinished_files_and_other_folders(self):
        (self.src / "PRIVATE" / "next.7z.partial").write_bytes(b"x")
        (self.src / "PRIVATE" / ".DS_Store").write_bytes(b"x")
        (self.src / "codes.txt").write_bytes(b"x")
        self.assertEqual(a.main(["--act"]), 0)
        self.assertEqual(self.there(), self.ALL)

    def rot(self, path):
        at = path.stat()
        path.write_bytes(b"x" * at.st_size)
        os.utime(path, ns=(at.st_atime_ns, at.st_mtime_ns))

    def test_check_finds_a_copy_gone_bad(self):
        a.main(["--act"])
        self.rot(self.dst / "PRIVATE" / "week.7z")
        self.assertEqual(a.main(["--act"]), 0)          # same size and date: a nightly run does not re-read it
        self.assertEqual(a.main(["--check"]), 1)
        self.assertEqual(self.alerts(), [])
        with mock.patch.object(a.time, "time", return_value=time.time() + 31 * a.DAY):
            self.assertEqual(a.main(["--act"]), 1)
        self.assertIn("week.7z", self.alerts()[0])

    def test_an_original_gone_bad_does_not_replace_the_copy(self):
        a.main(["--act"])
        self.rot(self.src / "PRIVATE" / "week.7z")
        self.assertEqual(a.main(["--act", "--check"]), 1)
        self.assertEqual((self.dst / "PRIVATE" / "week.7z").read_bytes(), b"sealed")

    def test_a_drive_away_waits_then_warns_once_a_week(self):
        a.main(["--act"])
        self.away.add(str(self.t / "two"))
        start = time.time()
        for day, warned in ((1, 0), (8, 1), (9, 1), (16, 2)):
            with mock.patch.object(a.time, "time", return_value=start + day * a.DAY):
                self.assertEqual(a.main(["--act"]), 1)
            self.assertEqual(len(self.alerts()), warned, day)

    def test_a_drive_away_does_not_stop_the_next(self):
        c = json.loads((self.t / "home" / "drives.json").read_text())
        c["to"].insert(0, {"name": "GONE", "volume": str(self.t / "gone"), "path": "ARCHIVES"})
        self.conf(c)
        self.away.add(str(self.t / "gone"))
        self.assertEqual(a.main(["--act"]), 1)
        self.assertEqual(self.there(), self.ALL)

    def test_the_first_drive_away_copies_nothing(self):
        self.away.add(str(self.t / "one"))
        self.assertEqual(a.main(["--act"]), 1)
        self.assertFalse(self.dst.exists())

    def test_no_drives_no_work(self):
        (self.t / "home" / "drives.json").unlink()
        self.assertEqual(a.main(["--act"]), 0)


class Mounted(unittest.TestCase):
    def test_a_plain_folder_is_not_a_drive(self):
        d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, d)
        self.assertFalse(a.mounted({"volume": d}))
        self.assertTrue(a.mounted({"volume": "/"}))


if __name__ == "__main__":
    unittest.main()
