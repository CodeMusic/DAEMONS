#!/usr/bin/env python3
"""The wireless games' daemons (T-811), each made from its own front picture, so a redraw of one carries here.

    python3 tools/genwireless.py                # report
    python3 tools/genwireless.py --sheet OUT    # vanilla's above ours
    python3 tools/genwireless.py --write

  dodrio_berry_picking/dodrio.png  TRIPLECORE at the tree: three geese, and the one whose side is pressed reaches up.
                                   Frames: waiting, right, middle, left, missed (all three ducked), all three up.
  pokemon_jump/venusaur.png, .bin  two ROVERBYTES turning the rope, their heads level, down and up with it.
"""
import io, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daemonslib
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GBA = os.path.join(ROOT, "engineGba")
DB, PJ = "graphics/dodrio_berry_picking/", "graphics/pokemon_jump/"
CLEAR = (238, 255, 238)
#  each goose: the columns its head is in, and its neck's middle
GEESE = [(5, 24, 12), (24, 43, 32), (43, 64, 50)]


def path(p):
    return os.path.join(GBA, p)


def front(who):
    im = Image.open(path("graphics/pokemon/%s/front.png" % who))
    return [[im.getpixel((x, y)) for x in range(64)] for y in range(64)]


def pal(who, which="normal"):
    return [CLEAR] + [tuple(c) for c in daemonslib.read_pal(path("graphics/pokemon/%s/%s.pal" % (who, which)))][1:16]


def reach(g, goose, mirror):
    x0, x1, mid = GEESE[goose]
    head = [[g[y][x] if x0 <= x < x1 else 0 for x in range(64)] for y in range(64)]
    for y in range(22):
        for x in range(x0, x1):
            g[y][x] = 0
    for y in range(2, 22):                                  # the neck, then the head tipped back over it
        src = 7 + 11 - (y - 2) if y < 14 else 21
        for x in range(64):
            c = head[src][2 * mid - x if mirror else x] if 0 <= 2 * mid - x < 64 or not mirror else 0
            if c:
                g[y][x] = c


def duck(g):
    head = [r[:] for r in g]
    for y in range(22):
        g[y] = [0] * 64
    for y in range(7, 20):
        for x in range(64):
            if head[y][x]:
                g[y + 14][x] = head[y][x]
    for y in range(20, 21 + 1):
        g[y][:] = [0 if not any(head[y - 14][x - 1:x + 2]) else g[y][x] for x in range(64)]


def geese():
    im = Image.new("P", (64, 384))
    im.putpalette([c for rgb in pal("dodrio") for c in rgb] + [0] * 720)
    for f in range(6):
        g = front("dodrio")
        if f in (1, 5):
            reach(g, 2, False)
        if f in (2, 5):
            reach(g, 1, False)
        if f in (3, 5):
            reach(g, 0, True)
        if f == 4:
            duck(g)
        for y in range(64):
            for x in range(64):
                im.putpixel((x, f * 64 + y), g[y][x])
    return im


def rover(state):
    """0 level, 1 its head down, 2 up"""
    g, neck = front("venusaur"), 36
    if state == 1:
        return [[0] * 64] * 2 + g[:neck] + g[neck + 2:]
    if state == 2:
        return g[2:neck] + [g[neck]] * 2 + g[neck:]
    return g


def rope():
    """the tiles and the 32x64 map: one ROVERBYTE on each side, three times down the map (pokemon_jump.c)"""
    tiles, m = [((0,) * 8,) * 8], [3 << 12] * 2048
    for s in range(3):
        g = rover(s)
        for ty in range(8):
            for tx in range(8):
                t = tuple(tuple(g[ty * 8 + y][tx * 8:tx * 8 + 8]) for y in range(8))
                if t not in tiles:
                    tiles.append(t)
                n, row = tiles.index(t), (10 + ty + s * 20) * 32
                if n and 24 + tx < 30:
                    m[row + 24 + tx] = n | 3 << 12
                if n and 5 - tx >= 0:
                    m[row + 5 - tx] = n | 1 << 10 | 3 << 12
    assert len(tiles) <= 128, len(tiles)
    im = Image.new("P", (64, 128))
    im.putpalette([c for rgb in pal("venusaur") for c in rgb] + [0] * 720)
    for n, t in enumerate(tiles):
        for y in range(8):
            for x in range(8):
                im.putpixel((n % 8 * 8 + x, n // 8 * 8 + y), t[y][x])
    return im, struct.pack("<2048H", *m)


def scene(im, raw, theirs):
    rgb, o = im.convert("RGB"), Image.new("RGB", (240, 160), (168, 216, 136))
    bg = im.convert("P").getpalette()[:3]
    for y in range(20):
        for x in range(30):
            e = struct.unpack_from("<H", raw, (y * 32 + x) * 2)[0]
            n = e & 1023
            t = im.crop((n % 8 * 8, n // 8 * 8, n % 8 * 8 + 8, n // 8 * 8 + 8))
            t = t.transpose(0) if e & 1024 else t
            t = t.transpose(1) if e & 2048 else t
            p = im.getpalette()
            for j in range(8):
                for i in range(8):
                    c = t.getpixel((i, j))
                    if c:
                        o.putpixel((x * 8 + i, y * 8 + j), tuple(p[c * 3:c * 3 + 3]))
    return o


def main():
    a, w, n = sys.argv[1:], "--write" in sys.argv, 0
    gs, (rp, raw) = geese(), rope()
    if "--sheet" in a:
        up = lambda p: daemonslib.upstream(GBA, p, binary=True)
        o = Image.new("RGB", (1168, 500), "white")
        for k, (g, v, b) in enumerate(((Image.open(io.BytesIO(up(DB + "dodrio.png"))), Image.open(io.BytesIO(up(PJ + "venusaur.png"))), up(PJ + "venusaur.bin")), (gs, rp, raw))):
            for f in range(6):
                o.paste(g.convert("RGB").crop((0, f * 64, 64, f * 64 + 64)).resize((128, 128), Image.NEAREST), (f * 132, k * 255))
            o.paste(scene(v, b, k == 0).resize((360, 240), Image.NEAREST), (800, k * 255))
        o.save(a[a.index("--sheet") + 1])
        return 0
    for p, im in ((DB + "dodrio.png", gs), (PJ + "venusaur.png", rp)):
        was = Image.open(path(p))
        if was.size != im.size or was.tobytes() != im.tobytes() or was.getpalette()[:48] != im.getpalette()[:48]:
            n += 1
            print("  %s %s" % ("wrote" if w else "differs:", p))
            if w:
                im.save(path(p), bits=4)
    for p, c in ((DB + "shiny.pal", pal("dodrio", "shiny")), (PJ + "venusaur.pal", pal("venusaur"))):
        if [tuple(x) for x in daemonslib.read_pal(path(p))] != c:
            n += 1
            print("  %s %s" % ("wrote" if w else "differs:", p))
            if w:
                daemonslib.write_pal(path(p), c)
    if open(path(PJ + "venusaur.bin"), "rb").read() != raw:
        n += 1
        print("  %s %svenusaur.bin" % ("wrote" if w else "differs:", PJ))
        if w:
            open(path(PJ + "venusaur.bin"), "wb").write(raw)
    if not n:
        print("  everything is as this makes it")
    return 0


if __name__ == "__main__":
    sys.exit(main())
