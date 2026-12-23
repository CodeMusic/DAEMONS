#!/usr/bin/env python3
"""python3 tools/test_wire_retroarch.py -- THE WIRE's RetroArch host (T-633) against a stand-in RetroArch on a port of its own."""
import socket
import sys
import threading
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wire_retroarch as w  # noqa: E402

WIRE, STR4, SB2, BLOCK2 = 0x0203AAB8, 0x02021D18, 0x0300538C, 0x02024588
CHARMAP = {" ": 0x00, **{chr(65 + i): 0xBB + i for i in range(26)}, **{chr(97 + i): 0xD5 + i for i in range(26)}, ".": 0xAD}
PACK = {"format": 1, "widths": [6] * 256, "charmap": CHARMAP, "maps": {"3.0": ["PalletTown", "BLANCHE TOWN"]},
        "builds": {"0967f05f": {"name": "daemonsContent", "wire": WIRE, "str4": STR4, "sb2": SB2}}}


class StandIn(threading.Thread):
    """Answers as RetroArch 1.14 does; `ram` is a dict of bytes, `writes` every write in order."""

    def __init__(self):
        super().__init__(daemon=True)
        self.s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.s.bind(("127.0.0.1", 0))
        self.port, self.ram, self.writes = self.s.getsockname()[1], {}, []
        self.status, self.mapped, self.stale = "PLAYING mGBA,daemonsContent,crc32=967f05f", True, False
        self.start()

    def put(self, addr, data):
        self.ram.update({addr + i: b for i, b in enumerate(data)})

    def get(self, addr, n):
        return bytes(self.ram.get(addr + i, 0) for i in range(n))

    def run(self):
        while True:
            try:
                m, who = self.s.recvfrom(65536)
            except OSError:
                return
            p = m.decode().split()
            if self.stale:
                self.s.sendto(b"READ_CORE_MEMORY 1 00\n", who)
            if p[0] == "GET_STATUS":
                r = "GET_STATUS " + self.status
            elif not self.mapped:
                r = "%s %s -1 no memory map defined" % (p[0], p[1])
            elif p[0] == "READ_CORE_MEMORY":
                r = "%s %s %s" % (p[0], p[1], self.get(int(p[1], 16), int(p[2])).hex(" ").upper())
            else:
                data = bytes(int(b, 16) for b in p[2:])
                self.put(int(p[1], 16), data)
                self.writes.append((int(p[1], 16), data))
                r = "%s %s %d" % (p[0], p[1], len(data))
            self.s.sendto(r.encode() + b"\n", who)


class Wire(unittest.TestCase):
    def setUp(self):
        self.game, self.clock, self.asks, self.logs = StandIn(), 0.0, [], []
        self.addCleanup(self.game.s.close)
        self.game.put(SB2, BLOCK2.to_bytes(4, "little"))
        self.game.put(BLOCK2, bytes(CHARMAP[c] for c in "RED") + b"\xff")
        self.reply = lambda: (b"\xc2\xdd", "Hi", [{"ok": True}])
        self.host = w.Host(w.RetroArch("127.0.0.1", self.game.port, 0.2), PACK, self.line, self.logs.append, lambda: self.clock)

    def line(self, *who):
        self.asks.append(who)
        return self.reply()

    def ask(self, seq=7):
        self.game.put(WIRE, b"\0\0\0\0" + bytes([w.ASKED, 2, 3, 0]) + seq.to_bytes(2, "little") + b"\0\0")

    def think(self):
        for _ in range(100):
            if self.host.asked and self.host.asked["got"]:
                return
            time.sleep(0.01)
        self.fail("the mind never answered")

    def state(self):
        return self.game.get(WIRE + 4, 1)[0]

    def test_heartbeat_comes_back_after_the_game_clears_it(self):
        for _ in range(2):
            self.host.tick()
            self.assertEqual(self.game.get(WIRE, 4), b"WIRE")
            self.game.put(WIRE, b"\0\0\0\0")
        self.assertEqual(self.asks, [])

    def test_a_line_is_said_words_before_state(self):
        self.ask()
        self.host.tick(); self.think(); self.host.tick(); self.host.tick()
        self.assertEqual(self.asks, [("BLANCHE TOWN", "PalletTown", 2, "RED")])
        self.assertEqual([x for x in self.game.writes if x[0] != WIRE], [(STR4, b"\xc2\xdd\xff"), (WIRE + 4, bytes([w.ANSWERED]))])

    def test_the_heart_beats_while_the_mind_thinks(self):
        gate = threading.Event()
        self.reply = lambda: gate.wait(5) and (b"\xc2", "H", [{"ok": True}])
        self.ask()
        self.host.tick()
        self.game.put(WIRE, b"\0\0\0\0")
        self.host.tick()
        self.assertEqual((self.game.get(WIRE, 4), self.state()), (b"WIRE", w.ASKED))
        gate.set(); self.think(); self.host.tick()
        self.assertEqual(self.state(), w.ANSWERED)

    def test_a_line_too_late_is_dropped(self):
        self.ask()
        self.host.tick(); self.think()
        self.game.put(WIRE + 4, b"\0")          # the game stopped waiting
        self.host.tick()
        self.assertNotIn(STR4, [a for a, _ in self.game.writes])

    def test_the_line_of_one_ask_is_not_said_to_the_next(self):
        self.ask(7)
        self.host.tick(); self.think()
        self.ask(8)
        self.host.tick()
        self.assertEqual((self.state(), self.host.asked["seq"]), (w.ASKED, 8))
        self.assertNotIn(STR4, [a for a, _ in self.game.writes])

    def test_a_slow_mind_is_the_written_line(self):
        gate = threading.Event()
        self.addCleanup(gate.set)
        self.reply = lambda: gate.wait(5) and None
        self.ask()
        self.host.tick()
        self.clock = w.TOO_LATE
        self.host.tick()
        self.assertEqual(self.state(), w.FAILED)

    def test_no_mind_rests_the_heartbeat_and_a_refused_line_does_not(self):
        self.reply = lambda: (None, None, [{"ok": False}, {"ok": False}])
        self.ask(7)
        self.host.tick(); self.think(); self.host.tick()
        self.assertEqual((self.state(), self.host.quiet_until), (w.FAILED, 0))
        self.reply = lambda: (None, None, [{"error": "refused"}])
        self.ask(8)
        self.host.tick(); self.think(); self.host.tick()
        self.assertEqual(self.state(), w.FAILED)
        self.game.put(WIRE, bytes(5))
        self.host.tick()
        self.assertEqual(self.game.get(WIRE, 4), bytes(4))
        self.clock = w.QUIET
        self.host.tick()
        self.assertEqual(self.game.get(WIRE, 4), b"WIRE")

    def test_nothing_is_written_into_another_game(self):
        for status in ("PLAYING mGBA,other,crc32=11111111", "CONTENTLESS"):
            self.game.status = status
            self.host.tick()
        self.assertEqual(self.game.writes, [])

    def test_away(self):
        self.game.mapped = False
        self.assertRaises(w.Away, self.host.tick)
        self.game.s.close()
        self.assertRaises(w.Away, self.host.tick)

    def test_a_late_reply_is_passed_over(self):
        self.game.stale = True
        self.host.tick()
        self.assertEqual(self.game.get(WIRE, 4), b"WIRE")


if __name__ == "__main__":
    unittest.main()
