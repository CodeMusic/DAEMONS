#!/usr/bin/env python3
"""The link rooms, T-449's field art that was still vanilla's beside DOLDRUM CAVE (gbadoldrum.py).

    python3 tools/gbalinkrooms.py                # report: which of the files are not what this makes
    python3 tools/gbalinkrooms.py --sheet OUT    # the rooms, vanilla beside this
    python3 tools/gbalinkrooms.py --write        # into the engine

THE LINK ROOMS (secondary/cable_club: the trade room, the record corner, the two colosseums). Nothing moves a block, a
palette row or a collision. The court's centre was a Poke Ball in chalk: it is two rings of one size that overlap, and
the halfway line stops where they meet. The stands' perforated wall carries a staff. The screens show bits. Rows 7, 8
and 12 are paper and ink: the colosseum parchment, the record corner sage, the trade room lavender.
The gyms' old flowers and barrier (celadon_gym, vermilion_gym) are vanilla's still, and no map draws them.
Every look starts from UPSTREAM's file, so a second --write is a no-op.
"""
import io, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daemonslib
from daemonslib import read_pal, write_pal
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GBA = os.path.join(ROOT, "engineGba")
SEC = "data/tilesets/secondary/"
ROOMS = ["BattleColosseum_2P", "RecordCorner", "TradeCenter"]


def van(rel):
    im = Image.open(io.BytesIO(daemonslib.upstream(GBA, rel, binary=True)))
    im.load()
    return im


def now(rel):
    im = Image.open(os.path.join(GBA, rel))
    im.load()
    return im


