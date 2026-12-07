#!/usr/bin/env python3
"""The crossing between the islands (src/seagallop.c): our hydrofoil, on a sea that is the TOWN MAP's score (T-805).

    python3 tools/genferry.py                # report
    python3 tools/genferry.py --sheet OUT    # the screen, vanilla's beside ours
    python3 tools/genferry.py --write

The ship in harbour has been ours since T-167 (genships.py); the crossing still showed vanilla's catamaran on vanilla's
sea. The ship here IS genships.seagallop(), so the two can never differ: lifted 18 pixels, because the scene puts the
wake at the sprite's middle. The sheet is a whole 64x64: the sprite always was, and vanilla's 40 rows left it reading
24 rows past the end. The sea is staff lines, and what streams by on them is notes and bits. The eastbound map is the
westbound one: vanilla's flipped each tile in place, which would break a note in two. The wake is spray that comes apart
into bits. Water colours are vanilla's own sea.
"""
import io, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daemonslib
from daemonslib import write_pal
from PIL import Image

ARGV, sys.argv = sys.argv[1:], sys.argv[:1]
import genships
G = os.path.join(genships.GBA, "graphics/seagallop")
LIFT = 18

NOTE8 = ["...#....", "...##...", "...#.#..", "...#..#.", "...#..#.", "...#....", ".###....", "####....", ".##....."]
BEAM = ["...########.", "...########.", "...#......#.", "...#......#.", "...#......#.", "...#......#.", ".###....###.",
        "####...####.", ".##.....##.."]
ONE = ["..##..", ".###..", "..##..", "..##..", "..##..", "..##..", ".####."]
ZERO = [".####.", "##..##", "##..##", "##..##", "##..##", "##..##", ".####."]
#  (the glyph, where in its 32x16 field, the streak it leaves: x, y, length)
FIELDS = [(NOTE8, (3, 4), [(13, 10, 9), (17, 5, 6)]), (ONE, (18, 4), [(4, 7, 10), (26, 10, 4)]),
          (BEAM, (12, 3), [(1, 9, 8), (26, 6, 5)]), (ZERO, (6, 5), [(15, 8, 12)]), (None, None, [(9, 3, 14)])]
#  each field's tiles: the top four, the bottom four (the last has only a top)
AT = [(0, 16), (4, 20), (8, 24), (12, 28), (32, None)]
DEEP, SEA, MID, PALE, WHITE = 5, 6, 4, 3, 1


def sea(x, y):
    return DEEP if y % 16 in (1, 4, 7, 10, 13) else SEA


def vanilla(name):
    im = Image.open(io.BytesIO(daemonslib.upstream(genships.GBA, "graphics/seagallop/" + name, binary=True)))
    im.load()
    return im


