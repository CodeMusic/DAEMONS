#!/usr/bin/env python3
"""python3 tools/test_tickets_nightly.py -- T-861: tickets_nightly.sh's releasing(), on real stand-in processes."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "tickets_nightly.sh"
PYTHONS = {p for p in ("/usr/bin/python3", sys.executable, shutil.which("python3")) if p and os.path.exists(p)}


def function():
    text = SCRIPT.read_text()
    start = text.index("releasing() {")
    return text[start:text.index("\n}\n", start) + 3]


class Releasing(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.t = Path(t.name)

    def seen(self, python, name):
        """Whether releasing()'s own pgrep line finds this process. Any real release running beside it is not counted."""
        f = self.t / name
        f.write_text("import time\nprint('up', flush=True)\ntime.sleep(60)\n")
        p = subprocess.Popen([python, str(f)], stdout=subprocess.PIPE, text=True)
        try:
            self.assertEqual(p.stdout.readline(), "up\n")
            line = next(l for l in function().splitlines() if "pgrep" in l)
            pattern = line.split("pgrep -fl '")[1].split("'")[0]
            return str(p.pid) in subprocess.run(["pgrep", "-f", pattern], capture_output=True, text=True).stdout.split()
        finally:
            p.kill()
            p.wait()
            p.stdout.close()

    def test_each_release_script_is_seen_under_every_python(self):
        for python in PYTHONS:
            for name in ("romrelease", "check_fresh_clone", "ghrelease", "releasedocs"):
                with self.subTest(python=python, name=name):
                    self.assertTrue(self.seen(python, name + ".py"))

    def test_anything_else_is_not(self):
        self.assertFalse(self.seen(sys.executable, "other.py"))

    def run_it(self):
        env = {"HOLD_FILE": str(self.t / "hold"), "HOLD_DIR": str(self.t / "hold.d"), "PATH": "/usr/bin:/bin"}
        return subprocess.run(["/bin/bash", "-c", function() + "releasing"], env=env, capture_output=True, text=True)

    def test_a_hold_is_said(self):
        (self.t / "hold").write_text("audio: recording")
        r = self.run_it()
        self.assertEqual((r.returncode, "audio: recording" in r.stdout), (0, True))


if __name__ == "__main__":
    unittest.main()
