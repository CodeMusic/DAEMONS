#!/usr/bin/env python3
"""python3 tools/test_throttle.py -- the governor's arithmetic and how it finds sessions; nothing is paused."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import testhome  # noqa: E402
import throttle as t  # noqa: E402


def setUpModule():
    testhome.isolate()   # a home of its own, only while this file's tests run (T-910)


CLI = "/Users/x/Library/Application Support/Claude/claude-code/2.1.335/b/claude.app/Contents/MacOS/claude"


class Throttle(unittest.TestCase):
    def test_cpu_time(self):
        self.assertAlmostEqual(t.cpu_seconds("64:56.54"), 3896.54)
        self.assertAlmostEqual(t.cpu_seconds("1:02:03"), 3723)
        self.assertAlmostEqual(t.cpu_seconds("0:00.50"), 0.5)

    def test_fair_shares(self):
        # one wants little: it keeps all of it, and the other two split the rest equally
        self.assertEqual(t.shares({"a": 1, "b": 8, "c": 8}, 7), {"a": 1, "b": 3, "c": 3})
        self.assertEqual(t.shares({"a": 4, "b": 4}, 8), {"a": 4, "b": 4})

    def test_nothing_paused_under_the_room(self):
        self.assertEqual(t.paused_fractions({"a": 2, "b": 3}, 6), {})

    def test_paused_to_fit(self):
        f = t.paused_fractions({"a": 1, "b": 8, "c": 8}, 7)
        self.assertNotIn("a", f)
        self.assertAlmostEqual(f["b"], 1 - 3 / 8)
        self.assertAlmostEqual(f["c"], 1 - 3 / 8)

    def test_never_paused_whole(self):
        self.assertEqual(t.paused_fractions({"a": 100}, 1), {"a": t.MOST_PAUSED})

    def test_sessions(self):
        me, other = t.ME, t.ME + 1
        procs = {  # pid: (ppid, uid, cpu, command, terminal)
            10: (1, me, 0, "/Applications/Claude.app/Contents/MacOS/Claude", "??"),
            20: (10, me, 0, CLI, "??"),                      # a session from the app
            21: (20, me, 0, "/bin/zsh", "??"),
            22: (21, me, 0, "/usr/bin/make", "??"),
            23: (22, me, 0, CLI, "??"),                      # claude inside a session belongs to the outer one
            30: (2, me, 0, "/bin/zsh", "ttys001"),
            31: (30, me, 0, "/Users/x/.local/bin/claude", "ttys001"),   # started in a Terminal
            32: (31, me, 0, "/usr/bin/node", "ttys001"),
            40: (1, other, 0, CLI, "??"),                    # someone else's
            50: (1, me, 0, "/usr/bin/python3", "??"),         # not a session
        }
        got = t.sessions(procs)
        self.assertEqual(sorted(got), [20, 31])
        self.assertEqual(sorted(got[20]), [20, 21, 22, 23])
        self.assertEqual(got[31], [32])                      # the Terminal's own job is never paused
        self.assertEqual(sorted(t.sessions(procs, spare={21, 22, 23, 20})), [31])

    def test_wants_reads_through_the_pause(self):
        g = t.Governor({"ceiling": 50, "floor": 10})
        g.paused = {"a": 0.5}
        g.decide({"a": [1]}, {"a": 1.0}, 0.0)
        self.assertAlmostEqual(g.wants["a"], 2.0)            # used 1 core while running half the time


if __name__ == "__main__":
    unittest.main()
