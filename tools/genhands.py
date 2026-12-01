#!/usr/bin/env python3
"""THE HANDS (T-600 step 1): one penmanship a type, drawn from the game's own message-box font -- DRAFT.

    python3 tools/genhands.py            # report: each hand, its bytes, and every check
    python3 tools/genhands.py --write    # docs/drafts/t600/hands/<TYPE>.png, hands.json and hands-sheet.png

The book of the quotations (T-600) writes each daemon's quotation "almost handwritten in the penmanship of the
daemon", a type's hands alike (the user, 2026-11-18). The PDF could use any hand at all; the GBA cannot, so every
hand here is made the one way that works on both: from latin_normal's own glyphs, by a recipe of pen habits (a
slant, a joined baseline, a weight, where the shadow falls, a letter that sits a pixel high), and **never wider than
the plain font**. Each hand's advance widths are the plain font's, byte for byte, so every quotation already measured
at 208px (tools/fontwidth.py) still fits its box in every hand -- nothing is re-measured.

What it costs the game, measured rather than promised: a hand is the quotations' characters at the font's own 64
bytes each (16x16, 2bpp), plus one 256-byte map from charmap byte to glyph. The report prints the total against the
ROM's free space. One hand a type on the GBA; the PDF may vary each daemon within its type's hand.
"""
import argparse, hashlib, json, os, re, sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fontwidth import font  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_PNG = os.path.join(ROOT, "engineGba/graphics/fonts/latin_normal.png")
QUOTES = os.path.join(ROOT, "docs/quotations.md")
OUT = os.path.join(ROOT, "docs/drafts/t600")
ROM = os.path.join(ROOT, "engineGba/daemonsContent.gba")

#  Engine order (the INDEX's sections, T-600's draft); keys and styles from docs/quotations.md.
TYPES = ["CONTENT", "LOGIC", "VECTOR", "CORRUPT", "STRATUM", "LEGACY", "SWARM", "LATENT", "HARDENED", "ORACLE",
         "ENTROPY", "FLOW", "GROWTH", "SIGNAL", "CONTEXT", "FROZEN", "EMERGENT", "OPAQUE"]

#  The pen habits. slant: +1 leans forward, -1 back, "turn" alternates letter by letter. join: lowercase letters
#  meet at the baseline. square: round corners filled. bob: some letters sit a pixel high or low (fixed per letter,
#  as a real hand's habits are). glitch: one pixel of each letter displaced. shadow: where the second tone falls
#  ("down" is the plain font's own; "none" is a thin pen). heavy: the second tone is the ink itself.
HANDS = {
    "CONTENT":  dict(why="THE PLAIN SAYING: the engine's own hand, unchanged -- the one every other is a habit of"),
    "LOGIC":    dict(square=True, why="THE MAXIM: an upright print with squared corners, ruled"),
    "VECTOR":   dict(slant=1, join=True, shadow="none", why="THE BEARING: leaning the way it is going, never lifting the pen"),
    "CORRUPT":  dict(glitch=True, shadow="up", why="THE TAMPERED PROVERB: the plain hand with a pixel moved in every letter, its shadow on the wrong side"),
    "STRATUM":  dict(heavy=True, why="THE GROUND: pressed hard, every stroke doubled downward"),
    "LEGACY":   dict(square=True, shadow="left", why="THE INSCRIPTION: squared and cut in, lit from the other side"),
    "SWARM":    dict(shadow="right", bob=True, why="THE CHORUS: each letter with a second voice beside it, none quite in line"),
    "LATENT":   dict(slant=-1, shadow="none", why="THE DEEP QUESTION: thin, leaning back from what it asks"),
    "HARDENED": dict(square=True, heavy=True, why="THE STAND: squared and heavy, nothing leaning"),
    "ORACLE":   dict(bob=True, shadow="none", why="THE ANSWER: thin, and no line holds it"),
    "ENTROPY":  dict(slant=1, join=True, bob=True, why="THE DARE: fast, joined, jumping the line"),
    "FLOW":     dict(slant=1, join=True, why="THE CURRENT: a joined, leaning running hand"),
    "GROWTH":   dict(join=True, why="THE GARDENER'S: upright and joined, patient"),
    "SIGNAL":   dict(slant=1, shadow="none", why="THE SPARK: thin and quick, every letter lifted"),
    "CONTEXT":  dict(slant="turn", why="THE TURN: each letter leaning the other way from the one before"),
    "FROZEN":   dict(square=True, shadow="right", why="THE STILL IMAGE: squared, upright, frost on one side"),
    "EMERGENT": dict(slant=1, heavy=True, why="THE EPIPHANY: leaning in, and pressed"),
    "OPAQUE":   dict(slant=-1, square=True, heavy=True, why="THE RIDDLE: squared, heavy, leaning away"),
}

