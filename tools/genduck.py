#!/usr/bin/env python3
"""SUBSTITUTE's doll (T-812): the rubber duck a programmer explains a bug to when nobody else is there, not vanilla's.

    python3 tools/genduck.py                # report
    python3 tools/genduck.py --sheet OUT    # vanilla's above ours
    python3 tools/genduck.py --write

graphics/battle_anims/sprites/: substitute.png (the foe's side), substitute_back.png (the player's), and monster_doll.png
(the same, small, as the move makes it). One palette for the three.
"""
import io, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if not os.path.isdir(os.path.join(ROOT, "tools")):
    ROOT = os.path.expanduser("~/Projects/DAEMONS")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import daemonslib
from PIL import Image

GBA = os.path.join(ROOT, "engineGba")
DIR = "graphics/battle_anims/sprites/"
#  0 clear, 1 white, 2-6 the rubber, light to dark, 7 outline, 8-10 the bill, light to dark, 15 the eye
PAL = [(148, 238, 197), (255, 255, 255), (255, 246, 148), (255, 222, 74), (246, 189, 41), (213, 148, 24), (164, 106, 16),
       (90, 57, 16), (255, 156, 82), (238, 106, 41), (180, 65, 24)] + [(0, 0, 0)] * 4 + [(24, 24, 32)]


def ell(g, cx, cy, rx, ry, ramp, tilt=0.0, light=(-.5, -.75)):
    """a lit ellipse"""
    for y in range(64):
        for x in range(64):
            u, v = x - cx, y - cy
            u, v = u * math.cos(tilt) + v * math.sin(tilt), v * math.cos(tilt) - u * math.sin(tilt)
            u, v = u / rx, v / ry
            if u * u + v * v <= 1:
                z = math.sqrt(max(0, 1 - u * u - v * v))
                l = u * light[0] + v * light[1] + z * .45
                g[y][x] = ramp[min(len(ramp) - 1, max(0, int((.95 - l) * len(ramp) / 1.75)))]


def outline(g, ink=7):
    o = [r[:] for r in g]
    for y in range(1, 63):
        for x in range(1, 63):
            if not g[y][x] and any(g[y + b][x + a] for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                o[y][x] = ink
    return o


RUBBER, BILL = [2, 3, 3, 4, 5], [8, 9, 9, 10]


def crease(g, pts, c=6):
    for x, y in pts:
        if g[y][x]:
            g[y][x] = c


def duck(back):
    """facing left; the back view is turned away to the right"""
    g = [[0] * 64 for _ in range(64)]
    for k in range(7):                                                        # the tail, kicked up
        for x in range(43, 51 - abs(k - 2)):
            g[31 + k][x] = 4 if k < 4 else 5
    ell(g, 34, 38, 14, 9.6, RUBBER)
    for y in range(64):
        for x in range(64):
            if y > 46:
                g[y][x] = 0                                                   # it sits flat
    if not back:
        ell(g, 17.5, 27.5, 5, 2.6, BILL)
    ell(g, 26, 25, 8.6, 8.4, RUBBER)
    if back:
        #  from behind: the bill's tip past the far cheek, no eye
        ell(g, 17.2, 27.5, 2.4, 2, BILL)
        g = outline(g)
        crease(g, [(x, 33) for x in range(22, 31)] + [(21, 32), (31, 32)], 5)
        crease(g, [(34, 35), (35, 34), (36, 34), (37, 34), (38, 35), (34, 36), (34, 37), (35, 38), (40, 37), (39, 36)], 6)
        return [r[::-1] for r in g]
    g = outline(g)
    for x in range(13, 21):                                                   # the bill's parting, a small smile
        if g[28][x] in BILL:
            g[28][x] = 10
    crease(g, [(20, 29), (21, 29)], 7)
    for x, y in ((21, 22), (22, 22), (21, 23), (22, 23), (21, 24), (22, 24)):
        g[y][x] = 15
    g[22][21] = 1
    crease(g, [(x, 33) for x in range(22, 31)] + [(31, 32)], 5)                # the neck
    wing = [(30, 36), (30, 37), (31, 38), (32, 39), (33, 40), (34, 41), (35, 41), (36, 41), (37, 41), (38, 40), (39, 40),
            (40, 39), (41, 38), (42, 37), (41, 36)]
    crease(g, wing, 6)
    for x, y in ((29, 19), (30, 20), (28, 19), (36, 32), (37, 32)):
        if g[y][x]:
            g[y][x] = 1 if y < 25 else 2
    return g


def image(g, box=(0, 0, 64, 64)):
    im = Image.new("P", (64, 64))
    im.putpalette([c for rgb in PAL for c in rgb] + [0] * 720)
    for y in range(64):
        for x in range(64):
            im.putpixel((x, y), g[y][x])
    return im.crop(box)


def files():
    f = duck(False)
    small = [[0] * 64 for _ in range(64)]                                     # 40 wide into 32: narrowed, the bill kept
    xs = [x for x in range(11, 52)]
    for y in range(64):
        for n in range(32):
            small[y][n] = f[y][11 + n * 40 // 31]
    return {"substitute": image(f), "substitute_back": image(duck(True)), "monster_doll": image(small, (0, 16, 32, 48))}


def main():
    a, n = sys.argv[1:], 0
    if "--sheet" in a:
        o = Image.new("RGB", (900, 530), PAL[0])
        for k, (name, im) in enumerate(files().items()):
            v = Image.open(io.BytesIO(daemonslib.upstream(GBA, DIR + name + ".png", binary=True)))
            for m, i in enumerate((v, im)):
                o.paste(i.convert("RGB").resize((i.width * 4, i.height * 4), Image.NEAREST), (k * 290 + 10, m * 265 + 5))
        o.save(a[a.index("--sheet") + 1])
        return 0
    for name, im in files().items():
        p = os.path.join(GBA, DIR, name + ".png")
        was = Image.open(p)
        if was.tobytes() != im.tobytes() or was.getpalette()[:48] != im.getpalette()[:48]:
            n += 1
            print("  %s %s.png" % ("wrote" if "--write" in a else "differs:", name))
            if "--write" in a:
                im.save(p, bits=4)
    if not n:
        print("  everything is as this makes it")
    return 0


if __name__ == "__main__":
    sys.exit(main())
