#!/usr/bin/env python3
"""The three letters a player can be sent or sold, drawn to what their own descriptions say (T-807).

    python3 tools/genmail.py                # report
    python3 tools/genmail.py --sheet OUT    # vanilla's above ours
    python3 tools/genmail.py --write        # graphics/mail/{retro,dream,fab}: tiles.png, map.bin, palette.pal

  RETRO MAIL  "three small DAEMONS in old grey": listing paper, its feed holes down both sides, and the three a
              player first chooses from (their own party icons) in four greys
  DREAM MAIL  "an outline left blank": night paper, a moon, and the dotted outline the holder's print is set in
  FAB MAIL    "a gold lattice print, far too fine for what it will say"
The words stay where vanilla has them (the message 24..216 x 32..112, the name from 120,120, or 120,128 on FAB). Colour 0 is clear, so
the frame round the letter is the reader's own (colours 10 and 11, tile 1: vanilla's, kept). Colours 12-15 keep their
greys. A letter is at most 256 tiles; each is drawn as one 240x160 picture and cut here.
"""
import io, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daemonslib
from daemonslib import read_pal, write_pal
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GBA = os.path.join(ROOT, "engineGba")
DIR = "graphics/mail/"
X0, Y0, X1, Y1 = 8, 8, 231, 151                          # the paper


def paper(fill):
    g = [[0] * 240 for _ in range(160)]
    for y in range(Y0, Y1 + 1):
        for x in range(X0, X1 + 1):
            corner = min(x - X0, X1 - x) + min(y - Y0, Y1 - y)
            if corner < 2:
                continue
            g[y][x] = 12 if corner == 2 or x in (X0, X1) or y in (Y0, Y1) else fill(x, y)
    return g


def icon(name):
    """a party icon's first frame in the four greys, trimmed"""
    im = Image.open(os.path.join(GBA, "graphics/pokemon/%s/icon.png" % name)).crop((0, 0, 32, 32))
    p = im.getpalette()
    out = [[0] * 32 for _ in range(32)]
    for y in range(32):
        for x in range(32):
            c = im.getpixel((x, y))
            if c:
                l = (299 * p[c * 3] + 587 * p[c * 3 + 1] + 114 * p[c * 3 + 2]) / 1000
                out[y][x] = 12 if l < 80 else 13 if l < 140 else 14 if l < 205 else 15
    return out


# ---------------------------------------------------------------- RETRO
RETRO = {1: (226, 228, 222), 2: (212, 216, 210), 3: (184, 188, 184)}


