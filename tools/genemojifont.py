#!/usr/bin/env python3
"""The ISLAND GLYPHS: the islands' speech in pictures, drawn as letters of the message font (T-657; bible 9.40).

    python3 tools/genemojifont.py                  # report: every id, its advance width, any id not drawn
    python3 tools/genemojifont.py --sheet OUT.png  # the review sheet: every glyph at 1x and 4x on the message
                                                   #   box's white, and three ONE ISLAND pages in a 208px box mock
    python3 tools/genemojifont.py --draft DIR      # DIR/emoji_font.png (latin_normal.png's format and cells) and
                                                   #   DIR/emoji_widths.json

    python3 tools/genemojifont.py --write ENGINE   # into an engine tree (default engineGba): the font, its widths,
                                                   #   the charmap's {E_...} names and the font's make rule

WHAT --write PUTS IN THE ENGINE (T-657 batch 1, 2026-12-01). graphics/fonts/emoji_font.png (its .fwlatfont is made by
graphics_file_rules.mk, as latin_normal's), src/data/text/emoji_font_widths.h (the advance of each glyph, by id), and
a block in charmap.txt naming each glyph `E_<ID> = FC 19 <id>` -- EXT_CTRL_CODE_EMOJI and one byte, which
src/text.c draws from the emoji font in the text's own colours and measures in GetStringWidth. Ids are the drawn
glyphs' order in speech.json's vocabulary: a new glyph goes at the END, or every string already built moves.

WHAT IT IS. `docs/drafts/t657/speech.json` names a vocabulary of 76 ids, each with a sentence saying what to draw.
QUESTION and EXCLAIM are the font's own ? and ! and are not drawn here; the four arrows are one drawing turned. The
rest are 74 glyphs that print the way a letter does: SINGLE INK plus the font's own shadow, so they take the text's
colours (dark grey on the box's white, a light grey shadow under each stroke) and sit on the same baseline as the
capitals. Never a letter or a digit inside one (craft rule 1: the islands' speech is never translated back).

THE CELL, read from the engine (src/text.c DecompressGlyph_Normal, graphics/fonts/latin_normal.png):
  * a glyph is a 16x16 cell of four 8x8 tiles, of which 14 rows are printed (gGlyphInfo.height = 14);
  * colour indices: 1 ink (the printer's foreground), 2 shadow, 3 background, 0 outside the glyph's width;
  * the font's shadow is ONE PIXEL STRAIGHT DOWN from the ink, never to the side ('A': the shadow sits under its
    crossbar and under the feet of its legs);
  * a capital's ink is rows 4-10 and its shadow row 11, so the baseline is row 10. A glyph here is ink on rows
    0-10 (eleven rows -- four taller than a capital, as a picture has to be), its feet on row 10, its shadow on 11;
  * the advance (sFontNormalLatinGlyphWidths) is the ink's width + 2: one clear column each side, as a letter
    keeps one after it.

HOW IT IS DRAWN. Directly, pixel by pixel, as ASCII art below (`#` ink), the way every small icon in this project
is (genemoji, genopusicon, genbookicons). A model drawing reduced to eleven rows comes back as speckle (T-164,
T-170). Bold silhouettes, holes cut into filled shapes rather than 1px outlines wherever the idea allows: a glyph has
to read at 1x on a GBA. A DAEMON is a small machine-creature: a screen face, as the follower's daemon-emoji is.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GBA = os.environ.get("T657_ENGINE") or os.path.join(ROOT, "engineGba")
if "--write" in sys.argv[1:-1] and not sys.argv[sys.argv.index("--write") + 1].startswith("-"):
    GBA = os.path.abspath(sys.argv[sys.argv.index("--write") + 1])
SPEECH = os.environ.get("T657_SPEECH") or os.path.join(ROOT, "docs", "drafts", "t657", "speech.json")
SPEECH2 = os.environ.get("T657_SPEECH2") or os.path.join(os.path.dirname(SPEECH), "speech2.json")   # batch 2
SPEECH3 = os.environ.get("T657_SPEECH3") or os.path.join(os.path.dirname(SPEECH), "speech3.json")   # batch 3
SPEECH4 = os.environ.get("T657_SPEECH4") or os.path.join(os.path.dirname(SPEECH), "speech4.json")   # batch 4
LATIN = os.path.join(GBA, "graphics", "fonts", "latin_normal.png")
CHARMAP = os.path.join(GBA, "charmap.txt")
STDPAL = os.path.join(GBA, "graphics", "text_window", "stdpal_0.pal")

FONT_CHARS = {"QUESTION": "?", "EXCLAIM": "!"}       # the font's own; never drawn here
ROWS = 11                                             # ink rows 0-10; the baseline is row 10, as a capital's
BG, INK, SHADOW, OUTSIDE = 3, 1, 2, 0                 # latin_normal.png's indices

# ---- the glyphs: eleven rows each, '#' ink. Every row of one glyph is the same width, the ink's own. ---------
G = {}

G["ME"] = """
...###....
..#####...
..#####...
...###....
.#######..
###.....##
###.####.#
#########.
.#######..
.##...##..
.##...##..
"""

G["YOU"] = """
............
............
.....#######
....########
.######.....
#######.....
#######.....
#######.....
.######.....
..####......
............
"""

G["PERSON"] = """
...###...
..#####..
..#####..
...###...
.........
....#....
...###...
..#####..
.#######.
#########
#########
"""

G["PEOPLE"] = """
.....##.....
....####....
....####....
.##..##..##.
####....####
####.##.####
.##.####.##.
.##.####.##.
###.####.###
###.####.###
###.####.###
"""

G["CHILD"] = """
.........
.........
...###...
.#######.
.##.#.##.
.#######.
..#####..
...###...
..#####..
.#######.
..#...#..
"""

G["ELDER"] = """
...###.....
..#####....
..#####....
...###.....
..#####....
.#######...
###.####...
##..#####.#
....###.#.#
...##.##..#
..##...##.#
"""

G["FAMILY"] = """
..###.......
.#####......
.#####......
..###.......
.........###
...#.....###
..###.......
.#####....#.
#######..###
#######.####
#######.####
"""

G["TOGETHER"] = """
...........
...........
...........
.###...###.
.###...###.
...........
..#.....#..
.###...###.
###########
#####.#####
#####.#####
"""

G["DAEMON"] = """
....##.....
....##.....
.....#.....
.#########.
###########
##..###..##
##..###..##
###########
###.....###
###########
.#########.
"""

G["EYE"] = """
.............
.............
....#####....
..##.....##..
.#...###...#.
#...#####...#
.#...###...#.
..##.....##..
....#####....
.............
.............
"""

G["EAR"] = """
..#####..
.##...##.
##.....##
#..###..#
#.#...#.#
#.#..##.#
#..#...##
##....##.
.##..##..
..####...
...##....
"""

G["MOUTH"] = """
............
............
...........#
.#####....#.
#######.....
##...##..###
#######.....
.#####....#.
...........#
............
............
"""

G["HAND"] = """
..#.#.#.
.##.#.##
.##.#.##
.##.#.##
.#######
#.######
##.#####
.#######
..######
...####.
...####.
"""

G["MIND"] = """
...######..
.#########.
####.######
###...#####
####.#######
###########.
##########..
.#########..
..#######...
..####......
..####......
"""

G["HEART"] = """
...........
...........
.###...###.
#####.#####
###########
###########
.#########.
..#######..
...#####...
....###....
.....#.....
"""

G["SMILE"] = """
...#####...
.##.....##.
.#.......#.
#..##.##..#
#..##.##..#
#.........#
#.#.....#.#
#..#####..#
.#.......#.
.##.....##.
...#####...
"""

G["FROWN"] = """
...#####...
.##.....##.
.#.......#.
#..##.##..#
#..##.##..#
#.........#
#..#####..#
#.#.....#.#
.#.......#.
.##.....##.
...#####...
"""

G["TEAR"] = """
##.......##
.##.....##.
..#######..
...........
.......#...
.......#...
......###..
.....#####.
.....#####.
.....#####.
......###..
"""

G["SLEEP"] = """
...........
...........
...........
...........
........##.
.##....####
####.######
####.######
###########
#.........#
#.........#
"""

G["STRONG"] = """
......###..
.....#####.
.....#####.
......####.
......###..
..###.###..
.#########.
##########.
#########..
########...
#####......
"""

G["SUN"] = """
.....#.....
.#...#...#.
..#.....#..
....###....
...#####...
##.#####.##
...#####...
....###....
..#.....#..
.#...#...#.
.....#.....
"""

G["MOON"] = """
...####.
.####...
####....
###.....
###.....
###.....
###.....
###.....
####....
.####...
...####.
"""

G["STAR"] = """
.....#.....
.....#.....
....###....
###########
.#########.
..#######..
...#####...
..###.###..
..##...##..
.##.....##.
.#.......#.
"""

G["WIND"] = """
...........
.......##..
.........#.
#######..#.
........#..
...........
#########..
.........#.
######...#.
......#.#..
.......#...
"""

G["SEA"] = """
............
............
.##..##..##.
#..##..##..#
............
.##..##..##.
#..##..##..#
............
.##..##..##.
#..##..##..#
............
"""

G["WATER"] = """
....#....
....#....
...###...
...###...
..#####..
.#######.
##.######
#.#######
##.######
.#######.
..#####..
"""

G["FIRE"] = """
.....#.....
....##.....
....###..#.
.#..###.##.
.##.######.
##########.
####.######
###...#####
###...#####
.###.#####.
..#######..
"""

G["ICE"] = """
.....#.....
....###....
##...#...##
.##..#..##.
...#.#.#...
....###....
...#.#.#...
.##..#..##.
##...#...##
....###....
.....#.....
"""

G["MOUNTAIN"] = """
......#......
.....###.....
....#####....
...#.#.#.#...
...##.#.##...
..#########..
..#########..
.###########.
.###########.
#############
#############
"""

G["ISLAND"] = """
.##.##....
#..#..#...
...#......
...#......
....#.....
....#.....
..######..
.########.
##########
..........
#.##.##.##
"""

G["TREE"] = """
...#####...
.#########.
###########
###########
###########
.#########.
...#####...
....###....
....###....
....###....
...#####...
"""

G["ROCK"] = """
...........
...........
...........
...####....
.#######...
.#########.
####.######
#####.#####
####.######
###########
.#########.
"""

G["CAVE"] = """
...######...
.##########.
#####..#####
###......###
##..####..##
#..######..#
#.########.#
#.########.#
#.########.#
#.########.#
#.########.#
"""

G["BIRD"] = """
.............
.............
.............
.###.....###.
#####...#####
#...##.##...#
......#......
.............
.............
.............
.............
"""

G["FISH"] = """
............
............
............
...#####...#
.########.##
##.#######..
###########.
.########.##
...#####...#
............
............
"""

G["EGG"] = """
...###...
..#####..
.#######.
.#######.
###.#####
#########
#####.###
#########
#########
.#######.
..#####..
"""

G["HOME"] = """
.....#.....
....###....
...#####...
..#######..
.#########.
###########
.#########.
.####.####.
.###...###.
.###...###.
.###...###.
"""

G["BOAT"] = """
....#.....
....##....
....###...
....####..
....#####.
....######
....#.....
##########
.########.
..######..
..........
"""

G["MACHINE"] = """
###########
#.........#
#.........#
#..#...#..#
#..#...#..#
#.........#
#.........#
###########
.....#.....
....###....
.#########.
"""

G["LINK"] = """
............
............
............
.####.......
##..##.####.
#....####..#
#..####....#
##..##.##..#
.####...####
............
............
"""

G["GEM"] = """
...........
..#######..
.##.###.##.
###########
...........
###########
.####.####.
..###.###..
...##.##...
....#.#....
.....#.....
"""

G["KEY"] = """
............
............
............
.###........
##.##.......
#...########
##.##.....#.
.###......#.
..........#.
............
............
"""

G["BOOK"] = """
............
............
.###....###.
#####..#####
#.###..###.#
#####..#####
#.###..###.#
#####..#####
############
....####....
............
"""

G["GIFT"] = """
.##...##.
#..#.#..#
.##.#.##.
#########
#########
.........
.###.###.
.###.###.
.###.###.
.###.###.
.###.###.
"""

G["MAP"] = """
...........
###########
#.....#.#.#
#......#..#
#.....#.#.#
#...#.....#
#..#......#
#.#.......#
#.........#
###########
...........
"""

G["TICKET"] = """
............
............
............
#####.#####.
#####.#####.
.####.####..
.####.####..
#####.#####.
#####.#####.
............
............
"""

G["MUSIC"] = """
...#######
...#######
...#.....#
...#.....#
...#.....#
...#.....#
...#...###
.###..####
####..####
####...##.
.##.......
"""

G["GAME"] = """
..........
.########.
##########
##..##..##
##..##..##
####..####
####..####
##..##..##
##..##..##
##########
.########.
"""

G["FOOD"] = """
..#..#..#..
.#..#..#...
..#..#..#..
.#..#..#...
...........
###########
###########
.#########.
..#######..
...#####...
...........
"""

G["CLOTHES"] = """
...........
..###.###..
.####.####.
###########
###########
##.#####.##
...#####...
...#####...
...#####...
...#####...
...#####...
"""

G["FIGHT"] = """
.....#......
...#.#.#....
....###.....
.###...###..
#####.#####.
##.##.##.##.
#####.#####.
.###...###..
.###...###..
............
............
"""

G["WIN"] = """
#.........
#######...
########..
#######...
######....
#######...
#.........
#.........
#.........
##........
###.......
"""

G["LOSE"] = """
...........
...........
...........
...........
.........##
.......##..
.....##....
...##.##...
.##..####..
#....####..
.....###...
"""

G["WALK"] = """
.......###.
......#####
......#####
......#####
.###...###.
#####..###.
#####......
#####......
.###.......
.###.......
...........
"""

G["SWIM"] = """
..##.....#..
.####...##..
.####..##...
..##..##....
..........
............
.##..##..##.
#..##..##..#
............
.##..##..##.
#..##..##..#
"""

G["SEARCH"] = """
..####.....
.##..##....
##....##...
#......#...
#......#...
##....##...
.##..###...
..#######..
.......###.
........###
.........##
"""

G["BREAK"] = """
...........
....#.....
.####.####.
#####.#####
####.######
####.######
#####.#####
######.####
.#####.###.
..###.###..
...........
"""

G["HOT"] = """
.#...#...#.
#...#...#..
#...#...#..
.#...#...#.
..#...#...#
..#...#...#
.#...#...#.
#...#...#..
#...#...#..
.#...#...#.
...........
"""

G["TIME_PAST"] = """
...........
....#####..
..##.....#.
.#........#
.#........#
.#........#
###.......#
.#.......#.
.........#.
.......##..
...........
"""

G["TIME_NOW"] = """
...#####...
.##.....##.
.#.......#.
#...###...#
#..#####..#
#..#####..#
#..#####..#
#...###...#
.#.......#.
.##.....##.
...#####...
"""

G["TIME_FUTURE"] = None   # TIME_PAST mirrored, below

G["AGAIN"] = """
...#####...
.##.....##.
.#.......#.
#.........#
#.........#
#.......#####
#........###.
.#........#..
.##.........
...#####....
............
"""

G["WAIT"] = """
#########
.#.....#.
.#######.
..#####..
...###...
....#....
...#.#...
..#...#..
.#..#..#.
.#.###.#.
#########
"""

G["YES"] = """
...........
...........
.........##
........##.
.......##..
##....##...
.##..##....
..####.....
...##......
...........
...........
"""

G["NO"] = """
.........
##.....##
###...###
.###.###.
..#####..
...###...
..#####..
.###.###.
###...###
##.....##
.........
"""

G["MANY"] = """
...........
...........
....###....
....###....
....###....
...........
...........
.###...###.
.###...###.
.###...###.
...........
"""

G["BIG"] = """
###.....###
##.......##
#.#.....#.#
...........
...........
...........
...........
...........
#.#.....#.#
##.......##
###.....###
"""

G["GOOD"] = """
...##.....
..###.....
..###.....
.###......
##########
###.######
###.......
###.######
###.......
###.#####.
.#######..
"""

G["ARROW_UP"] = """
.....#.....
....###....
...#####...
..#######..
.#########.
....###....
....###....
....###....
....###....
....###....
....###....
"""


# T-657 batch 2 (the user, 2026-12-01): the 73rd glyph, appended -- the ROUTINE ARCHIVIST's price (two small, or one big)
G["MUSHROOM"] = """
...#####...
.#########.
##..###..##
##..###..##
###########
###########
....###....
...#####...
...#####...
...#####...
..#######..
"""

# T-657 batch 3 (the user, 2026-12-01): the 74th glyph, appended -- THREE ISLAND's spoon-bender (T-503). Bowl up,
# handle straight down, UNBENT: the bend is the question his line asks.
G["SPOON"] = """
..####..
.######.
########
########
.######.
..####..
...##...
...##...
...##...
...##...
...##...
"""

def raw(name):
    """The glyph as 11 rows of 0/1, as drawn (untrimmed)."""
    if name == "TIME_FUTURE":
        return [list(reversed(r)) for r in raw("TIME_PAST")]
    if name in ("ARROW_DOWN", "ARROW_LEFT", "ARROW_RIGHT"):
        up = raw("ARROW_UP")
        n = len(up)
        assert all(len(r) == n for r in up), "ARROW_UP must be drawn square to turn"
        if name == "ARROW_DOWN":
            return [r[:] for r in reversed(up)]
        if name == "ARROW_LEFT":     # turned a quarter anticlockwise: the tip to the west
            return [[up[x][n - 1 - y] for x in range(n)] for y in range(n)]
        return [[up[n - 1 - x][y] for x in range(n)] for y in range(n)]
    rows = G[name].strip("\n").split("\n")
    assert len(rows) == ROWS, "%s has %d rows, not %d" % (name, len(rows), ROWS)
    w = max(len(r) for r in rows)
    return [[1 if c == "#" else 0 for c in r.ljust(w, ".")] for r in rows]


def grid(name):
    """The glyph trimmed to its ink columns (an advance is the ink's width + 2)."""
    g = raw(name)
    cols = [x for x in range(len(g[0])) if any(g[y][x] for y in range(ROWS))]
    return [r[cols[0]:cols[-1] + 1] for r in g]


def cell(name):
    """The 16x16 cell in latin_normal.png's indices: ink at column 1 on rows 0-10, the shadow straight below,
    background across the advance on rows 0-13, outside (0) beyond it."""
    g = grid(name)
    w = len(g[0])
    adv = w + 2
    c = [[OUTSIDE] * 16 for _ in range(16)]
    for y in range(14):
        for x in range(adv):
            c[y][x] = BG
    for y in range(ROWS):
        for x in range(w):
            if g[y][x]:
                c[y][x + 1] = INK
    for y in range(ROWS, 0, -1):         # the shadow: one pixel straight down, where there is no ink
        for x in range(adv):
            if c[y - 1][x] == INK and c[y][x] != INK:
                c[y][x] = SHADOW
    return c, adv


# ---- the vocabulary and the engine's own font -------------------------------------------------------------------
def vocabulary():
    return [v["id"] for v in json.load(open(SPEECH))["vocabulary"]]


def drawn_ids():
    return [i for i in vocabulary() if i not in FONT_CHARS]


def charmap():
    m = {}
    for line in open(CHARMAP, encoding="utf-8"):
        line = line.split("@")[0].strip()
        if len(line) >= 5 and line[0] == "'" and line[2] == "'" and "=" in line:
            val = line.split("=", 1)[1].split()
            if len(val) == 1:
                m[line[1]] = int(val[0], 16)
    return m


def widths_table():
    src = open(os.path.join(GBA, "src", "text.c")).read()
    i = src.index("sFontNormalLatinGlyphWidths[] =")
    body = src[src.index("{", i) + 1:src.index("};", i)]
    return [int(t) for t in body.replace("\n", " ").split(",") if t.strip()]


def jasc(path):
    lines = open(path).read().split()
    n = int(lines[2])
    v = [int(t) for t in lines[3:3 + 3 * n]]
    return [tuple(v[i:i + 3]) for i in range(0, 3 * n, 3)]


def box_colours():
    """The field message box: stdpal_0, printed TEXT_COLOR_DARK_GRAY on WHITE with LIGHT_GRAY's shadow
    (new_menu_helpers.c AddTextPrinterForMessage)."""
    pal = jasc(STDPAL)
    return {"bg": pal[1], "ink": pal[2], "shadow": pal[3]}


class Font:
    def __init__(self):
        self.png = Image.open(LATIN)
        self.cm = charmap()
        self.w = widths_table()

    def letter(self, ch):
        gid = self.cm[ch]
        x, y = (gid % 16) * 16, (gid // 16) * 16
        px = self.png.load()
        return [[px[x + i, y + j] for i in range(16)] for j in range(16)], self.w[gid]


# ---- the review sheet -----------------------------------------------------------------------------------------
def paint(im, c, adv, ox, oy, cols, scale=1):
    """c's ink and shadow onto an RGB image at (ox, oy); the background is left to the caller."""
    d = ImageDraw.Draw(im)
    for y in range(14):
        for x in range(adv):
            v = c[y][x]
            if v in (INK, SHADOW):
                col = cols["ink"] if v == INK else cols["shadow"]
                d.rectangle((ox + x * scale, oy + y * scale, ox + (x + 1) * scale - 1, oy + (y + 1) * scale - 1),
                            fill=col)


def tokens_to_pages(s):
    pages, lines, cur = [], [], []
    for t in s.split():
        if t == "|":
            lines.append(cur); pages.append(lines); lines, cur = [], []
        elif t == "/":
            lines.append(cur); cur = []
        else:
            cur.append(t)
    lines.append(cur)
    pages.append(lines)
    return pages


# a name the game fills in, as the sheet and the report measure it: the player as a short name, as before; a species
# ({STR_VAR_1}) as ten W and a ROUTINE ({STR_VAR_2}) as twelve, as tools/port_t657.py measures them (T-657 batch 2)
NAMES = {"{PLAYER}": "RED", "{STR_VAR_1}": "W" * 10, "{STR_VAR_2}": "W" * 12}


def line_items(toks, font):
    """[(cell, advance)] for a line of tokens: glyphs, names in the font's letters, the 6px gap."""
    out = []
    for t in toks:
        if t == "_":
            out.append((None, 6))
        elif t == "…" or t in FONT_CHARS:
            c, w = font.letter(FONT_CHARS.get(t, t))
            out.append((c, w))
        elif t.startswith("NAME:") or t in NAMES:
            word = t[5:] if t.startswith("NAME:") else NAMES[t]
            for ch in word:
                c, w = font.letter(ch)
                out.append((c, w))
        else:
            c, w = cell(t)
            out.append((c, w))
    return out


def line_width(toks, font):
    return sum(w for _, w in line_items(toks, font))


def render_box(pages_lines, font, cols):
    """A 208x32 message box at 1x: two lines, 16px apart, as the field's dialogue window prints them."""
    W, H = 208, 32
    im = Image.new("RGB", (W, H), cols["bg"])
    for li, toks in enumerate(pages_lines[:2]):
        x = 0
        for c, w in line_items(toks, font):
            if c is not None and x + w <= W:
                paint(im, c, w, x, li * 16 + 1, cols)
            x += w
    return im


def sheet_font(size):
    for p in ("/System/Library/Fonts/Menlo.ttc", "/System/Library/Fonts/Helvetica.ttc"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def pick_samples(font):
    """Three ONE ISLAND pages for the box: two lines each where it can, a name among the glyphs."""
    d = json.load(open(SPEECH))
    picks, seen = [], set()
    want = ["FAMILY CHILD _ HEART HEART EXCLAIM / NAME:CELIO TOGETHER _ BOOK PERSON STAR",
            "MACHINE LINK _ SEA SEA SEA ARROW_RIGHT PEOPLE / TIME_NOW YES",
            "DAEMON SEA ARROW_RIGHT _ AGAIN NO / YOU SWIM _ GOOD"]
    for e in d["one_island"]:
        if not e.get("emoji"):
            continue
        for p in e["emoji"].split(" | "):
            if p in want and p not in seen:
                seen.add(p)
                picks.append((e["label"], e["words"], p))
    picks.sort(key=lambda t: want.index(t[2]))
    # Names stay words inside an emoji line, and a visitor such as HOLT keeps his words (the user, 2026-11-30):
    # one page made here, not taken from speech.json, so a name in letters sits mid-line among the glyphs.
    picks.append(("(made for the sheet: names in letters among glyphs)",
                  "HOLT, the player and DOLDRUM CAVE named in letters; the rest in glyphs",
                  "NAME:HOLT _ {PLAYER} WALK TOGETHER / ARROW_RIGHT NAME:DOLDRUM CAVE QUESTION"))
    return picks


def review_sheet(out):
    font = Font()
    cols = box_colours()
    ids = drawn_ids()
    S = 4
    CW, CH = 16 * S + 16 + 36, 16 * S + 26        # a cell: 4x, then 1x beside it, the id under both
    PER = 8
    DARK, TXT, SUB = (28, 28, 34), (232, 232, 236), (150, 150, 162)
    big, small = sheet_font(15), sheet_font(11)
    rows = (len(ids) + PER - 1) // PER
    W = 20 + PER * (CW + 10) + 10
    H = 60 + rows * (CH + 10) + 900
    im = Image.new("RGB", (W, H), DARK)
    d = ImageDraw.Draw(im)
    d.text((20, 14), "T-657 DRAFT -- the island glyphs: %d drawn (+ the font's own ? and !), x4 and x1, in the "
           "message box's colours. Labels are the sheet's, never the game's." % len(ids), font=big, fill=TXT)
    y0 = 50
    for n, gid in enumerate(ids):
        c, adv = cell(gid)
        cx, cy = 20 + (n % PER) * (CW + 10), y0 + (n // PER) * (CH + 10)
        d.rectangle((cx, cy, cx + CW - 1, cy + CH - 1), fill=cols["bg"])
        paint(im, c, adv, cx + 4, cy + 4, cols, S)
        # the cell's advance, marked faintly under the x4
        d.line((cx + 4, cy + 4 + 14 * S + 1, cx + 4 + adv * S - 1, cy + 4 + 14 * S + 1), fill=(200, 210, 230))
        paint(im, c, adv, cx + 4 + 16 * S + 8, cy + 4 + 8 * S, cols, 1)
        d.text((cx + 4, cy + CH - 18), "%s %d" % (gid, adv), font=small, fill=(60, 60, 70))
    y = y0 + rows * (CH + 10) + 10
    d.line((20, y, W - 20, y), fill=(60, 60, 70))
    y += 12
    d.text((20, y), "Three ONE ISLAND pages and one mixed line, in a 208x32 box mock: real glyphs, real FONT_NORMAL letters for the "
           "name, the font's own ? ! and …  (x1, then x3)", font=big, fill=TXT)
    y += 28
    for label, words, page in pick_samples(font):
        lines = tokens_to_pages(page)[0]
        box = render_box(lines, font, cols)
        frame = Image.new("RGB", (box.width + 8, box.height + 8), (88, 104, 120))
        frame.paste(box, (4, 4))
        im.paste(frame, (20, y))
        big3 = frame.resize((frame.width * 3, frame.height * 3), Image.NEAREST)
        im.paste(big3, (20 + frame.width + 24, y))
        tx = 20 + frame.width + 24 + big3.width + 20
        d.text((20, y + frame.height + 6), label, font=small, fill=SUB)
        wl = ", ".join("%dpx" % line_width(t, font) for t in lines)
        d.text((tx, y), "lines: " + wl, font=small, fill=SUB)
        for k, t in enumerate(lines):
            d.text((tx, y + 18 + 16 * k), " ".join(t), font=small, fill=TXT)
        flat = words.replace("\\n", " ").replace("\\p", " ").rstrip("$")
        for k in range(0, min(len(flat), 300), 60):
            d.text((tx, y + 60 + (k // 60) * 14), flat[k:k + 60], font=small, fill=SUB)
        y += max(big3.height, 130) + 18
    im = im.crop((0, 0, W, y + 6))
    im.save(out)
    return out


# ---- the draft --------------------------------------------------------------------------------------------------
def draft(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    src = Image.open(LATIN)
    ids = drawn_ids()
    rows = (len(ids) + 15) // 16
    im = Image.new("P", (256, rows * 16), OUTSIDE)
    im.putpalette(src.getpalette())
    widths = {}
    for n, gid in enumerate(ids):
        c, adv = cell(gid)
        ox, oy = (n % 16) * 16, (n // 16) * 16
        for y in range(16):
            for x in range(16):
                im.putpixel((ox + x, oy + y), c[y][x])
        widths[gid] = {"cell": n, "width": adv}
    path = os.path.join(out_dir, "emoji_font.png")
    im.save(path, bits=2) if False else im.save(path)
    meta = {"ticket": "T-657", "status": "DRAFT", "made_by": "tools/genemojifont.py",
            "format": "latin_normal.png's: 16x16 cells, 16 a row, indices 1 ink 2 shadow 3 background 0 outside; "
                      "14 rows printed, ink on rows 0-10 (baseline row 10, as a capital's), shadow straight down",
            "font_chars": FONT_CHARS, "glyphs": widths}
    json.dump(meta, open(os.path.join(out_dir, "emoji_widths.json"), "w"), indent=1)
    return path


EMOJI_CODE = 0x19                                    # EXT_CTRL_CODE_EMOJI (include/characters.h)
CM_BEGIN = "@ BEGIN genemojifont (T-657): the island glyphs, DRAFT -- DAEMONS tools/genemojifont.py writes this block"
CM_END = "@ END genemojifont"
RULE = "$(FONTGFXDIR)/emoji_font.fwlatfont: $(FONTGFXDIR)/emoji_font.png\n\t$(GFX) $< $@\n"


def charmap_block():
    lines = [CM_BEGIN, "EMOJI = FC %02X" % EMOJI_CODE]
    for n, gid in enumerate(drawn_ids()):
        lines.append("E_%-14s = FC %02X %02X" % (gid, EMOJI_CODE, n))
    return "\n".join(lines + [CM_END]) + "\n"


def widths_header():
    ids = drawn_ids()
    out = ["// GENERATED by DAEMONS tools/genemojifont.py (T-657) -- do not edit by hand. DRAFT.",
           "//",
           "// The island glyphs' advances, by glyph id (the byte after EXT_CTRL_CODE_EMOJI; charmap.txt names them",
           "// {E_<ID>}). Each is the ink's width + 2, as a letter of FONT_NORMAL keeps its clear columns.",
           "#ifndef GUARD_DATA_TEXT_EMOJI_FONT_WIDTHS_H",
           "#define GUARD_DATA_TEXT_EMOJI_FONT_WIDTHS_H",
           "",
           "#define EMOJI_GLYPH_COUNT %d" % len(ids),
           "",
           "static const u8 sFontEmojiGlyphWidths[EMOJI_GLYPH_COUNT] =",
           "{"]
    for n, gid in enumerate(ids):
        out.append("    %-4s // %02X %s" % ("%d," % cell(gid)[1], n, gid))
    out += ["};", "", "#endif // GUARD_DATA_TEXT_EMOJI_FONT_WIDTHS_H", ""]
    return "\n".join(out)


def write_engine(eng):
    """The font, its widths, the charmap's names and the make rule, into an engine tree. Idempotent."""
    done = []
    tmp = os.path.join(eng, "graphics", "fonts", ".emoji_draft")
    draft(tmp)
    png = os.path.join(eng, "graphics", "fonts", "emoji_font.png")
    new = open(os.path.join(tmp, "emoji_font.png"), "rb").read()
    if not os.path.exists(png) or open(png, "rb").read() != new:
        open(png, "wb").write(new)
        done.append("graphics/fonts/emoji_font.png")
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)
    hp = os.path.join(eng, "src", "data", "text", "emoji_font_widths.h")
    h = widths_header()
    if not os.path.exists(hp) or open(hp).read() != h:
        open(hp, "w").write(h)
        done.append("src/data/text/emoji_font_widths.h")
    cp = os.path.join(eng, "charmap.txt")
    t = open(cp, encoding="utf-8").read()
    blk = charmap_block()
    i, j = t.find(CM_BEGIN), t.find(CM_END)
    if i >= 0:
        nt = t[:i] + blk + t[t.index("\n", j) + 1:]
    else:
        anchor = "RESUME_MUSIC = FC 18\n"
        assert anchor in t, "charmap.txt: no RESUME_MUSIC line to put the glyphs after"
        nt = t.replace(anchor, anchor + "\n" + blk, 1)
    if nt != t:
        tmpc = cp + ".tmp"
        open(tmpc, "w", encoding="utf-8").write(nt)
        os.replace(tmpc, cp)
        done.append("charmap.txt")
    mp = os.path.join(eng, "graphics_file_rules.mk")
    mk = open(mp).read()
    if "emoji_font.fwlatfont" not in mk:
        anchor = "$(FONTGFXDIR)/latin_normal.fwlatfont: $(FONTGFXDIR)/latin_normal.png\n\t$(GFX) $< $@\n"
        assert anchor in mk, "graphics_file_rules.mk: no latin_normal rule to put the glyphs' after"
        open(mp + ".tmp", "w").write(mk.replace(anchor, anchor + "\n" + RULE, 1))
        os.replace(mp + ".tmp", mp)
        done.append("graphics_file_rules.mk")
    return done


def report():
    font = Font()
    vocab = vocabulary()
    ids = drawn_ids()
    print("genemojifont (T-657): %d ids in speech.json; %d drawn here, %d the font's own (%s)"
          % (len(vocab), len(ids), len(FONT_CHARS), ", ".join("%s %s" % kv for kv in FONT_CHARS.items())))
    missing = [i for i in ids if i not in G and i not in ("ARROW_DOWN", "ARROW_LEFT", "ARROW_RIGHT")]
    ws = {}
    for i in ids:
        if i in missing:
            continue
        c, adv = cell(i)
        ws[i] = adv
    for k in range(0, len(ids), 6):
        print("  " + "  ".join("%-12s%2s" % (i, ws.get(i, "--")) for i in ids[k:k + 6]))
    print("  advances %d-%d px" % (min(ws.values()), max(ws.values())))
    shapes = {}
    for i in ws:
        shapes.setdefault(tuple(map(tuple, grid(i))), []).append(i)
    dup = [v for v in shapes.values() if len(v) > 1]
    print("  identical drawings: %s" % (dup or "none"))
    print("  not drawn: %s" % (missing or "none"))
    sections = [("ONE ISLAND", json.load(open(SPEECH))["one_island"])]
    if os.path.exists(SPEECH2):          # T-657 batch 2: the GARDEN OF ECHOES and TWO ISLAND
        d2 = json.load(open(SPEECH2))
        sections += [("GARDEN", d2["garden"]), ("TWO ISLAND", d2["two_island"])]
    if os.path.exists(SPEECH3):          # T-657 batch 3: THREE ISLAND
        sections += [("THREE ISLAND", json.load(open(SPEECH3))["three_island"])]
    if os.path.exists(SPEECH4):          # T-657 batch 4: FOUR ISLAND
        sections += [("FOUR ISLAND", json.load(open(SPEECH4))["four_island"])]
    for title, entries in sections:
        over, total = [], 0
        for e in entries:
            if not e.get("emoji"):
                continue
            for page in tokens_to_pages(e["emoji"]):
                for t in page:
                    total += 1
                    w = line_width(t, font)
                    if w > 208:
                        over.append((e["label"], w, " ".join(t)))
        print("  %s lines at the real widths: %d checked, %d over 208px" % (title, total, len(over)))
        for o in over:
            print("    %s %dpx  %s" % o)


def main():
    args = sys.argv[1:]
    if "--write" in args:
        done = write_engine(GBA)
        print("genemojifont --write %s: %s" % (GBA, ", ".join(done) if done else "current, nothing to do"))
        return 0
    if "--draft" in args:
        print("wrote", draft(args[args.index("--draft") + 1]))
        return 0
    if "--sheet" in args:
        print("wrote", review_sheet(args[args.index("--sheet") + 1]))
        return 0
    report()
    return 0


if __name__ == "__main__":
    sys.exit(main())