#  Ink colours: tools/reviewpdf.py TYPE_HUE (gbasprite's TYPE_COLOR by our names); EMERGENT is gbasprite's jade;
#  ORACLE has no hue anywhere (MYSTERY, no relations) and this pale violet is a DRAFT choice.
HUE = {"CONTENT": (198, 188, 168), "LOGIC": (96, 122, 158), "CORRUPT": (84, 92, 52), "STRATUM": (158, 122, 78),
       "LEGACY": (130, 130, 138), "SWARM": (128, 148, 72), "FLOW": (70, 106, 176), "GROWTH": (92, 158, 96),
       "SIGNAL": (86, 190, 190), "CONTEXT": (176, 86, 158), "VECTOR": (206, 70, 70), "ENTROPY": (222, 158, 46),
       "LATENT": (92, 70, 118), "FROZEN": (166, 206, 222), "HARDENED": (196, 170, 96), "OPAQUE": (40, 40, 46),
       "EMERGENT": (53, 125, 110), "ORACLE": (150, 138, 176)}
PAPER = (246, 240, 226)
BASELINE = 10   # the last ink row of a lowercase letter without a descender ('a', 'n')


def _h(*parts):
    return int(hashlib.sha1("|".join(map(str, parts)).encode()).hexdigest()[:8], 16)


