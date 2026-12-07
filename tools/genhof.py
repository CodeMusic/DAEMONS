#!/usr/bin/env python3
"""The HALL OF FAME's backdrop (T-809): the paper it records you on, not vanilla's one striped tile.

    python3 tools/genhof.py                # report
    python3 tools/genhof.py --sheet OUT    # vanilla's beside ours, a team standing on each
    python3 tools/genhof.py --write

Continuous ledger paper, banded and punched down both edges, ruled into the three columns the daemons stand in (bible
4.2: she records you into a system that flattens you into stats). The colour it fades a recorded daemon toward is the
paper's own (HALL_OF_FAME_BG_PAL). src/hall_of_fame.c's DrawHofBackground lays these twelve tiles out.
  0 clear, 1 the black border, 2-3 the bands, 4-5 the margin and its hole, 6-7 the left tear, 8-9 the right tear,
  10-11 the column's rule
"""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daemonslib
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GBA = os.path.join(ROOT, "engineGba")
PNG = "graphics/hall_of_fame/hall_of_fame.png"
#  0 clear, 1 black, 2 band light, 3 band dark, 4 margin, 5 tear, 6 hole, 7 hole's rim, 8 rule on light, 9 rule on dark
PAL = [(0, 0, 0), (0, 0, 0), (197, 213, 246), (172, 189, 238), (222, 230, 255), (131, 148, 197), (74, 82, 123),
       (156, 172, 213), (180, 197, 230), (156, 172, 222)] + [(0, 0, 0)] * 4 + [(65, 65, 65), (255, 255, 255)]
HOLE = ["44444444", "44477444", "44766444", "44666644", "44666644", "44466444", "44444444", "44444444"]


def fill(c):
    return [[c] * 8 for _ in range(8)]


def tear(band, col):
    """the margin on one side of the perforation, the band on the other"""
    t = [[4 if (x < 4) == (col == 4) else band for x in range(8)] for _ in range(8)]
    for y in range(8):
        if y % 4 < 2:
            t[y][col if col == 4 else 3] = 5
    return t


def rule(band, ink):
    t = fill(band)
    for y in range(8):
        t[y][7] = ink
    return t


def tiles():
    return [fill(0), fill(1), fill(2), fill(3), fill(4), [[int(c) for c in r] for r in HOLE],
            tear(2, 4), tear(3, 4), tear(2, 3), tear(3, 3), rule(2, 8), rule(3, 9)]


def cell(x, y):
    """the same layout as DrawHofBackground: which tile stands at column x, row y"""
    band = y // 2 & 1
    if x in (0, 29):
        return 4 + (y & 1)
    return {1: 6, 28: 8, 11: 10, 18: 10}.get(x, 2) + band


def image():
    im = Image.new("P", (96, 8))
    im.putpalette([c for rgb in PAL for c in rgb] + [0] * 720)
    for n, t in enumerate(tiles()):
        for y in range(8):
            for x in range(8):
                im.putpixel((n * 8 + x, y), t[y][x])
    return im


def screen(theirs):
    src = Image.open(io.BytesIO(daemonslib.upstream(GBA, PNG, binary=True))) if theirs else image()
    rgb, o = src.convert("RGB"), Image.new("RGB", (240, 160))
    for y in range(20):
        for x in range(30):
            n = 2 if theirs else cell(x, y)
            if y < 2 or y > 13:
                n = 1
            o.paste(rgb.crop((n % (src.width // 8) * 8, n // (src.width // 8) * 8, n % (src.width // 8) * 8 + 8, n // (src.width // 8) * 8 + 8)), (x * 8, y * 8))
    for who, x, y in (("venusaur", 120, 40), ("eevee", 56, 40), ("mew", 184, 40), ("pikachu", 120, 88), ("abra", 200, 88), ("gastly", 40, 88)):
        p = Image.open(os.path.join(GBA, "graphics/pokemon", who, "front.png")).crop((0, 0, 64, 64))
        pal = daemonslib.read_pal(os.path.join(GBA, "graphics/pokemon", who, "normal.pal"))
        for v in range(64):
            for u in range(64):
                c = p.getpixel((u, v))
                if c and 16 <= y - 32 + v < 112:
                    o.putpixel((x - 32 + u, y - 32 + v), tuple(pal[c]))
    return o.resize((720, 480), Image.NEAREST)


def main():
    a = sys.argv[1:]
    if "--sheet" in a:
        o = Image.new("RGB", (1450, 480), "white")
        o.paste(screen(True), (0, 0))
        o.paste(screen(False), (730, 0))
        o.save(a[a.index("--sheet") + 1])
        return 0
    p, im = os.path.join(GBA, PNG), image()
    was = Image.open(p)
    if was.size == im.size and was.tobytes() == im.tobytes() and was.getpalette()[:48] == im.getpalette()[:48]:
        print("  everything is as this makes it")
        return 0
    print("  %s hall_of_fame.png" % ("wrote" if "--write" in a else "differs:"))
    if "--write" in a:
        im.save(p, bits=4)
    return 0


if __name__ == "__main__":
    sys.exit(main())
