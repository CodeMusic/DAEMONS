#!/usr/bin/env python3
"""The two pictures SLATE's museum shows when a CORE's case is read (T-806): the cores, not vanilla's skeletons.

    python3 tools/gencores.py                # report
    python3 tools/gencores.py --sheet OUT    # vanilla's beside ours
    python3 tools/gencores.py --write

Each is what its item icon draws (T-525), large, still half in the DEADSTACK slab it came out of:
  aerodactyl_fossil.png  HELIX CORE  a platter whose one groove winds in to a dark hub
  kabutops_fossil.png    DRUM CORE   a steel drum, capped and sealed, under eight heads all cut from one drawing
Nothing is written on either: the card says what it says (4.32).
"""
import io, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daemonslib
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GBA = os.path.join(ROOT, "engineGba")
DIR = "graphics/script_menu/"
#  0 clear; 1 ink; 2-6 the slab, light to dark; 7-11 steel, light to dark; 12-13 tarnished gold; 14 the hub's dark; 15 seal
PAL = [(112, 168, 160), (32, 34, 46), (190, 182, 160), (160, 152, 132), (130, 122, 106), (100, 94, 84), (72, 68, 64),
       (240, 244, 248), (200, 208, 220), (154, 164, 182), (112, 122, 144), (76, 84, 108), (222, 184, 88), (150, 116, 56),
       (20, 18, 28), (172, 74, 62)]


def slab():
    """a rough-edged block of rock, lit from the upper left"""
    g = [[0] * 64 for _ in range(64)]

    def edge(a):
        return 29 + 1.6 * math.sin(3 * a + 1) + 1.1 * math.sin(7 * a) + .7 * math.sin(13 * a + 2)

    def inside(x, y):
        dx, dy = x - 31.5, y - 31.5
        r = (abs(dx) ** 3.4 + abs(dy) ** 3.4) ** (1 / 3.4)
        return r < edge(math.atan2(dy, dx))
    for y in range(64):
        for x in range(64):
            if not inside(x, y):
                continue
            if not all(inside(x + a, y + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                g[y][x] = 1
            elif not inside(x - 3, y - 3):
                g[y][x] = 2
            elif not inside(x + 3, y + 3):
                g[y][x] = 5
            else:
                n = math.sin(x * .31 + y * .17) + math.sin(y * .43 - x * .11) + math.sin((x + y) * .23 + 2)
                g[y][x] = 3 if n > 1.2 else 5 if n < -1.5 else 4
    for x, y, n in ((6, 13, 6), (50, 50, 7), (12, 54, 5), (54, 12, 4)):      # cracks
        for k in range(n):
            if g[y + k // 2][x + k] > 1:
                g[y + k // 2][x + k] = 6
    return g


def helix():
    g = slab()
    R = 23
    for y in range(64):
        for x in range(64):
            dx, dy = x - 31.5, y - 31.5
            r, a = math.hypot(dx, dy), math.atan2(dy, dx)
            if r > R + 1.8:
                continue
            if r > R:
                g[y][x] = 6 if dx + dy < 0 else 2                             # the bed it lies in
            elif r > R - 1.2:
                g[y][x] = 1
            elif r < 4.6:
                g[y][x] = 14
            elif r < 7:
                g[y][x] = 12 if dx + dy < 0 else 13
            else:
                shine = math.cos(a + 2.36) * math.cos(a + 2.36)
                turn = ((r - 7) / 4.0 - a / (2 * math.pi)) % 1                # one groove, all the way in
                base = 8 if shine > .86 else 9 if shine > .35 else 10
                g[y][x] = 11 if turn < .3 else 7 if turn < .45 and base == 8 else base
    #  the rock still over its lower right edge
    for y in range(64):
        for x in range(64):
            e = x + y - 89 - 1.5 * math.sin((x - y) * .5)
            if e > 0 and g[y][x] and math.hypot(x - 31.5, y - 31.5) < R + 1.8:
                g[y][x] = 6 if e < 1.5 else 2 if e < 3 else 4
    return g


def drum():
    g = slab()
    x0, x1, yc, half = 9, 55, 37, 13
    for y in range(64):
        for x in range(64):
            dy = (y - yc) / half
            if abs(dy) > 1.0:
                if abs(dy) < 1.14 and x0 < x < x1:
                    g[y][x] = 6
                continue
            bulge = 5 * math.sqrt(1 - dy * dy)
            if not x0 - 0 <= x <= x1 + bulge * .0 or x < x0 + 5 - bulge or x > x1 - 5 + bulge:
                continue
            if abs(dy) > .93:
                g[y][x] = 1
                continue
            s = 7 if -.62 < dy < -.42 else 8 if -.8 < dy < -.1 else 9 if dy < .35 else 10 if dy < .7 else 11
            if x < x0 + 10 or x > x1 - 10:                                    # the caps
                s = {7: 7, 8: 12, 9: 12, 10: 13, 11: 13}[s]
            if x in (x0 + 10, x1 - 10) or x < x0 + 6 - bulge or x > x1 - 6 + bulge:
                s = 1
            if 30 <= x <= 33:                                                 # the seal
                s = 15 if abs(dy) < .9 else 1
            g[y][x] = s
    #  eight heads in a row over it, all one drawing
    HEAD = ["1111", "1891", "18b1", "1991", ".11.", ".11."]
    for n in range(8):
        for y, r in enumerate(HEAD):
            for x, c in enumerate(r):
                if c != ".":
                    g[17 + y][10 + n * 5 + n // 4 + x + 1] = int(c, 16)
    for x in range(8, 56):
        g[15][x], g[16][x] = 10, 1
        g[14][x] = 8
        g[13][x] = 1
    return g


FILES = {"aerodactyl_fossil": helix, "kabutops_fossil": drum}


def image(g):
    im = Image.new("P", (64, 64))
    im.putpalette([c for rgb in PAL for c in rgb] + [0] * 720)
    for y in range(64):
        for x in range(64):
            im.putpixel((x, y), g[y][x])
    return im


def main():
    a, n = sys.argv[1:], 0
    if "--sheet" in a:
        o = Image.new("RGB", (4 * 264, 264), PAL[0])
        for k, (name, f) in enumerate(FILES.items()):
            v = Image.open(io.BytesIO(daemonslib.upstream(GBA, DIR + name + ".png", binary=True)))
            for m, im in enumerate((v, image(f()))):
                p = list(im.getpalette())
                p[:3] = PAL[0]
                im.putpalette(p)
                o.paste(im.convert("RGB").resize((256, 256), Image.NEAREST), ((k * 2 + m) * 264 + 4, 4))
        o.save(a[a.index("--sheet") + 1])
        return 0
    for name, f in FILES.items():
        p, im = os.path.join(GBA, DIR, name + ".png"), image(f())
        pal = os.path.join(GBA, DIR, name + ".pal")
        was = Image.open(p)
        if was.tobytes() != im.tobytes() or was.getpalette()[:48] != im.getpalette()[:48]:
            n += 1
            print("  %s %s.png" % ("wrote" if "--write" in a else "differs:", name))
            if "--write" in a:
                im.save(p, bits=4)
        if os.path.exists(pal) and daemonslib.read_pal(pal) != PAL:
            n += 1
            print("  %s %s.pal" % ("wrote" if "--write" in a else "differs:", name))
            if "--write" in a:
                daemonslib.write_pal(pal, PAL)
    if not n:
        print("  everything is as this makes it")
    return 0


if __name__ == "__main__":
    sys.exit(main())
