#!/usr/bin/env python3
"""The DAEMICOM's four books' pictures for the game's reader (T-622 to T-625, DRAFT).

One set of small emblems the four books share (THE LORE OF THE DAEMICOM, THE DAEMICOM USER MANUAL, THE BOOK OF
FAMILIARS, THE BOOK OF TALISMANS), drawn in code, wordless, every pixel one of the books' sixteen palette roles
(gensubtle.py's DAEMICOM_PALETTE). gensubtle.py calls SPRITES[key](rgb8) for a list of frames and cover(rgb8, book).

    python3 tools/daemicom_art.py OUT.png      # a contact sheet of every picture and the four covers
"""
import math, sys
from PIL import Image, ImageDraw

W, H = 96, 88


def _new(c, role="C_PAPER", w=W, h=H):
    im = Image.new("RGB", (w, h), c[role])
    return im, ImageDraw.Draw(im)


def _tree(d, c, x, y, k=1):
    d.line((x, y, x, y + 4 * k), fill=c["C_EDGE_DARK"])
    d.polygon([(x, y - 14 * k), (x - 6 * k, y), (x + 6 * k, y)], fill=c["C_RING"])


def _world(d, c, x0, y0, x1, y1):
    """The other side: night, a moon, a wood and a river, inside a frame."""
    d.rectangle((x0, y0, x1, y1), fill=c["C_SLATE"])
    w, h = x1 - x0, y1 - y0
    d.ellipse((x0 + w * 7 // 10, y0 + 4, x0 + w * 7 // 10 + 9, y0 + 13), fill=c["C_CHALK"])
    d.rectangle((x0, y0 + h * 6 // 10, x1, y1), fill=c["C_EDGE_DARK"])
    for k, fx in enumerate((8, 20, 33, 80, 92)):
        _tree(d, c, x0 + w * fx // 100, y0 + h * 6 // 10 + (k % 2) * 2)
    d.polygon([(x0 + w // 2, y0 + h * 6 // 10), (x0 + w * 56 // 100, y0 + h * 6 // 10), (x0 + w * 70 // 100, y1),
               (x0 + w * 36 // 100, y1)], fill=c["C_CHALK_FAINT"])


def _handheld(d, c, x, y, lit=True):
    """A FAMILIAR, 56x32."""
    d.rounded_rectangle((x, y, x + 56, y + 32), 6, fill=c["C_SLATE"], outline=c["C_INK"])
    d.rectangle((x + 15, y + 5, x + 41, y + 26), fill=c["C_CHALK"] if lit else c["C_FRAME"], outline=c["C_INK"])
    d.rectangle((x + 4, y + 13, x + 11, y + 15), fill=c["C_CHALK_FAINT"])
    d.rectangle((x + 6, y + 11, x + 9, y + 17), fill=c["C_CHALK_FAINT"])
    d.ellipse((x + 45, y + 15, x + 48, y + 18), fill=c["C_MARGIN"])
    d.ellipse((x + 50, y + 10, x + 53, y + 13), fill=c["C_MARGIN"])


def mirror(c):
    im, d = _new(c)
    d.polygon([(0, 70), (30, 64), (70, 72), (95, 66), (95, 87), (0, 87)], fill=c["C_CHALK_FAINT"])
    d.ellipse((24, 8, 72, 72), fill=c["C_RULE"], outline=c["C_INK"])
    d.ellipse((28, 12, 68, 68), fill=c["C_SLATE"], outline=c["C_INK"])
    d.ellipse((34, 18, 48, 32), fill=c["C_RING"])
    d.line((54, 56, 62, 44), fill=c["C_CHALK"]); d.line((50, 60, 56, 52), fill=c["C_CHALK_FAINT"])
    d.polygon([(58, 24), (64, 22), (60, 30)], fill=c["C_MARGIN"])
    return [im]


def two(c):
    """Two birds, one the other's reflection."""
    im, d = _new(c)
    d.rectangle((0, 44, 95, 87), fill=c["C_EDGE"])
    d.line((0, 44, 95, 44), fill=c["C_INK"])
    for s, ink in ((-1, "C_INK"), (1, "C_FAINT")):
        y = lambda v: 44 + s * v
        d.polygon([(34, y(8)), (54, y(6)), (62, y(18)), (52, y(26)), (38, y(20))], fill=c[ink])
        d.polygon([(34, y(8)), (14, y(16)), (36, y(16))], fill=c[ink])
        b = sorted((y(34), y(22)))
        d.ellipse((54, b[0], 66, b[1]), fill=c[ink])
        d.polygon([(65, y(29)), (74, y(26)), (65, y(25))], fill=c["C_RULE"])
        d.point((62, y(30)), fill=c["C_CHALK"])
        d.line((46, y(0), 46, y(7)), fill=c[ink]); d.line((52, y(0), 52, y(7)), fill=c[ink])
    return [im]


def box(c):
    out = []
    for lit in (True, False):
        im, d = _new(c)
        d.polygon([(16, 34), (28, 22), (84, 22), (74, 34)], fill=c["C_FAINT"], outline=c["C_INK"])
        d.polygon([(74, 34), (84, 22), (84, 56), (74, 70)], fill=c["C_EDGE_DARK"], outline=c["C_INK"])
        d.rectangle((16, 34, 74, 70), fill=c["C_SLATE"], outline=c["C_INK"])
        d.rectangle((22, 40, 50, 62), fill=c["C_RING"], outline=c["C_INK"])
        d.line((26, 56, 34, 44), fill=c["C_CHALK"])
        d.ellipse((60, 58, 65, 63), fill=c["C_MARGIN"] if lit else c["C_EDGE_DARK"])
        for x in (58, 62, 66):
            d.line((x, 42, x, 50), fill=c["C_FAINT"])
        out.append(im)
    return out


def stone(c):
    im, d = _new(c)
    d.rectangle((6, 12, 89, 64), fill=c["C_FRAME"], outline=c["C_INK"])
    _world(d, c, 10, 16, 85, 60)
    d.rectangle((42, 65, 53, 72), fill=c["C_EDGE_DARK"])
    d.rectangle((30, 73, 65, 76), fill=c["C_INK"])
    return [im]


def dark(c):
    """The SHEWSTONE switched off, and one small light."""
    im, d = _new(c)
    d.rectangle((6, 12, 89, 64), fill=c["C_FRAME"], outline=c["C_INK"])
    d.line((14, 52, 34, 20), fill=c["C_SLATE"]); d.line((18, 54, 38, 22), fill=c["C_SLATE"])
    d.rectangle((42, 65, 53, 72), fill=c["C_EDGE_DARK"])
    d.rectangle((30, 73, 65, 76), fill=c["C_INK"])
    d.ellipse((82, 57, 85, 60), fill=c["C_MARGIN"])
    return [im]


def familiar(c):
    im, d = _new(c)
    _handheld(d, c, 20, 28)
    d.arc((30, 4, 66, 26), 200, 340, fill=c["C_RULE"])
    d.line((8, 74, 88, 74), fill=c["C_EDGE_DARK"])
    for x in range(12, 88, 12):
        d.ellipse((x, 77 + (x // 12) % 2 * 3, x + 3, 79 + (x // 12) % 2 * 3), fill=c["C_FAINT"])
    return [im]


def home(c):
    """A daemon curled up in a FAMILIAR's face."""
    im, d = _new(c)
    d.rounded_rectangle((8, 12, 88, 76), 10, fill=c["C_SLATE"], outline=c["C_INK"])
    d.rectangle((18, 18, 78, 68), fill=c["C_CHALK"], outline=c["C_INK"])
    d.ellipse((30, 34, 66, 62), fill=c["C_RING"], outline=c["C_INK"])
    d.polygon([(54, 40), (58, 30), (63, 41)], fill=c["C_RING"], outline=c["C_INK"])
    d.arc((36, 40, 62, 60), 20, 160, fill=c["C_INK"])
    d.line((56, 47, 60, 48), fill=c["C_INK"])
    for x, y in ((66, 30), (70, 25)):
        d.point((x, y), fill=c["C_FAINT"]); d.point((x + 1, y), fill=c["C_FAINT"])
    return [im]


def second(c):
    """The stone for everyone, the small face for one."""
    im, d = _new(c)
    d.rectangle((14, 6, 82, 46), fill=c["C_FRAME"], outline=c["C_INK"])
    _world(d, c, 17, 9, 79, 43)
    _handheld(d, c, 20, 52)
    for k in range(3):
        d.line((39, 61 + k * 5, 56, 61 + k * 5), fill=c["C_FAINT"])
    d.line((38, 61, 54, 61), fill=c["C_RULE"])
    return [im]


def sigil(c):
    im, d = _new(c)
    d.rounded_rectangle((10, 26, 86, 62), 16, fill=c["C_SLATE"], outline=c["C_INK"])
    d.ellipse((10, 34, 40, 74), fill=c["C_SLATE"]); d.ellipse((56, 34, 86, 74), fill=c["C_SLATE"])
    d.rectangle((20, 41, 34, 45), fill=c["C_CHALK_FAINT"]); d.rectangle((25, 36, 29, 50), fill=c["C_CHALK_FAINT"])
    for x, y in ((70, 35), (63, 42), (77, 42), (70, 49)):
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=c["C_MARGIN"])
    d.line((45, 48, 45, 34), fill=c["C_RING"]); d.line((51, 48, 51, 34), fill=c["C_RING"])
    d.line((42, 38, 54, 38), fill=c["C_RING"]); d.arc((43, 28, 53, 40), 180, 360, fill=c["C_RING"])
    return [im]


def quill(c):
    im, d = _new(c)
    d.polygon([(30, 70), (40, 44), (62, 16), (80, 8), (74, 28), (54, 50), (36, 66)], fill=c["C_RING"], outline=c["C_INK"])
    d.line((24, 78, 78, 10), fill=c["C_INK"])
    for k in range(4):
        x, y = 44 + k * 8, 54 - k * 10
        d.line((x, y, x + 8, y - 2), fill=c["C_SLATE"])
    for k in range(3):
        d.line((8, 80 - k * 7, 22 - k * 4, 80 - k * 7), fill=c["C_FAINT"])
    return [im]


def wand(c):
    im, d = _new(c)
    d.line((18, 76, 62, 32), fill=c["C_INK"], width=5)
    d.line((19, 75, 61, 33), fill=c["C_RULE"], width=2)
    for k in range(8):
        a = k * math.pi / 4
        r = 16 if k % 2 == 0 else 9
        d.line((70 + 5 * math.cos(a), 24 + 5 * math.sin(a), 70 + r * math.cos(a), 24 + r * math.sin(a)), fill=c["C_RULE"])
    d.ellipse((67, 21, 73, 27), fill=c["C_MARGIN"])
    return [im]


def drawer(c):
    im, d = _new(c)
    d.rectangle((6, 20, 89, 74), fill=c["C_RULE"], outline=c["C_INK"])
    d.rectangle((12, 26, 83, 60), fill=c["C_EDGE_DARK"], outline=c["C_INK"])
    d.ellipse((18, 34, 34, 50), fill=c["C_MARGIN"], outline=c["C_INK"])
    d.line((22, 42, 30, 42), fill=c["C_INK"]); d.line((26, 38, 26, 46), fill=c["C_INK"])
    d.polygon([(42, 54), (46, 38), (56, 30), (54, 42)], fill=c["C_CHALK"], outline=c["C_INK"])
    d.line((62, 54, 78, 32), fill=c["C_CHALK_FAINT"], width=3)
    d.ellipse((44, 64, 51, 71), fill=c["C_SLATE"])
    return [im]


def circle(c):
    out = []
    for t in (0, 1):
        im, d = _new(c)
        d.ellipse((10, 12, 86, 78), outline=c["C_EDGE_DARK"])
        for k in range(8):
            a = k * math.pi / 4 + math.pi / 8
            x, y = 48 + 37 * math.cos(a), 45 + 32 * math.sin(a)
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=c["C_SLATE"], outline=c["C_INK"])
            d.polygon([(x - 4, y - 4), (x - 3, y - 9), (x, y - 4)], fill=c["C_SLATE"])
            d.polygon([(x + 4, y - 4), (x + 3, y - 9), (x, y - 4)], fill=c["C_SLATE"])
        d.polygon([(38, 54), (43 + t * 2, 34), (49, 42), (54 - t * 2, 30), (58, 54)], fill=c["C_MARGIN"])
        d.polygon([(43, 54), (48, 42 + t * 3), (53, 54)], fill=c["C_CHALK"])
        d.line((36, 56, 60, 56), fill=c["C_INK"], width=3)
        out.append(im)
    return out


def path(c):
    im, d = _new(c)
    d.rectangle((0, 34, 95, 87), fill=c["C_EDGE"])
    d.ellipse((58, 12, 78, 32), fill=c["C_MARGIN"])
    d.polygon([(0, 34), (24, 18), (52, 34)], fill=c["C_CHALK_FAINT"])
    d.polygon([(40, 34), (46, 34), (64, 50), (40, 64), (60, 87), (20, 87), (22, 62), (44, 48)], fill=c["C_PAPER"])
    _tree(d, c, 14, 48); _tree(d, c, 80, 56, 2)
    return [im]


def song(c):
    im, d = _new(c)
    for k in range(5):
        d.line((8, 28 + k * 8, 88, 28 + k * 8), fill=c["C_EDGE_DARK"])
    for k, (x, y) in enumerate(((18, 60), (38, 52), (58, 44), (76, 32))):
        role = "C_MARGIN" if k == 3 else "C_INK"
        d.ellipse((x - 5, y - 4, x + 5, y + 4), fill=c[role])
        d.line((x + 5, y, x + 5, y - 22), fill=c[role])
    return [im]


def step(c):
    im, d = _new(c)
    d.rectangle((26, 8, 70, 66), fill=c["C_SLATE"], outline=c["C_INK"])
    d.polygon([(31, 13), (48, 18), (48, 66), (31, 66)], fill=c["C_RULE"], outline=c["C_INK"])
    d.rectangle((49, 13, 65, 66), fill=c["C_CHALK"])
    d.ellipse((43, 40, 45, 42), fill=c["C_INK"])
    d.rectangle((16, 67, 80, 73), fill=c["C_EDGE_DARK"], outline=c["C_INK"])
    d.rectangle((8, 74, 88, 80), fill=c["C_FAINT"], outline=c["C_INK"])
    return [im]


def room(c):
    im, d = _new(c, "C_EDGE")
    d.rectangle((54, 8, 88, 42), fill=c["C_SLATE"], outline=c["C_INK"])
    d.line((71, 8, 71, 42), fill=c["C_INK"]); d.line((54, 25, 88, 25), fill=c["C_INK"])
    for x, y in ((59, 14), (66, 20), (76, 13), (83, 20), (61, 33), (75, 36), (82, 30)):
        d.point((x, y), fill=c["C_CHALK"])
    d.polygon([(16, 34), (24, 20), (34, 20), (42, 34)], fill=c["C_MARGIN"], outline=c["C_INK"])
    d.line((29, 34, 29, 60), fill=c["C_INK"])
    d.rectangle((6, 60, 89, 65), fill=c["C_RULE"], outline=c["C_INK"])
    d.rectangle((12, 66, 16, 87), fill=c["C_RULE"]); d.rectangle((79, 66, 83, 87), fill=c["C_RULE"])
    d.polygon([(46, 59), (50, 50), (70, 50), (66, 59)], fill=c["C_PAPER"], outline=c["C_INK"])
    return [im]


def litany(c):
    out = []
    for lit in (True, False):
        im, d = _new(c)
        d.rectangle((8, 10, 88, 76), fill=c["C_FRAME"], outline=c["C_INK"])
        for k, (a, w) in enumerate(((0, 30), (1, 50), (0, 22), (1, 40))):
            y = 20 + k * 12
            d.line((14, y - 3, 17, y), fill=c["C_MARGIN" if a == 0 else "C_FRAME"])
            d.line((14, y + 3, 17, y), fill=c["C_MARGIN" if a == 0 else "C_FRAME"])
            d.line((22, y, 22 + w, y), fill=c["C_CHALK" if a == 0 else "C_RING"], width=2)
        d.line((14, 65, 17, 68), fill=c["C_MARGIN"]); d.line((14, 71, 17, 68), fill=c["C_MARGIN"])
        if lit:
            d.rectangle((22, 64, 26, 71), fill=c["C_CHALK"])
        out.append(im)
    return out


def heron(c):
    im, d = _new(c)
    d.rectangle((0, 66, 95, 87), fill=c["C_CHALK_FAINT"])
    d.polygon([(30, 34), (58, 30), (66, 44), (44, 50)], fill=c["C_FAINT"], outline=c["C_INK"])
    d.line([(60, 34), (68, 24), (60, 16), (64, 8)], fill=c["C_FAINT"], width=3)
    d.ellipse((60, 4, 69, 12), fill=c["C_FAINT"], outline=c["C_INK"])
    d.line((68, 9, 84, 13), fill=c["C_RULE"], width=2)
    d.line((50, 48, 50, 72), fill=c["C_INK"]); d.line([(54, 48), (60, 56), (52, 60)], fill=c["C_INK"])
    for x in (8, 14, 20, 82, 88):
        d.line((x, 80, x + 2, 46), fill=c["C_RING"])
    d.ellipse((42, 71, 60, 75), outline=c["C_RING"])
    return [im]


def many(c):
    im, d = _new(c)
    d.rectangle((24, 4, 72, 36), fill=c["C_FRAME"], outline=c["C_INK"])
    _world(d, c, 26, 6, 70, 34)
    for k in range(5):
        x = 4 + k * 18
        d.rounded_rectangle((x, 56, x + 15, 74), 3, fill=c["C_SLATE"], outline=c["C_INK"])
        d.rectangle((x + 3, 59, x + 12, 67), fill=c["C_CHALK"])
        d.line((x + 7, 54, 48, 38), fill=c["C_RULE"])
    d.rectangle((0, 75, 95, 79), fill=c["C_EDGE_DARK"])
    return [im]


def wall(c):
    im, d = _new(c)
    d.ellipse((66, 10, 80, 24), fill=c["C_MARGIN"])
    d.rectangle((0, 50, 95, 87), fill=c["C_CHALK_FAINT"])
    for r in range(4):
        y = 50 + r * 9
        d.line((0, y, 95, y), fill=c["C_EDGE_DARK"])
        for x in range(-8 + (r % 2) * 10, 96, 20):
            d.line((x, y, x, y + 9), fill=c["C_EDGE_DARK"])
    d.rounded_rectangle((34, 32, 62, 49), 4, fill=c["C_SLATE"], outline=c["C_INK"])
    d.rectangle((42, 35, 54, 45), fill=c["C_CHALK"])
    return [im]


def cord(c):
    im, d = _new(c)
    d.rectangle((4, 50, 34, 76), fill=c["C_SLATE"], outline=c["C_INK"])
    d.ellipse((26, 68, 30, 72), fill=c["C_MARGIN"])
    d.rectangle((54, 8, 92, 36), fill=c["C_FRAME"], outline=c["C_INK"])
    d.rectangle((57, 11, 89, 33), fill=c["C_RING"])
    d.line([(34, 64), (48, 70), (56, 58), (50, 48), (62, 42), (72, 37)], fill=c["C_RULE"], width=3)
    return [im]


SPRITES = {f.__name__: f for f in (mirror, two, box, stone, dark, familiar, home, second, sigil, quill, wand, drawer, circle,
                                   path, song, step, room, litany, heron, many, wall, cord)}
COVERS = {"lore": "mirror", "daemicom": "box", "familiars": "home", "talismans": "drawer"}
# the cover's lettering rows, for the game and for the companion's own type
TITLE_Y, SUB_Y = 14, 138


def cover(c, book, text=None):
    """240x160: the boards, the book's emblem on a plate, its title over it. TEXT(im, s, cx, y, role, small) letters it
    in the game's font; the companion's copy has none."""
    im, d = _new(c, "C_COVER", 240, 160)
    d.rectangle((44, 5, 199, 156), fill=c["C_EDGE"])
    d.rectangle((40, 3, 196, 153), fill=c["C_SLATE"])
    d.rectangle((40, 3, 45, 153), fill=c["C_EDGE_DARK"])
    d.rectangle((50, 8, 191, 148), outline=c["C_RULE"])
    d.rectangle((69, 41, 170, 134), outline=c["C_RULE"])
    im.paste(SPRITES[COVERS[book]](c)[0], (72, 44))
    return im


if __name__ == "__main__":
    import gensubtle as g
    g.use("lore")
    tiles = [SPRITES[k](g.RGB8)[0] for k in SPRITES]
    sheet = Image.new("RGB", (6 * 104, 4 * 96 + 168 * 2), (90, 90, 90))
    for i, t in enumerate(tiles):
        sheet.paste(t, (4 + i % 6 * 104, 4 + i // 6 * 96))
    for i, b in enumerate(COVERS):
        sheet.paste(g.daemicom_cover(b), (4 + i % 2 * 248, 4 * 96 + i // 2 * 168))
    sheet.resize((sheet.width * 2, sheet.height * 2), Image.NEAREST).save(sys.argv[1])
