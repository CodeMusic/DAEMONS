#!/usr/bin/env python3
"""The machine in the trade scene (T-808): a PORT, where vanilla drew a Game Boy Advance with its name on it.

    python3 tools/gentrade.py                # report
    python3 tools/gentrade.py --sheet OUT    # vanilla's beside ours, in the scene's own tilemap
    python3 tools/gentrade.py --write        # graphics/trade/gba.png and gba_affine.png (the close-up that zooms)

Drawn only inside vanilla's silhouette, so every tile the maps name still holds what it did: the socket at the top where
the cable goes in, and the screen at 32..79 x 12..43, which the scene's light is laid over. The palettes are kept.
"""
import io, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daemonslib
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GBA = os.path.join(ROOT, "engineGba")
DIR = "graphics/trade/"
W, H = 112, 61                                            # the machine's corner of the sheet
SX0, SY0, SX1, SY1 = 32, 12, 80, 44                       # its screen
NOTE = ["..##", "..#.", "..#.", "###.", "###."]


def van(name):
    im = Image.open(io.BytesIO(daemonslib.upstream(GBA, DIR + name, binary=True)))
    im.load()
    return im


def machine():
    g = [[0] * W for _ in range(H)]

    def rect(x0, y0, x1, y1, v, r=0):
        for y in range(y0, y1):
            for x in range(x0, x1):
                cx, cy = min(x - x0, x1 - 1 - x), min(y - y0, y1 - 1 - y)
                if cx + cy >= r:
                    g[y][x] = v
    rect(34, 0, 78, 8, 8, 2)                              # the socket housing
    rect(36, 1, 76, 8, 10)
    rect(38, 2, 74, 4, 11)
    rect(24, 48, 88, 59, 8, 5)                            # the keyboard's shelf
    rect(26, 49, 86, 57, 10, 4)
    rect(8, 5, 104, 51, 8, 5)                             # the cabinet
    rect(9, 6, 103, 50, 9, 5)
    for x in range(14, 98):
        g[6][x] = 1
        g[49][x] = 11
        g[48][x] = 10
    for y in range(11, 46):
        g[y][9] = 1
        g[y][102] = 11
    rect(SX0 - 5, SY0 - 4, SX1 + 5, SY1 + 4, 8, 3)        # the bezel
    rect(SX0 - 4, SY0 - 3, SX1 + 4, SY1 + 3, 7, 3)
    rect(SX0 - 1, SY0 - 1, SX1 + 1, SY1 + 1, 8)
    rect(SX0, SY0, SX1, SY1, 5)
    for y in (17, 20, 23, 26, 29):                        # the grille: a staff
        for x in range(13, 24):
            g[y][x] = 6
    for nx, ny in ((14, 22), (19, 17)):
        for y, r in enumerate(NOTE):
            for x, c in enumerate(r):
                if c == "#":
                    g[ny + y][nx + x] = 8
    rect(13, 37, 24, 40, 6)                               # a slot
    rect(14, 38, 23, 39, 8)
    for k, row in enumerate(("101", "010", "110", "011", "100")):        # the status lights
        for m, b in enumerate(row):
            x, y = 89 + m * 4, 16 + k * 5
            rect(x, y, x + 3, y + 3, 6)
            g[y + 1][x + 1] = 15 if b == "1" else 12
            if b == "1":
                g[y][x + 1] = g[y + 1][x] = 15
    for k, (x0, n) in enumerate(((29, 14), (31, 13))):    # the keys
        for m in range(n):
            rect(x0 + m * 4, 51 + k * 3, x0 + m * 4 + 3, 53 + k * 3, 1)
            for x in range(3):
                g[52 + k * 3][x0 + m * 4 + x] = 6
    return g


def made():
    a, f = van("gba.png"), van("gba_affine.png")
    m = machine()
    out = 0
    for y in range(H):
        for x in range(W):
            v = m[y][x]
            if v and not a.getpixel((x, y)):
                v, out = 0, out + 1
            a.putpixel((x, y), v)          # the same colours, at 32 and up, on the affine sheet
            f.putpixel((x, y), 32 + v)
    return {"gba.png": a, "gba_affine.png": f}, out


def main():
    args, n = sys.argv[1:], 0
    new, clipped = made()
    if "--sheet" in args:
        o = Image.new("RGB", (2 * 520, 520), (0, 0, 0))
        mp = struct.unpack("<2048H", daemonslib.upstream(GBA, DIR + "gba_map_cable.bin", binary=True))
        for k, im in enumerate((van("gba.png"), new["gba.png"])):
            pal = van("gba.png").getpalette()
            s = Image.new("RGB", (256, 512))
            for i, v in enumerate(mp):
                t = v & 0x3FF
                for y in range(8):
                    for x in range(8):
                        sx, sy = (7 - x if v & 0x400 else x), (7 - y if v & 0x800 else y)
                        if t // 16 * 8 + sy < im.height:
                            c = im.getpixel((t % 16 * 8 + sx, t // 16 * 8 + sy))
                            s.putpixel((i % 32 * 8 + x, i // 32 * 8 + y), tuple(pal[c * 3:c * 3 + 3]))
            o.paste(s, (k * 520, 0))
            o.paste(im.crop((0, 0, 128, 64)).convert("RGB").resize((256, 128), Image.NEAREST), (k * 520 + 260, 0))
            fa = (van("gba_affine.png"), new["gba_affine.png"])[k]
            o.paste(fa.convert("RGB").resize((256, 160), Image.NEAREST), (k * 520 + 260, 160))
        o.save(args[args.index("--sheet") + 1])
        print("  %d pixels fell outside vanilla's silhouette" % clipped)
        return 0
    for name, im in new.items():
        p = os.path.join(GBA, DIR, name)
        if Image.open(p).tobytes() != im.tobytes():
            n += 1
            print("  %s %s" % ("wrote" if "--write" in args else "differs:", name))
            if "--write" in args:
                im.save(p)
    if not n:
        print("  everything is as this makes it")
    return 0


if __name__ == "__main__":
    sys.exit(main())
