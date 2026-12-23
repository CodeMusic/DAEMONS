#!/usr/bin/env python3
"""T-633: THE WIRE's host for RetroArch (a Pi: the Game HAT, the DAEMICOM; docs/wire-spike.md 1.3).

    python3 tools/wire_retroarch.py --pack .theatre/wire-pack.json       # on a machine with engineGba built: make the pack
    python3 wire_retroarch.py --from wire-pack.json --model qwen2.5:1.5b # on the Pi: host the game RetroArch is running
    python3 wire_retroarch.py --from wire-pack.json --model qwen2.5:1.5b --measure 30     # a model on this machine, timed

It does what tools/wire_host.lua and tools/wire_bridge.py do together, over RetroArch's network commands (UDP 55355):
the heartbeat into gDaemonsWire.host, the ask read out of RAM, the line written into gStringVar4, then WIRE_ANSWERED.
RetroArch needs `network_cmd_enable = "true"` in retroarch.cfg and a core that describes its memory (mGBA's does).

The Pi needs three files of tools/ (this one, wire_bridge.py, fontwidth.py) and the pack: a build's addresses move with
every build, so the pack holds them for each ROM by its CRC32, with the town names, the charmap and the glyph widths.
RetroArch says which ROM it runs, by the same CRC32, and nothing is ever written into a game the pack does not name.
The pack is made from the engine: keep it out of git, and make it again with every build.

RetroArch listens for commands on every network interface and asks for no password: anyone on the network could write
into the running game. Keep UDP 55355 closed to the network on the Pi, and run this on the Pi itself.

A LOCAL MODEL ONLY, as wire_bridge.py: Ollama on this machine, or any OpenAI-compatible /v1 with --openai.
"""
import argparse, json, os, re, socket, sys, threading, time, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wire_bridge as wb  # noqa: E402

MAGIC = b"WIRE"                                 # include/daemons_wire.h
ASKED, ANSWERED, FAILED = 1, 2, 3
STATE = 4                                       # offsetof(struct DaemonsWire, state)
EVERY = 0.1                                     # the game waits 30 frames (half a second) for a heartbeat
TOO_LATE = 18                                   # WIRE_PATIENCE is 20 seconds
QUIET = 60                                      # with no mind to be had: no heartbeat, so nobody waits on it
BUILDS = ("daemonsContent", "daemonsContext", "daemonsContent_debug", "daemonsContext_debug")


def make_pack(gba):
    builds = {}
    for name in BUILDS:
        rom, elf = (os.path.join(gba, name + ext) for ext in (".gba", ".elf"))
        if not (os.path.exists(rom) and os.path.exists(elf)):
            continue
        sym = wb.symbols(elf)
        with open(rom, "rb") as f:
            crc = "%08x" % zlib.crc32(f.read())
        builds[crc] = {"name": name, "wire": sym["gDaemonsWire"], "str4": sym["gStringVar4"], "sb2": sym["gSaveBlock2Ptr"]}
    widths, cm = wb.font()
    return {"format": 1, "builds": builds, "widths": widths, "charmap": cm,
            "maps": {"%d.%d" % k: v for k, v in wb.map_names().items()}}


class Away(Exception):
    """RetroArch did not answer, or has no memory to give."""


class RetroArch:
    def __init__(self, host="127.0.0.1", port=55355, timeout=0.5):
        self.s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.s.connect((host, port))
        self.timeout = timeout

    def ask(self, command, expect):
        """The reply that begins with `expect`; a late reply to an earlier command is passed over."""
        end = time.monotonic() + self.timeout
        try:
            self.s.send(command.encode())
            while True:
                left = end - time.monotonic()
                if left <= 0:
                    raise Away("no answer")
                self.s.settimeout(left)
                reply = self.s.recv(65536).decode("ascii", "replace").strip()
                if reply.startswith(expect):
                    return reply[len(expect):].split()
        except OSError as e:                    # a timeout, or nothing on that port
            raise Away(str(e))

    def crc(self):
        """The running game's CRC32, or None when no game is running."""
        m = re.search(r"crc32=([0-9a-f]+)", " ".join(self.ask("GET_STATUS", "GET_STATUS")))
        return m.group(1).zfill(8) if m else None

    def read(self, addr, n):
        got = self.ask("READ_CORE_MEMORY %x %d" % (addr, n), "READ_CORE_MEMORY %x " % addr)
        if len(got) != n or got[0] == "-1":
            raise Away("cannot read 0x%08X: %s" % (addr, " ".join(got)[:60]))
        return bytes(int(b, 16) for b in got)

    def write(self, addr, data):
        got = self.ask("WRITE_CORE_MEMORY %x %s" % (addr, data.hex(" ")), "WRITE_CORE_MEMORY %x " % addr)
        if got[:1] != [str(len(data))]:
            raise Away("cannot write 0x%08X: %s" % (addr, " ".join(got)[:60]))


