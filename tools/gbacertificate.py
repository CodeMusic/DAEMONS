#!/usr/bin/env python3
"""T-775: the INDEX's certificate in our own art -- no Poke Ball, none of vanilla's creatures.

    python3 tools/gbacertificate.py                        # report: tiles, colours, whether the engine holds this
    python3 tools/gbacertificate.py --draft DIR            # the two pages of every direction, as PNGs (1x)
    python3 tools/gbacertificate.py --write                # graphics/diploma/ in the engine (PICK below, DRAFT)

src/diploma.c shows one 64x32 map of two pages: the GAMUT INDEX's at scroll 0, the GLOBAL INDEX's at 256. Both are
written here from nothing: no file of vanilla's is read. Three directions were drawn:

    score    the region map's paper and ink (T-449): a staff round the page with the seventeen types' noteheads on it,
             OPEN on the GAMUT page and FILLED, each in its type's colour, on the GLOBAL one -- open and filled as the
             map's own places are before and after they are found. Invariant 5: the one colour is the types'.
    pair     score, with two of our daemons in watermark behind the words, where vanilla's stood.
    record   a machine's printout: sprocket holes, banded paper, a line of bits; the GLOBAL page's bands take the
             seventeen types' colours.
"""
import os, struct, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GBA = os.environ.get("DAEMONS_GBA") or os.path.join(ROOT, "engineGba")
OUT = os.path.join(GBA, "graphics", "diploma")
PICK = "score"                          # DRAFT: the user has the sheet of all three
W, H = 240, 160
INK, STAFF, GREY, PAPERD, PAPER, LIGHT = (46, 40, 54), (150, 142, 128), (192, 178, 148), (214, 204, 178), (238, 230, 210), (248, 244, 234)
#  tools/gbasprite.py's TYPE_COLOR (9.4), in the spectrum's order
TYPES = [(206, 70, 70), (222, 158, 46), (196, 170, 96), (158, 122, 78), (198, 188, 168), (128, 148, 72), (84, 92, 52),
         (92, 158, 96), (53, 125, 110), (86, 190, 190), (166, 206, 222), (70, 106, 176), (96, 122, 158), (130, 130, 138),
         (92, 70, 118), (176, 86, 158), (40, 40, 46)]


def to15(c):
    return (c[0] >> 3) | (c[1] >> 3) << 5 | (c[2] >> 3) << 10