def load_font():
    widths, cm = font()
    im = Image.open(FONT_PNG)
    px = im.load()
    glyphs = {}
    for ch, b in cm.items():
        if b > 0xFF:
            continue
        gx, gy = (b % 16) * 16, (b // 16) * 16
        glyphs[ch] = {(x, y) for y in range(16) for x in range(16) if px[gx + x, gy + y] == 1}
    return widths, cm, glyphs


def _shift(ink, dx, dy):
    return {(x + dx, y + dy) for x, y in ink}


def _fits(ink, w, allow_join=False):
    return all(0 <= x <= w - 2 or (allow_join and x == w - 1 and y == BASELINE) for x, y in ink) and \
        all(0 <= y <= 15 for _, y in ink)


def lean(ink, w, d):
    """Shear by one pixel: the upper half moves d, or failing that the lower half moves -d. Unchanged if neither
    fits in the advance (a hand never widens a letter)."""
    if not ink or d == 0:
        return ink
    ys = sorted(y for _, y in ink)
    mid = (ys[0] + ys[-1] + 1) // 2
    top = {(x, y) for x, y in ink if y < mid}
    bot = ink - top
    #  a leaning letter may reach into its own spacing column, as italics overhang; never past its advance
    for cand in (_shift(top, d, 0) | bot, top | _shift(bot, -d, 0)):
        if all(0 <= x <= w - 1 for x, _ in cand):
            return cand
    return ink


def square(ink, w):
    out = set(ink)
    for y in range(16):
        for x in range(w - 1):
            if (x, y) in ink:
                continue
            h = (x - 1, y) in ink or (x + 1, y) in ink
            v = (x, y - 1) in ink or (x, y + 1) in ink
            diag_in = sum((x + a, y + b) in ink for a in (-1, 1) for b in (-1, 1))
            #  an outer corner: one horizontal and one vertical neighbour, and nothing inside the bend
            if h and v and diag_in == 0:
                out.add((x, y))
    return out


def join(ink, w, ch):
    if not ch.islower() or not ink:
        return ink
    out = set(ink)
    if (w - 2, BASELINE) in ink or (w - 2, BASELINE - 1) in ink:
        out.add((w - 1, BASELINE))
    if (1, BASELINE) in ink and (0, BASELINE) not in ink and (0, BASELINE - 1) not in ink:
        out.add((0, BASELINE))
    return out


def bob(ink, ch, t):
    if not ink or not ch.isalpha():
        return ink
    d = (-1, 0, 0, 1)[_h(t, ch) % 4]
    cand = _shift(ink, 0, d)
    return cand if all(2 <= y <= 14 for _, y in cand) else ink


def glitch(ink, w, ch, t):
    if len(ink) < 6:
        return ink
    pts = sorted(ink)
    for k in range(len(pts)):
        x, y = pts[(_h(t, ch, "g") + k) % len(pts)]
        for dx in (1, -1):
            if 0 <= x + dx <= w - 2 and (x + dx, y) not in ink:
                return (ink - {(x, y)}) | {(x + dx, y)}
    return ink


def shadow_of(ink, w, where):
    if where == "none":
        return set()
    d = {"down": (0, 1), "up": (0, -1), "right": (1, 0), "left": (-1, 0)}[where]
    return {(x + d[0], y + d[1]) for x, y in ink
            if (x + d[0], y + d[1]) not in ink and 0 <= x + d[0] <= w - 1 and 0 <= y + d[1] <= 15}


def make_hand(t, glyphs, widths, cm, chars):
    r = HANDS[t]
    out = {}
    for ch in chars:
        w = widths[cm[ch]]
        ink = set(glyphs[ch])
        if r.get("square"):
            ink = square(ink, w)
        s = r.get("slant", 0)
        if s == "turn":
            s = 1 if _h(t, ch) % 2 else -1
        ink = lean(ink, w, s)
        if r.get("glitch"):
            ink = glitch(ink, w, ch, t)
        if r.get("bob"):
            ink = bob(ink, ch, t)
        if r.get("join"):
            ink = join(ink, w, ch)
        sh = shadow_of(ink, w, r.get("shadow", "down"))
        out[ch] = (ink, sh, w)
    return out


def quotation_chars():
    qs = [l[2:] for l in open(QUOTES, encoding="utf-8").read().splitlines() if l.startswith("> ")]
    return qs, sorted(set("".join(qs)) - {" "})


def first_quote(t):
    """The first quotation whose daemon's first type is t (MISSINGNO for ORACLE)."""
    lines = open(QUOTES, encoding="utf-8").read().splitlines()
    for i, l in enumerate(lines):
        m = re.match(r"\*\*(\d{3}) ([^*]+)\*\* \(([A-Z]+)", l)
        if m and m.group(3) == t:
            for k in lines[i + 1:i + 4]:
                if k.startswith("> "):
                    return m.group(1), m.group(2), k[2:]
    return None


def wrap(text, widths, cm, limit=208):
    words, lines, cur = text.split(" "), [], ""
    meas = lambda s: sum(widths[cm[c]] for c in s)  # noqa: E731
    for wd in words:
        cand = (cur + " " + wd).strip()
        if meas(cand) <= limit:
            cur = cand
        else:
            lines.append(cur)
            cur = wd
    lines.append(cur)
    return lines


def colours(t, heavy):
    h = HUE[t]
    lum = 0.299 * h[0] + 0.587 * h[1] + 0.114 * h[2]
    k = min(1.0, 90 / max(lum, 1)) if lum > 90 else 1.0     # ink dark enough to read on paper
    ink = tuple(int(c * k) for c in h)
    sh = ink if heavy else tuple(int(c + (p - c) * 0.6) for c, p in zip(h, PAPER))
    return ink, sh


def draw_text(img, x0, y0, text, hand, widths, cm, t, scale):
    ink_c, sh_c = colours(t, HANDS[t].get("heavy"))
    px = img.load()
    x = x0
    for ch in text:
        if ch == " ":
            x += widths[cm[" "]] * scale
            continue
        ink, sh, w = hand[ch]
        for pts, c in ((sh, sh_c), (ink, ink_c)):
            for gx, gy in pts:
                for a in range(scale):
                    for b in range(scale):
                        px[x + gx * scale + a, y0 + gy * scale + b] = c
        x += w * scale
    return x


def glyph_sheet(hand, chars, t):
    """A GBA-ready glyph strip: 16 glyphs a row, 16x16 each, the font's own four indices (0 out, 1 ink,
    2 shadow, 3 paper)."""
    rows = (len(chars) + 15) // 16
    im = Image.new("P", (256, rows * 16), 0)
    ink_c, sh_c = colours(t, HANDS[t].get("heavy"))
    im.putpalette([144, 200, 255, *ink_c, *sh_c, *PAPER] + [0] * (256 - 4) * 3)
    px = im.load()
    for i, ch in enumerate(chars):
        ink, sh, w = hand[ch]
        gx, gy = (i % 16) * 16, (i // 16) * 16
        for y in range(16):
            for x in range(w):
                px[gx + x, gy + y] = 3
        for x, y in sh:
            px[gx + x, gy + y] = 2
        for x, y in ink:
            px[gx + x, gy + y] = 1
    return im


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    widths, cm, glyphs = load_font()
    qs, chars = quotation_chars()
    missing = [c for c in chars if c not in cm]
    if missing:
        sys.exit("characters with no glyph: %r" % missing)

    problems, hands = [], {}
    for t in TYPES:
        hand = make_hand(t, glyphs, widths, cm, chars)
        hands[t] = hand
        for ch, (ink, sh, w) in hand.items():
            if not all(0 <= x <= w - 1 and 0 <= y <= 15 for x, y in ink | sh):
                problems.append("%s %r: ink outside its %dpx advance" % (t, ch, w))
        seen = {}
        for c in [c for c in chars if c.isalpha()]:
            key = frozenset(hand[c][0])
            if key in seen and seen[key].lower() != c.lower():
                problems.append("%s: %r and %r drawn alike" % (t, seen[key], c))
            seen[key] = c
        changed = sum(hand[c][0] != glyphs[c] for c in chars)
        print("  %-9s %2d of %d glyphs changed   %s" % (t, changed, len(chars), HANDS[t]["why"]))

    per_hand = len(chars) * 64 + 256
    total = per_hand * (len(TYPES) - 1)          # CONTENT is the plain font itself and costs nothing
    d = open(ROM, "rb").read() if os.path.exists(ROM) else b""
    i = len(d)
    while i and d[i - 1] in (0, 0xFF):
        i -= 1
    free = len(d) - i
    print("\n  %d characters; a hand %d bytes; %d hands %d bytes (%.1f KB) of the ROM's %.0f KB free (%.1f%%)"
          % (len(chars), per_hand, len(TYPES) - 1, total, total / 1024, free / 1024, 100 * total / max(free, 1)))
    print("  widths: every hand uses the plain font's, so all %d quotations keep their 208px measure" % len(qs))
    for p in problems:
        print("  PROBLEM", p)

    if not a.write:
        print("\n(report only; --write writes docs/drafts/t600/)")
        return 1 if problems else 0

    os.makedirs(os.path.join(OUT, "hands"), exist_ok=True)
    for t in TYPES:
        glyph_sheet(hands[t], chars, t).save(os.path.join(OUT, "hands", "%s.png" % t))
    json.dump({"chars": "".join(chars), "glyph_bytes": 64, "map_bytes": 256, "hand_bytes": per_hand,
               "total_bytes": total, "hands": HANDS, "status": "DRAFT (T-600 step 1)"},
              open(os.path.join(OUT, "hands", "hands.json"), "w"), indent=1)

    #  The sheet: each type's first quotation, in its hand, wrapped exactly as the 208px box wraps it.
    S, pad = 3, 24
    rowh = 3 * 16 * S + 24
    W = pad + 170 + 208 * S + pad
    img = Image.new("RGB", (W, pad + rowh * len(TYPES)), PAPER)
    dr = ImageDraw.Draw(img)
    for r, t in enumerate(TYPES):
        y = pad + r * rowh
        q = first_quote(t)
        ink_c, _ = colours(t, False)
        dr.rectangle([pad - 14, y, pad - 8, y + rowh - 24], fill=HUE[t])
        dr.text((pad, y), t, fill=ink_c)
        dr.text((pad, y + 14), HANDS[t]["why"].split(":")[0], fill=(90, 90, 90))
        if q:
            dr.text((pad, y + 28), "%s %s" % (q[0], q[1]), fill=(120, 120, 120))
            for k, line in enumerate(wrap(q[2], widths, cm)[:3]):
                draw_text(img, pad + 170, y - 3 * S + k * 16 * S, line, hands[t], widths, cm, t, S)
    img.save(os.path.join(OUT, "hands-sheet.png"))
    print("\n  wrote docs/drafts/t600/hands/ (%d glyph strips, hands.json) and hands-sheet.png" % len(TYPES))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