class Host:
    """tick() many times a second. line(town, folder, speaker, name) -> (bytes or None, text, tries); it runs beside
    the heartbeat, because the game gives up on a host that is silent for half a second."""

    def __init__(self, ra, pack, line, log=print, now=time.monotonic):
        self.ra, self.pack, self.line, self.log, self.now = ra, pack, line, log, now
        self.enc = wb.Encoder((pack["widths"], pack["charmap"]))
        self.running = None                     # the CRC32 last seen
        self.asked = None                       # the ask being answered
        self.quiet_until = 0

    def tick(self):
        crc = self.ra.crc()
        build = self.pack["builds"].get(crc)
        if crc != self.running:
            self.running, self.asked = crc, None
            self.log("running %s" % build["name"] if build else "no game" if crc is None
                     else "a game the pack does not name (%s): nothing is written" % crc)
        if not build:
            return
        w = self.ra.read(build["wire"], 12)
        quiet = self.now() < self.quiet_until
        if not quiet:
            self.ra.write(build["wire"], MAGIC)
        if w[STATE] != ASKED:
            self.asked = None
            return
        seq = int.from_bytes(w[8:10], "little")
        if self.asked and self.asked["seq"] == seq:
            return self.answer(build)
        self.asked = {"seq": seq, "at": self.now(), "got": None}
        if quiet:
            return self.ra.write(build["wire"] + STATE, bytes([FAILED]))
        threading.Thread(target=self.think, args=(self.asked, build, w[5], w[6], w[7], self.name(build)), daemon=True).start()

    def name(self, build):
        sb2 = int.from_bytes(self.ra.read(build["sb2"], 4), "little")
        return self.enc.decode(self.ra.read(sb2, 8).split(b"\xff")[0]) if sb2 >> 24 == 2 else ""

    def think(self, ask, build, speaker, group, num, name):
        folder, town = self.pack["maps"].get("%d.%d" % (group, num), ("?", "?"))
        ask["who"] = "%s %d" % (folder, speaker)
        try:
            ask["got"] = self.line(town, folder, speaker, name)
        except Exception as e:                  # a mind that is down is a written line, never a hang
            ask["got"] = (None, None, [{"error": str(e)}])

    def answer(self, build):
        ask, waited = self.asked, self.now() - self.asked["at"]
        if ask.get("done") or (ask["got"] is None and waited < TOO_LATE):
            return
        raw, text, tries = ask["got"] or (None, None, [{"error": "too slow"}])
        if raw:
            self.ra.write(build["str4"], raw + bytes([wb.EOS]))     # the words first, then the state
        self.ra.write(build["wire"] + STATE, bytes([ANSWERED if raw else FAILED]))
        ask["done"] = True
        if not raw and any("error" in t for t in tries):
            self.quiet_until = self.now() + QUIET
        self.log(json.dumps({"seq": ask["seq"], "who": ask.get("who"), "said": text, "tries": tries, "s": round(waited, 2)}))


def serve(host, every=EVERY):
    away = False
    while True:
        began = time.monotonic()
        try:
            host.tick()
            if away:
                host.log("RetroArch is back")
            away = False
        except Away as e:
            if not away:
                host.log("RetroArch is away (%s): is network_cmd_enable on?" % e)
            away, host.running, host.asked = True, None, None
        time.sleep(1 if away else max(0, every - (time.monotonic() - began)))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pack", metavar="OUT", help="write the pack from engineGba's builds, and stop")
    ap.add_argument("--from", dest="pack_in", metavar="PACK", help="the pack to host with (without it: engineGba's builds here)")
    ap.add_argument("--retroarch", default="127.0.0.1:55355", metavar="HOST:PORT")
    ap.add_argument("--model", default="qwen2.5:1.5b")
    ap.add_argument("--ollama", default="http://127.0.0.1:11434")
    ap.add_argument("--openai", help="an OpenAI-compatible /v1 instead of Ollama (local minds only)")
    ap.add_argument("--key-env", default="WIRE_MIND_KEY", help="the environment variable holding --openai's key")
    ap.add_argument("--measure", type=int, metavar="N", help="N asks, no emulator: this model's times and rates here")
    a = ap.parse_args()
    if a.openai and "openrouter" in a.openai:
        sys.exit("wire_retroarch: a local mind only -- never the paid one")
    if a.pack_in:
        with open(a.pack_in, encoding="utf-8") as f:
            pack = json.load(f)
        if pack.get("format") != 1:
            sys.exit("wire_retroarch: %s is not a pack this reads" % a.pack_in)
    else:
        pack = make_pack(wb.GBA)
    if a.pack:
        os.makedirs(os.path.dirname(os.path.abspath(a.pack)), exist_ok=True)
        with open(a.pack, "w", encoding="utf-8") as f:
            json.dump(pack, f, ensure_ascii=False)
        return print("wire_retroarch: %s holds %s" % (a.pack, ", ".join(b["name"] for b in pack["builds"].values()) or "no build"))

    mind, enc = wb.Mind(a), wb.Encoder((pack["widths"], pack["charmap"]))
    if a.measure:
        return wb.measure(mind, enc, a.measure)
    where, port = a.retroarch.rsplit(":", 1)
    serve(Host(RetroArch(where, int(port)), pack, lambda *who: wb.line_for(mind, enc, *who),
               log=lambda t: print("wire_retroarch: " + t, flush=True)))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