def mix(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def note(im, cx, cy, up, fill):
    """A notehead 9 wide and 7 tall on (cx, cy), its stem toward the page's inside."""
    rows = ["..#####..", ".#ooooo#.", "#ooooooo#", "#ooooooo#", "#ooooooo#", ".#ooooo#.", "..#####.."]
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch != ".":
                im.putpixel((cx - 4 + i, cy - 3 + j), INK if ch == "#" else fill)
    sx = cx + 4 if up else cx - 4
    for k in range(1, 10):
        y = cy - k if up else cy + k
        if 1 <= y < H - 1:
            im.putpixel((sx, y), INK)


def score(full):
    im = Image.new("RGB", (W, H), PAPER)
    for d in (3, 6, 9, 12, 15):                             # the staff, carried round the page
        for x in range(d, W - d):
            im.putpixel((x, d), STAFF); im.putpixel((x, H - 1 - d), STAFF)
        for y in range(d, H - d):
            im.putpixel((d, y), STAFF); im.putpixel((W - 1 - d, y), STAFF)
    for y in range(40, 121, 20):                            # a barline down each side
        for d in range(3, 16):
            im.putpixel((d, y), STAFF); im.putpixel((W - 1 - d, y), STAFF)
    for x in (26, W - 27, W - 30):                          # the piece opens on a barline and ends on a double one
        for d in range(3, 16):
            im.putpixel((x, d if x == 26 else H - 1 - d), INK)
            im.putpixel((x, H - 1 - d if x == 26 else d), INK)
    lift = [2, 1, 0, -1, -2, -1, 0, 1, 2]
    for i in range(9):
        c = TYPES[i] if full else LIGHT
        note(im, 40 + i * 20, 9 + lift[i], False, c)
    for i in range(8):
        c = TYPES[9 + i] if full else LIGHT
        note(im, 50 + i * 20, H - 10 - lift[i], True, c)
    return im


def watermark(im, folder, x0, y0, flip=False):
    f = Image.open(os.path.join(GBA, "graphics", "pokemon", folder, "front.png"))
    pal = f.getpalette()
    for y in range(64):
        for x in range(64):
            v = f.getpixel((63 - x if flip else x, y))
            if v:
                r, g, b = pal[v * 3:v * 3 + 3]
                lum = (r * 77 + g * 150 + b * 29) >> 8
                im.putpixel((x0 + x, y0 + y), GREY if lum < 70 else PAPERD if lum < 160 else mix(PAPERD, PAPER, .5) if lum < 215 else LIGHT)


def pair(full):
    im = score(full)
    for folder, x, y, fl in ((("eevee", 20, 78, False), ("venusaur", 158, 78, True)) if full else
                             (("bulbasaur", 20, 78, False), ("pikachu", 158, 78, True))):
        watermark(im, folder, x, y, fl)
    return im


BITS = {"0": ["###", "#.#", "#.#", "#.#", "###"], "1": [".#.", "##.", ".#.", ".#.", "###"]}


def record(full):
    im = Image.new("RGB", (W, H), LIGHT)
    for y in range(12, 148):
        b = (y - 12) // 8
        c = mix(TYPES[b], LIGHT, .72) if full else ((226, 236, 224) if b % 2 else LIGHT)
        for x in range(16, W - 16):
            im.putpixel((x, y), c)
    for y in range(H):
        if y % 3:
            im.putpixel((13, y), GREY); im.putpixel((W - 14, y), GREY)
        for cx in (6, W - 7):
            dy = y % 16 - 8
            for dx in range(-3, 4):
                if dx * dx + dy * dy <= 9:
                    im.putpixel((cx + dx, y), STAFF if dx * dx + dy * dy <= 4 else GREY)
    word = "".join(format(ord(ch), "08b") for ch in "INDEX")
    for n in range(40):
        for top in (4, H - 9):
            for j, r in enumerate(BITS[word[n]]):
                for i, ch in enumerate(r):
                    if ch == "#":
                        im.putpixel((24 + n * 5 - 2 + i, top + j), STAFF)
    return im


DIRECTIONS = {"score": score, "pair": pair, "record": record}


def pack(pages):
    """(tiles, map bytes, palettes): every 8x8 cell in one 16-colour row, its colours in no more than four rows."""
    cells = []
    for im in pages:
        px = [[to15(im.getpixel((x, y))) for x in range(W)] for y in range(H)]
        cells.append([[[px[ty * 8 + y][tx * 8 + x] for y in range(8) for x in range(8)] for tx in range(30)] for ty in range(20)])
    rows = []
    for s in sorted({frozenset(c) for p in cells for r in p for c in r}, key=lambda s: (-len(s), sorted(s))):
        if any(s <= set(r) for r in rows):
            continue
        fit = [r for r in rows if len(set(r) | s) <= 15]
        if fit:
            best = min(fit, key=lambda r: len(s - set(r)))
            best += sorted(s - set(best))
        else:
            rows.append(sorted(s))
    if len(rows) > 4:
        raise SystemExit("  %d palette rows" % len(rows))
    back = to15(pages[0].getpixel((W // 2, H // 2)))
    pals = [([back] + r + [0] * 16)[:16] for r in rows]
    tiles, seen, maps = [bytes(64)], {bytes(64): 0}, b""
    for p in cells:
        for ty in range(32):
            for tx in range(32):
                if ty >= 20 or tx >= 30:
                    maps += struct.pack("<H", 0)
                    continue
                c = p[ty][tx]
                k = next(i for i, r in enumerate(rows) if set(c) <= set(r))
                t = bytes(rows[k].index(v) + 1 for v in c)
                e = None
                for f in range(4):
                    u = bytes(t[(7 - y if f & 2 else y) * 8 + (7 - x if f & 1 else x)] for y in range(8) for x in range(8))
                    if u in seen:
                        e = seen[u] | f << 10
                        break
                if e is None:
                    e = seen[t] = len(tiles)
                    tiles.append(t)
                maps += struct.pack("<H", e | k << 12)
    return tiles, maps, pals


def sheet(tiles, pals):
    n = (len(tiles) + 15) // 16
    im = Image.new("P", (128, n * 8))
    im.putpalette([v for c in pals[0] for v in (((c >> s & 31) << 3 | (c >> s & 31) >> 2) for s in (0, 5, 10))])
    for k, t in enumerate(tiles):
        for i, v in enumerate(t):
            im.putpixel((k % 16 * 8 + i % 8, k // 16 * 8 + i // 8), v)
    return im


def main():
    if "--draft" in sys.argv:
        d = sys.argv[sys.argv.index("--draft") + 1]
        for name, f in DIRECTIONS.items():
            pages = [f(False), f(True)]
            t, _, p = pack(pages)
            print("  %-7s %d tiles, %d palette rows" % (name, len(t), len(p)))
            for k, im in enumerate(pages):
                im.save(os.path.join(d, "%s_%d.png" % (name, k)))
        return 0
    f = DIRECTIONS[PICK]
    tiles, maps, pals = pack([f(False), f(True)])
    im = sheet(tiles, pals)
    print("  %s: %d tiles, %d palette rows" % (PICK, len(tiles), len(pals)))
    png, bin_ = os.path.join(OUT, "diploma.png"), os.path.join(OUT, "diploma.bin")
    old = Image.open(png)
    pal = os.path.join(OUT, "diploma.pal")
    cols = [((c >> s & 31) << 3 | (c >> s & 31) >> 2) for p in pals for c in p for s in (0, 5, 10)]
    #  the palette is a file of its own: an indexed PNG holds 16 colours or 256, and 256 would be loaded over the text's
    jasc = "JASC-PAL\r\n0100\r\n%d\r\n" % (len(cols) // 3) + "".join("%d %d %d\r\n" % tuple(cols[i:i + 3]) for i in range(0, len(cols), 3))
    same = (old.mode == "P" and old.size == im.size and old.tobytes() == im.tobytes()
            and os.path.exists(pal) and open(pal, newline="").read() == jasc and open(bin_, "rb").read() == maps)
    if same:
        print("  the engine's certificate is current")
    elif "--write" in sys.argv:
        im.save(png, bits=4)
        open(pal, "w", newline="").write(jasc)
        open(bin_, "wb").write(maps)
        print("  wrote graphics/diploma/diploma.png, .pal and .bin")
    else:
        print("  would change: graphics/diploma/ (--write)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
