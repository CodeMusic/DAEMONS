#!/usr/bin/env python3
"""T-630 THE MAILBOX, from outside the game: write the inbox into a COPY of a save, and read the outbox back.

    python3 tools/wire_mailbox.py read  COPY.sav
    python3 tools/wire_mailbox.py write COPY.sav --batch 7 --line "1:It rained here all night." --line "3:..."

The reference for the hub's half (the companion's C-569: SYNC writes the inbox and reads the outbox) and the field
test's way of putting messages on THE TELEPHONE (T-628) without a companion. FORMAT 1, as src/daemons_mailbox.c reads
it and docs/wire-spike.md 3 records: flash sectors 30 (the inbox) and 31 (the outbox), each a u32 sentinel 0xB39D
first, little-endian. A .sav is the flash chip, sector N at N * 0x1000; mGBA's 16-byte RTC footer, if any, is kept.

Each --line is NIGHTS:WORDS (nightsAgo, then the words); the words are wrapped to the 208px box here, two lines a box,
as the hub's checker wraps them, and refused if they will not go in two boxes or use a character the font has not got.
Never run it on the user's own save (CLAUDE.md): it refuses engineGba/*.sav.
"""
import argparse, os, struct, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fontwidth import font                                    # noqa: E402

SECTOR = 0x1000
INBOX, OUTBOX = 30, 31
SENTINEL = 0xB39D
SPACE = 3968 - 4
FORMAT = 1
KINDS = {"line": 1, "rumour": 2, "page": 3, "gift": 4}
EVENTS = {1: "LISTENED", 2: "CALLED OUT"}
BOX_PX, NEWLINE, PROMPT_CLEAR, EOS = 208, 0xFE, 0xFB, 0xFF


def wsum(b):
    b = b + b"\0" * (-len(b) % 4)
    return sum(struct.unpack("<%dI" % (len(b) // 4), b)) & 0xFFFFFFFF


def encode(text):
    widths, cm = font()
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word) if cur else word
        if any(c not in cm for c in trial):
            raise SystemExit("wire_mailbox: the font has no %r" % [c for c in trial if c not in cm][0])
        if sum(widths[cm[c]] for c in trial) <= BOX_PX:
            cur = trial
        else:
            lines.append(cur); cur = word
    if cur:
        lines.append(cur)
    if len(lines) > 4:
        raise SystemExit("wire_mailbox: %r needs %d lines; two boxes hold four" % (text, len(lines)))
    out = bytearray()
    for i, line in enumerate(lines):
        if i:
            out.append(PROMPT_CLEAR if i % 2 == 0 else NEWLINE)
        out += bytes(cm[c] for c in line)
    out.append(EOS)
    return bytes(out)


def guard(path):
    if os.path.realpath(path).startswith(os.path.realpath(os.path.join(os.path.dirname(__file__), "..", "engineGba"))) \
            or os.path.realpath(path).startswith(os.path.realpath(os.path.expanduser("~/Projects/pokefirered-daemons"))):
        raise SystemExit("wire_mailbox: that is the user's own save -- copy it to the scratchpad first")


def write(path, batch, lines, day=0):
    guard(path)
    body = bytearray()
    for nights, kind, text in lines:
        words = encode(text)
        body += struct.pack("<BBHBB", KINDS[kind], nights, 0, 0, len(words)) + words
    if len(body) > SPACE - 16:
        raise SystemExit("wire_mailbox: %d bytes of messages; the inbox holds %d" % (len(body), SPACE - 16))
    sector = struct.pack("<I", SENTINEL) + struct.pack("<HHIHHI", FORMAT, batch, day, len(lines), len(body), wsum(bytes(body))) + body
    sav = bytearray(open(path, "rb").read())
    sav[INBOX * SECTOR:INBOX * SECTOR + SECTOR] = sector + b"\xff" * (SECTOR - len(sector))
    open(path, "wb").write(sav)
    print("wire_mailbox: wrote batch %d, %d message(s), %d bytes, into %s" % (batch, len(lines), len(body), path))


def read(path):
    _, cm = font()
    back = {v: k for k, v in sorted(cm.items(), key=lambda kv: kv[0].isascii()) if len(k) == 1}   # ASCII wins
    back.update({NEWLINE: " / ", PROMPT_CLEAR: " // "})
    sav = open(path, "rb").read()
    inbox = sav[INBOX * SECTOR:(INBOX + 1) * SECTOR]
    if struct.unpack_from("<I", inbox)[0] != SENTINEL:
        print("inbox: none")
    else:
        fmt, batch, day, count, length, checksum = struct.unpack_from("<HHIHHI", inbox, 4)
        body = inbox[20:20 + length]
        print("inbox: format %d, batch %d, %d message(s), %d bytes, checksum %s"
              % (fmt, batch, count, length, "good" if wsum(body) == checksum else "BAD"))
        at = 0
        for _ in range(count):
            kind, nights, who, local, n = struct.unpack_from("<BBHBB", body, at)
            words = "".join(back.get(b, "?") for b in body[at + 6:at + 6 + n] if b != EOS)
            print("  %s, %d night(s) ago: %s" % ({v: k for k, v in KINDS.items()}.get(kind, kind), nights, words))
            at += 6 + n
    out = sav[OUTBOX * SECTOR:(OUTBOX + 1) * SECTOR]
    if struct.unpack_from("<I", out)[0] != SENTINEL:
        print("outbox: none")
        return
    fmt, batch_read, minutes, count, checksum = struct.unpack_from("<HHIHH", out, 4)
    ring = (SPACE - 12) // 8
    kept = min(count, ring)
    s = wsum(out[16:16 + kept * 8])
    print("outbox: format %d, heard batch %d, at %d played minutes, %d event(s), checksum %s"
          % (fmt, batch_read, minutes, count, "good" if ((s + (s >> 16)) & 0xFFFF) == checksum else "BAD"))
    for i in range(max(0, count - ring), count):
        kind, arg, map_id, at = struct.unpack_from("<BBHI", out, 16 + (i % ring) * 8)
        print("  %s (%d) on map %d.%d at %d minutes" % (EVENTS.get(kind, kind), arg, map_id >> 8, map_id & 0xFF, at))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("what", choices=["read", "write"])
    ap.add_argument("sav")
    ap.add_argument("--batch", type=int, default=1)
    ap.add_argument("--line", action="append", default=[], help="NIGHTS:WORDS")
    ap.add_argument("--kind", default="line", choices=sorted(KINDS))
    a = ap.parse_args()
    if a.what == "read":
        return read(a.sav)
    lines = []
    for l in a.line:
        nights, _, text = l.partition(":")
        lines.append((int(nights), a.kind, text))
    write(a.sav, a.batch, lines)


if __name__ == "__main__":
    main()
