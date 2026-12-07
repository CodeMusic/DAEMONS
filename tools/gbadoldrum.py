#!/usr/bin/env python3
"""DOLDRUM CAVE's own look (T-449's "other general field art"): the last cave still drawn as vanilla's Cerulean Cave.

    python3 tools/gbadoldrum.py                      # report
    python3 tools/gbadoldrum.py --draft [DIR]        # the three directions' sheets (gfx/drafts/t449/doldrum/)
    python3 tools/gbadoldrum.py --write --approved   # the direction the user picked (APPROVED), into the engine

gbacaves.py's method (its docstring: only pixels inside tiles and the secondary's palette rows move; every footprint and
join is kept; no block, behaviour, collision or map is touched) with a look of its own. This is the READ state only.
Unread, DaemonsIsHalftone() greys the screen over whatever is drawn here (8.6a, T-251), so nothing here is grey.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gbacaves as C
from PIL import Image

APPROVED = None         # "A", "B" or "C", once the user picks
TS = "cerulean_cave"
DRAFT = os.path.join(C.ROOT, "gfx", "drafts", "t449", "doldrum")

#  row 8 the floor (1..4, 5 its worn spots) and the rock (9..14); row 9 the passage mouths; row 10 the holes, their rungs
#  and the ladder-top rock; row 11 the cast shade; row 12 the ladders, which keep vanilla's gold
C.MATERIALS[TS] = {
    8: C._plan([1, 2, 3, 4], C.ROCK, {5: ("worn", 0), 15: ("shade", 0)}),
    9: C._plan([1, 2, 3, 4], [], {11: ("shade", 0), 12: ("hole", 0)}),
    10: C._plan([], C.ROCK, {4: ("hole", 0), 15: ("shade", 0)}),
    11: C._plan([1, 2, 3, 4], [], {15: ("shade", 1)}),
    12: C._plan([1, 2, 3, 4], [], {9: ("floor", 3), 11: ("shade", 0), 12: ("hole", 0)}),
}
C.ACCENT[TS] = {8: [6, 7, 8]}


def m_becalmed(X, Y, plane):
    """A BECALMED: the marks still water leaves -- level lines round every wall, the salt one bright, rock below it wet"""
    if plane == "top":
        return ("lo" if Y == 11 and 2 < X < 12 else "body"), 0
    if Y in (3, 11):
        return ("accent0" if Y == 3 else "hi"), 0
    if Y in (4, 12):
        return "lo", 0
    return "body", (1 if 4 < Y < 8 or Y > 12 else 0)


def m_recursion(X, Y, plane):
    """B RECURSION: a frame, and in it the same frame, and in that the same frame, each nearer one corner"""
    x0, y0, w = 0, 0, 16
    depth = 0
    while w >= 4:
        x, y = X - x0, Y - y0
        if not (0 <= x < w and 0 <= y < w):
            break
        if x == w - 1 or y == w - 1:
            return ("lo" if plane == "top" else "crack"), 0
        if (x == 0 or y == 0) and plane == "face":
            return "hi", 0
        depth += 1
        if plane == "top":
            break
        x0, y0, w = x0 + 3, y0 + 3, w - 5
    return "body", (1 if depth % 2 == 0 and plane == "face" else 0)


STARS = {(3, 3): 0, (11, 6): 0, (6, 12): 0}
HALO = {(x + a, y + b) for x, y in STARS for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))}
LINES = {(5, 4), (7, 5), (9, 5), (10, 8), (8, 10), (4, 9), (3, 6)}


def m_starlit(X, Y, plane):
    """C STARLIT: deep stone with points of light in it, a faint line of dots from each to the next"""
    if plane == "top":
        return ("hi" if (X, Y) in ((4, 4), (12, 11)) else "body"), 0
    if (X, Y) in STARS:
        return "accent0", 0
    if (X, Y) in HALO:
        return "accent1", 0
    if (X, Y) in LINES:
        return "hi", 0
    return "body", 0


def rows(**k):
    return k


OPTIONS = [
    ("A", "BECALMED", "level tidelines round every wall, one of them salt; a calm sea-green", dict(
        rock=m_becalmed, floor=C.FLOOR_EARTH, field=2, off=C.MARK_OFF, pal={
            "floor": [(196, 222, 204), (166, 198, 182), (140, 176, 164), (102, 140, 134)], "worn": [(152, 186, 172)],
            "rock": [(184, 228, 208), (136, 198, 184), (98, 168, 160), (68, 136, 136), (44, 102, 110), (28, 72, 84)],
            "shade": [(26, 56, 66), (64, 96, 104)], "hole": [(6, 18, 24)],
            "accent": [(184, 226, 206), (160, 210, 200), (96, 160, 160)]})),
    ("B", "RECURSION", "a frame inside the same frame inside the same frame; S.T.A.R.R.'s cobalt", dict(
        rock=m_recursion, floor=C.FLOOR_SLATE, field=2, off=C.CRACK_OFF, pal={
            "floor": [(208, 214, 244), (180, 188, 228), (156, 164, 210), (114, 122, 174)], "worn": [(166, 174, 216)],
            "rock": [(186, 206, 255), (140, 166, 240), (104, 130, 214), (76, 98, 182), (52, 70, 144), (34, 46, 106)],
            "shade": [(28, 34, 78), (84, 92, 144)], "hole": [(8, 8, 28)],
            "accent": [(255, 236, 168), (196, 214, 255), (120, 150, 230)]})),
    ("C", "STARLIT", "deep blue stone with points of light in it, dots running from one to the next", dict(
        rock=m_starlit, floor=C.FLOOR_SLATE, field=2, off=C.CRACK_OFF, pal={
            "floor": [(124, 142, 196), (102, 120, 178), (86, 102, 160), (60, 74, 126)], "worn": [(94, 110, 168)],
            "rock": [(120, 148, 214), (84, 110, 184), (58, 82, 152), (42, 60, 122), (28, 42, 94), (18, 28, 68)],
            "shade": [(14, 20, 50), (40, 50, 94)], "hole": [(4, 4, 18)],
            "accent": [(255, 250, 214), (128, 172, 240), (80, 120, 200)]})),
]
for o, title, line, look in OPTIONS:
    C.LOOKS["%s_%s" % (TS, o)] = dict(look, name="DOLDRUM CAVE " + title, motif=title, rim=None, patch_field=1)


def made(o):
    cave = C.Cave(TS)
    key = "%s_%s" % (TS, o)
    new, what = C.redraw(cave, key)
    moved = [t for t in range(cave.n) if any((a == 0) != (b == 0) for a, b in zip(new[t], cave.van[t]))]
    if moved:
        raise SystemExit("  !! footprints moved at %s" % moved[:12])
    return cave, new, what, C.palettes(cave, True, key)


CROPS = [("CeruleanCave_1F", 0, 0, 24, 16), ("CeruleanCave_B1F", 0, 0, 24, 16)]


def draft(out):
    os.makedirs(out, exist_ok=True)
    f, F = C.font(14), C.font(18)
    for m, x, y, w, h in CROPS:
        cave = C.Cave(TS)
        cell = lambda im, s: C._label(im.resize((im.width * 2, im.height * 2), Image.NEAREST), s, f)
        ims = [cell(C.render(cave, m, tiles=cave.van, pals=cave.pals, box=(x, y, w, h)), "today: vanilla's")]
        for o, title, line, _ in OPTIONS:
            cave, new, what, pp = made(o)
            ims.append(cell(C.render(cave, m, tiles=new, pals=pp, box=(x, y, w, h)), "%s %s: %s" % (o, title, line)))
        r = [C._row(ims[:2]), C._row(ims[2:])]
        p = os.path.join(out, "doldrum_%s.png" % m.split("_")[1].lower())
        C._col([C._title("T-449 DRAFT: DOLDRUM CAVE once it can be seen (%s). Not in the engine." % m, F, r[0].width)]
               + r).save(p)
        print("  wrote", p)


def main():
    if C.WRITE:
        if "--approved" not in C.ARGS or not APPROVED:
            print("  --write refused: it needs --approved, and a direction the user has picked (APPROVED is %s)" % APPROVED)
            return 0
        cave, new, what, pp = made(APPROVED)
        C.tiles_png(cave, new).save(os.path.join(cave.dir, "tiles.png"), bits=4)
        for r in range(7, 13):
            if pp[r] != cave.pals[r]:
                C.write_pal(os.path.join(cave.dir, "palettes/%02d.pal" % r), pp[r])
        print("  wrote DOLDRUM CAVE %s: %d tiles" % (APPROVED, len(what)))
    elif C.DRAFT is not None:
        draft(C.argval("--draft") or DRAFT)
    else:
        for o, title, line, _ in OPTIONS:
            print("  %s %-10s %3d tiles  %s%s" % (o, title, len(made(o)[2]), line, "  (picked)" if o == APPROVED else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
