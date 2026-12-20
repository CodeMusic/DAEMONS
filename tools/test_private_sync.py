#!/usr/bin/env python3
"""python3 tools/test_private_sync.py -- what each private path shares; temporary folders only, no Syncthing."""
import fnmatch
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import private_sync as p


class Plan(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.repo = Path(t.name)

    def plan(self, *lines):
        (self.repo / ".stignore").write_text("\n".join(lines) + "\n")
        return {root: [l for l in ls if not l.startswith("//")] for root, ls in p.plan(self.repo, "x", "X").values()}

    def test_a_file_shares_its_conflict_copies(self):
        self.assertEqual(self.plan("!/docs/books/sealed.pdf"),
                         {"docs/books": ["!/sealed.pdf", "!/sealed.sync-conflict-*.pdf", "(?d).DS_Store", "*"]})

    def test_the_pattern_matches_syncthings_name_and_no_other_file(self):
        made = p.conflicts("sealed.pdf")
        self.assertTrue(fnmatch.fnmatch("sealed.sync-conflict-20261207-101112-ABCDEFG.pdf", made))
        self.assertFalse(fnmatch.fnmatch("other.sync-conflict-20261207-101112-ABCDEFG.pdf", made))
        self.assertFalse(fnmatch.fnmatch("sealed.draft.pdf", made))
        self.assertTrue(fnmatch.fnmatch("notes.sync-conflict-20261207-101112-ABCDEFG", p.conflicts("notes")))

    def test_a_glob_that_takes_them_in_gains_nothing(self):
        self.assertEqual(self.plan("!/gfx/back_*")["gfx"], ["!/back_*", "(?d).DS_Store", "*"])
        self.assertEqual(self.plan("!/gfx/*.png")["gfx"], ["!/*.png", "!/*.sync-conflict-*.png", "(?d).DS_Store", "*"])

    def test_a_folder_shares_everything_already(self):
        (self.repo / "docs/private").mkdir(parents=True)
        self.assertEqual(self.plan("!/docs/private"), {"docs/private": ["(?d).DS_Store"]})


if __name__ == "__main__":
    unittest.main()