def retro():
    g = paper(lambda x, y: 3 if x in (23, 216) and y % 4 < 2 else 1 if x < 24 or x > 215 else
              (2 if (y - 24) // 16 % 2 == 0 and 24 <= y < 120 else 1))
    for y in range(16, 148, 16):                          # the feed holes
        for cx in (15, 224):
            for dy in range(-2, 3):
                for dx in range(-2, 3):
                    if abs(dx) + abs(dy) < 4:
                        g[y + dy][cx + dx] = 13 if abs(dx) + abs(dy) == 3 else 12
    for k, n in enumerate(("bulbasaur", "charmander", "squirtle")):
        ic = icon(n)
        for y in range(32):
            for x in range(32):
                if ic[y][x]:
                    g[117 + y][26 + k * 28 + x] = ic[y][x]
    for x in range(120, 212):
        g[136][x] = 3
    return g, RETRO


# ---------------------------------------------------------------- DREAM
DREAM = {1: (244, 240, 252), 2: (226, 220, 246), 3: (188, 180, 226), 4: (122, 114, 178), 5: (78, 72, 136),
         6: (250, 232, 170), 7: (150, 142, 202)}


def dream():
    def fill(x, y):
        if 24 <= y < 124:
            return 3 if y in (46, 62, 78, 94, 110) and x % 8 < 5 and 16 < x < 223 else 1
        if y in (24 - 1, 124):
            return 4
        return 5
    g = paper(fill)
    for x, y in ((40, 13), (77, 18), (112, 12), (160, 17), (192, 13), (16, 132), (64, 142), (84, 130), (180, 145)):
        g[y][x] = 6
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if g[y + b][x + a] == 5:
                g[y + b][x + a] = 7
    for y in range(9, 24):                                # the moon
        for x in range(205, 230):
            if (x - 217) ** 2 + (y - 15.5) ** 2 < 38 and (x - 213) ** 2 + (y - 14) ** 2 > 26:
                g[y][x] = 6
    for y in range(124, 139):                             # the name's own paper, a tab of the letter's
        for x in range(112 + max(0, y - 133), 225 - max(0, y - 133)):
            g[y][x] = 1 if y < 138 and 113 + max(0, y - 133) <= x < 224 - max(0, y - 133) else 4
    #  the blank outline (the icon is drawn over this corner only when a daemon holds the letter)
    for x in range(24, 56):
        for y in range(112, 144):
            d = ((x - 39.5) / 16) ** 2 + ((y - 127.5) / 16) ** 2
            if .8 < d < 1.02 and (x + y) % 4 < 2:
                g[y][x] = 3
    return g, DREAM


# ---------------------------------------------------------------- FAB
FAB = {1: (255, 250, 232), 2: (250, 240, 206), 3: (226, 190, 98), 4: (184, 138, 48), 5: (244, 222, 160)}


def fab():
    def lattice(x, y):
        a, b = (x + y) % 16, (x - y) % 16
        return a, b

    def fill(x, y):
        inner = 24 <= x <= 215 and 24 <= y <= 119
        a, b = lattice(x, y)
        if inner:                                         # under the words: the same lattice, barely there
            if x in (24, 215) or y in (24, 119):
                return 4
            if x in (26, 213) or y in (26, 117):
                return 3
            return 2 if a == 0 or b == 0 else 1
        if 112 <= x <= 224 and 126 <= y <= 146:           # the name
            return 4 if x in (112, 224) or y in (126, 146) else 1
        if a in (0, 1) or b in (0, 1):
            return 4 if a == 0 and b in (0, 1) else 3
        if a in (8, 9) and b in (8, 9):
            return 4
        return 5
    g = paper(fill)
    for y in range(Y0 + 2, Y1 - 1):
        for x in (X0 + 2, X1 - 2):
            g[y][x] = 4
    for x in range(X0 + 2, X1 - 1):
        for y in (Y0 + 2, Y1 - 2):
            g[y][x] = 4
    return g, FAB


LETTERS = {"retro": retro, "dream": dream, "fab": fab}


def cut(name, g):
    """(tiles, map of 32x20) -- tile 0 clear, tile 1 vanilla's frame"""
    v = Image.open(io.BytesIO(daemonslib.upstream(GBA, DIR + name + "/tiles.png", binary=True)))
    tiles = [tuple([0] * 64), tuple(v.getpixel((8 + x, y)) for y in range(8) for x in range(8))]
    seen = {tiles[0]: 0}
    out = []
    for ty in range(20):
        for tx in range(32):
            if tx >= 30:
                out.append(0)
                continue
            t = [[g[ty * 8 + y][tx * 8 + x] for x in range(8)] for y in range(8)]
            for f, r in ((0, t), (0x400, [q[::-1] for q in t]), (0x800, t[::-1]), (0xC00, [q[::-1] for q in t[::-1]])):
                k = tuple(c for q in r for c in q)
                if k in seen:
                    out.append(seen[k] | f)
                    break
            else:
                k = tuple(c for q in t for c in q)
                seen[k] = len(tiles)
                tiles.append(k)
                out.append(seen[k])
    assert len(tiles) <= 256, (name, len(tiles))
    return tiles, struct.pack("<640H", *out)


def made(name):
    g, cols = LETTERS[name]()
    tiles, m = cut(name, g)
    pal = [tuple(map(int, l.split())) for l in daemonslib.upstream(GBA, DIR + name + "/palette.pal", binary=True).decode()
           .replace("\r", "").split("\n")[3:19]]
    pal = [cols.get(i, c) for i, c in enumerate(pal)]
    im = Image.new("P", (128, (len(tiles) + 15) // 16 * 8))
    im.putpalette([c for rgb in pal for c in rgb] + [0] * 720)
    for n, t in enumerate(tiles):
        for k, c in enumerate(t):
            im.putpixel((n % 16 * 8 + k % 8, n // 16 * 8 + k // 8), c)
    return im, m, pal, g, len(tiles)


def shot(im, m, pal):
    w = im.width // 8
    t = struct.unpack("<%dH" % (len(m) // 2), m)
    o = Image.new("RGB", (240, 160))

    def px(v, x, y):
        n = v & 0x3FF
        sx, sy = (7 - x if v & 0x400 else x), (7 - y if v & 0x800 else y)
        return im.getpixel((n % w * 8 + sx, n // w * 8 + sy))
    for y in range(160):
        for x in range(240):
            c = px(t[y // 8 * 32 + x // 8], x % 8, y % 8) or px(1, x % 8, y % 8)
            o.putpixel((x, y), pal[c])
    return o.resize((480, 320), Image.NEAREST)


def main():
    a, n = sys.argv[1:], 0
    up = lambda p: daemonslib.upstream(GBA, DIR + p, binary=True)
    if "--sheet" in a:
        o = Image.new("RGB", (488 * 3, 656), (236, 234, 226))
        for k, name in enumerate(LETTERS):
            im, m, pal, g, c = made(name)
            vp = [tuple(map(int, l.split())) for l in up(name + "/palette.pal").decode().replace("\r", "").split("\n")[3:19]]
            o.paste(shot(Image.open(io.BytesIO(up(name + "/tiles.png"))), up(name + "/map.bin"), vp), (k * 488 + 4, 4))
            o.paste(shot(im, m, pal), (k * 488 + 4, 332))
            print("  %s: %d tiles" % (name, c))
        o.save(a[a.index("--sheet") + 1])
        return 0
    w = "--write" in a
    for name in LETTERS:
        im, m, pal, g, c = made(name)
        d = os.path.join(GBA, DIR, name)
        was = Image.open(os.path.join(d, "tiles.png"))
        if (was.size != im.size or was.tobytes() != im.tobytes() or open(os.path.join(d, "map.bin"), "rb").read() != m
                or read_pal(os.path.join(d, "palette.pal")) != pal):
            n += 1
            print("  %s %s" % ("wrote" if w else "differs:", name))
            if w:
                im.save(os.path.join(d, "tiles.png"), bits=4)
                open(os.path.join(d, "map.bin"), "wb").write(m)
                write_pal(os.path.join(d, "palette.pal"), pal)
    if not n:
        print("  everything is as this makes it")
    return 0


if __name__ == "__main__":
    sys.exit(main())