def tile_get(im, t):
    w = im.width // 8
    return [[im.getpixel((t % w * 8 + x, t // w * 8 + y)) for x in range(8)] for y in range(8)]


def tile_put(im, t, g):
    w = im.width // 8
    for y in range(8):
        for x in range(8):
            im.putpixel((t % w * 8 + x, t // w * 8 + y), g[y][x])


# ---------------------------------------------------------------- the link rooms
RAD, OFF = 9.5, 6.0                                     # the two rings: their radius, each centre's distance from the middle
CUSP = math.sqrt(RAD * RAD - OFF * OFF)
#  the court's quarter (the other three are flips of it): tile -> the (x, y) of its corner from the court's centre
COURT = {117: (-8, -24), 102: (-16, -16), 103: (-8, -16), 118: (-16, -8), 119: (-8, -8)}
BITS = ["###..#..", "#.#.##..", "#.#..#..", "#.#..#..", "###.###."]      # a 0 and a 1


def court(g, ox, oy):
    for y in range(8):
        for x in range(8):
            dx, dy = ox + x + 0.5, oy + y + 0.5
            ring = min(abs(math.hypot(dx - s * OFF, dy) - RAD) for s in (1, -1))
            line = abs(dx) < 1 and abs(dy) > CUSP
            g[y][x] = 7 if ring < 0.75 or line else 5


def rooms_tiles():
    rel = SEC + "cable_club/tiles.png"
    im = van(rel)
    for t, (ox, oy) in COURT.items():
        g = tile_get(im, t)
        court(g, ox, oy)
        tile_put(im, t, g)
    #  the perforated wall: its holes filled, then five staff lines two pixels apart
    for t, ys in ((35, (1, 3, 5, 7)), (36, (1, 3, 5, 7)), (51, (1,)), (52, (1,)), (37, ()), (38, ())):
        g = tile_get(im, t)
        for y in range(8):
            for x in range(8):
                if g[y][x] in (4, 6) and {g[y][(x + 1) % 8], g[y][(x - 1) % 8]} <= {3, 2}:
                    g[y][x] = 3
                if y in ys and g[y][x] == 3:
                    g[y][x] = 4
        tile_put(im, t, g)
    #  the screens: the checker a dark field, one bit a tile, on the tiles that are all screen
    for t, bit in ((24, 0), (40, None), (23, None), (55, None), (39, None), (56, None), (8, None), (25, None), (41, None)):
        g = tile_get(im, t)
        for y in range(8):
            for x in range(8):
                if g[y][x] == 14:
                    g[y][x] = 15
                if bit is not None and 2 <= y < 7 and BITS[y - 2][x] == "#" and g[y][x] == 15:
                    g[y][x] = 14
        tile_put(im, t, g)
    return rel, im


PALS = {7: {1: (48, 52, 84), 2: (250, 242, 214), 3: (236, 222, 186), 4: (196, 174, 132), 5: (152, 168, 180),
            6: (118, 134, 152), 7: (255, 252, 236), 8: (222, 228, 226), 9: (150, 108, 44), 10: (214, 164, 72),
            11: (58, 66, 106), 12: (88, 98, 142), 13: (122, 134, 180), 14: (142, 240, 196), 15: (46, 118, 116)},
        8: {1: (48, 52, 84), 2: (244, 246, 226), 3: (222, 230, 204), 4: (168, 184, 152), 5: (176, 158, 186),
            6: (140, 120, 156), 9: (150, 108, 44), 10: (214, 164, 72), 11: (72, 96, 84), 12: (104, 132, 114),
            13: (142, 170, 148), 14: (142, 240, 196), 15: (46, 118, 116)},
        12: {1: (48, 52, 84), 2: (234, 228, 250), 3: (212, 204, 238), 4: (164, 154, 206), 5: (134, 136, 178),
             6: (104, 106, 150), 9: (150, 108, 44), 10: (214, 164, 72), 11: (84, 74, 128), 12: (116, 106, 164),
             13: (152, 142, 200), 14: (142, 240, 196), 15: (46, 118, 116)}}


def everything():
    return [rooms_tiles()]


def pals():
    for r, ch in PALS.items():
        p = os.path.join(GBA, SEC + "cable_club/palettes/%02d.pal" % r)
        old = read_pal(p)
        yield p, old, [ch.get(i, c) for i, c in enumerate(old)]


def sheet(out):
    argv, sys.argv = sys.argv, sys.argv[:1]
    import gbacaves as C
    sys.argv = argv
    c = C.Cave("cable_club")
    new = C.tiles_of(rooms_tiles()[1])
    pp = [list(p) for p in c.pals]
    for r, ch in PALS.items():
        for i, v in ch.items():
            pp[r][i] = v
    import subprocess
    vp = [list(p) for p in c.pals]
    for r in PALS:
        lines = subprocess.check_output(["git", "-C", GBA, "show", "upstream/master:%scable_club/palettes/%02d.pal"
                                         % (SEC, r)], text=True).split("\n")[3:19]
        vp[r] = [tuple(map(int, l.split())) for l in lines]
    f, rows = C.font(14), []
    big = lambda im: im.resize((im.width * 3, im.height * 3), Image.NEAREST)
    for m in ROOMS:
        rows.append(C._row([C._label(big(C.render(c, m, tiles=c.van, pals=vp)), m + ": vanilla's", f),
                            C._label(big(C.render(c, m, tiles=new, pals=pp)), "ours (DRAFT)", f)]))
    C._col(rows).save(out)
    print("  wrote", out)


def main():
    a = sys.argv[1:]
    if "--sheet" in a:
        sheet(a[a.index("--sheet") + 1])
        return 0
    n = 0
    for rel, im in everything():
        if now(rel).tobytes() != im.tobytes():
            n += 1
            print("  %s %s" % ("wrote" if "--write" in a else "differs:", rel))
            if "--write" in a:
                im.save(os.path.join(GBA, rel), bits=4)
    for p, old, new in pals():
        if old != new:
            n += 1
            print("  %s %s" % ("wrote" if "--write" in a else "differs:", os.path.relpath(p, GBA)))
            if "--write" in a:
                write_pal(p, new)
    if not n:
        print("  everything is as this makes it")
    return 0


if __name__ == "__main__":
    sys.exit(main())