def water():
    im = vanilla("water.png")

    def put(t, x, y, v):
        im.putpixel((t % 8 * 8 + x, t // 8 * 8 + y), v)
    for t, (ox, oy) in {36: (0, 0), 37: (8, 0), 38: (0, 8), 39: (8, 8)}.items():
        for y in range(8):
            for x in range(8):
                put(t, x, y, sea(ox + x, oy + y))
    for (glyph, at, streaks), (top, bot) in zip(FIELDS, AT):
        f = [[sea(x, y) for x in range(32)] for y in range(16)]
        for x, y, n in streaks:
            for k in range(n):
                f[y][x + k] = PALE if n // 4 <= k < n - n // 4 else MID
        if glyph:
            for y, r in enumerate(glyph):
                for x, c in enumerate(r):
                    if c == "#":
                        f[at[1] + y][at[0] + x] = 2 if y < len(glyph) // 2 else 3
        for y in range(16):
            for x in range(32):
                t = top if y < 8 else bot
                if t is not None:
                    put(t + x // 8, x % 8, y % 8, f[y][x])
    return im


def ship():
    s = genships.seagallop()
    im = Image.new("P", (64, 64), 0)
    im.paste(s.crop((0, LIFT, 64, 64)), (0, 0))
    im.putpalette([c for rgb in genships.SEA_PAL for c in rgb] + [0] * (768 - 48))
    return im


TINY = (["###", "#.#", "#.#", "###"], [".#.", "##.", ".#.", "###"])


def wake():
    """four 32x32 frames, the ship to their left: a line of spray, then foam, then foam and bits; the last unused"""
    im = Image.new("P", (32, 128), 0)
    im.putpalette(ship().getpalette())
    W, S = 14, 11

    def dot(f, x, y, v):
        if 0 <= x < 32 and 0 <= y < 32:
            im.putpixel((x, f * 32 + y), v)
    #  a puff stays where it was made (one every five frames, fifteen pixels on), so each is a soft lens of foam: a thin
    #  line under the hull, then swelling, then broken
    for f, (half, high, gap) in enumerate(((10, 1.6, 99), (14, 4.2, 6), (15, 5.5, 2))):
        for x in range(32):
            for y in range(32):
                e = ((x - 15.5) / half) ** 2 + ((y - 23.5) / high) ** 2
                if e < 1 and (x * 5 + y * 3 + x * y) % gap:
                    if f < 2 or (x + 2 * y) % 5 < 2:
                        dot(f, x, y, W if e < .6 and f < 2 else S)
    for f, bits in {1: [(24, 15, 1), (6, 27, 0)],
                    2: [(3, 14, 1), (25, 27, 0), (15, 11, 0)]}.items():
        for x, y, b in bits:
            for dy, r in enumerate(TINY[b]):
                for dx, c in enumerate(r):
                    if c == "#":
                        dot(f, x + dx, y + dy, W if f < 2 else S)
    return im


def build():
    wb = daemonslib.upstream(genships.GBA, "graphics/seagallop/wb_tilemap.bin", binary=True)
    return {"water.png": water(), "ferry_sprite.png": ship(), "wake.png": wake(), "eb_tilemap.bin": wb}


def screen(files, pal, wpal):
    o = Image.new("RGB", (240, 160))
    t = struct.unpack("<1024H", files["wb"])
    w = files["water.png"]
    for k, v in enumerate(t):
        for y in range(8):
            for x in range(8):
                X, Y, n = k % 32 * 8 + x, k // 32 * 8 + y, v & 0x3FF
                if X < 240 and Y < 160 and n // 8 * 8 + y < w.height:
                    o.putpixel((X, Y), wpal[w.getpixel((n % 8 * 8 + x, n // 8 * 8 + y))])

    def spr(im, x0, y0):
        for y in range(im.height):
            for x in range(im.width):
                c = im.getpixel((x, y))
                if c and 0 <= x0 + x < 240:
                    o.putpixel((x0 + x, y0 + y), pal[c])
    for f, x in ((2, 170), (2, 155), (1, 140), (1, 125), (0, 110), (0, 100)):       # one every five frames, 3px a frame
        spr(files["wake.png"].crop((0, f * 32, 32, f * 32 + 32)), x, 76)
    spr(files["ferry_sprite.png"], 70, 60)
    return o.resize((720, 480), Image.NEAREST)


def main():
    new = build()
    if "--sheet" in ARGV:
        wp = vanilla("water.png").getpalette()
        wpal = [tuple(wp[i * 3:i * 3 + 3]) for i in range(16)]
        van = {n: vanilla(n) for n in ("water.png", "ferry_sprite.png", "wake.png")}
        vp = van["wake.png"].getpalette()
        van["wb"] = new["wb"] = new["eb_tilemap.bin"]
        o = Image.new("RGB", (1452, 480), (236, 234, 226))
        o.paste(screen(van, [tuple(vp[i * 3:i * 3 + 3]) for i in range(16)], wpal), (0, 0))
        o.paste(screen(new, genships.SEA_PAL, wpal), (732, 0))
        o.save(ARGV[ARGV.index("--sheet") + 1])
        return 0
    write, n = "--write" in ARGV, 0
    for name, it in new.items():
        p = os.path.join(G, name)
        if isinstance(it, bytes):
            same = open(p, "rb").read() == it
        else:
            was = Image.open(p)
            same = was.size == it.size and was.tobytes() == it.tobytes()
        if not same:
            n += 1
            print("  %s %s" % ("wrote" if write else "differs:", name))
            if write:
                open(p, "wb").write(it) if isinstance(it, bytes) else it.save(p, bits=4)
    p = os.path.join(G, "ferry_and_wake.pal")
    if daemonslib.read_pal(p) != genships.SEA_PAL:
        n += 1
        print("  %s ferry_and_wake.pal" % ("wrote" if write else "differs:"))
        if write:
            write_pal(p, genships.SEA_PAL)
    if not n:
        print("  everything is as this makes it")
    return 0


if __name__ == "__main__":
    sys.exit(main())
