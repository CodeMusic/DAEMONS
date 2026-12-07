#!/usr/bin/env python3
"""THE STAFF (T-600 step 2): a daemon's song written as music, in its colours, for the book of the quotations -- DRAFT.

    python3 tools/genscore.py            # report: every verse and chorus written, and every check
    python3 tools/genscore.py --write    # docs/drafts/t600/staff/: staff.html (the eighteen keys, six lines)

Other tools import `staff(seg, width)`, the SVG of one verse or chorus, and `opener(type)`, a section's key signature.
A song is read from genverses (T-613), so what is printed is what is sung: the same notes, the same words.

HOW IT IS WRITTEN. Four beats a bar, as genverses composes. Every tune stays in its key, so the key signature says
every sharp and flat and no note carries its own. A note that crosses a bar line, or lasts two and a half beats, is
two notes tied. A verse is written in the bass clef where most of it lies below middle C (a third form's voice is an
octave down). A note's head is its pitch's colour (SYNESTHESIA: C red to B violet), a black key's split between the
two beside it. The signs are this tool's own drawing, so no font is needed and none is copied.
"""
import argparse, html, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import gensongs as g       # noqa: E402
import genverses as v      # noqa: E402
from genhands import HUE, TYPES  # noqa: E402

OUT = os.path.join(ROOT, "docs/drafts/t600/staff")
INK, SOFT = "#2b2a33", "#8d8798"
GAP = 8                    # between two staff lines; a scale step is half of it
STEP = GAP / 2
BAR = 4.0
LETTERS = "CDEFGAB"
NATURAL = [0, 2, 4, 5, 7, 9, 11]
SHARP_ORDER, FLAT_ORDER = "FCGDAEB", "BEADGCF"
#  a signature's places on the treble staff, as octave-and-letter; the bass is the same shape two octaves and two
#  steps lower on the page, which is the same staff place less two steps
SHARP_AT = ["F5", "C5", "G5", "D5", "A4", "E5", "B4"]
FLAT_AT = ["B4", "E5", "A4", "D5", "G4", "C5", "F4"]
#  sharps positive, flats negative, by major tonic: gensongs' own spelling (D-flat, not C-sharp; F-sharp, not G-flat)
FIFTHS = {0: 0, 7: 1, 2: 2, 9: 3, 4: 4, 11: 5, 6: 6, 5: -1, 10: -2, 3: -3, 8: -4, 1: -5}


def fifths(tonic, minor):
    if not minor:
        return FIFTHS[tonic]
    if tonic == 3:         # E-flat minor (MINOR_NAMES): six flats, its relative major G-flat
        return -6
    return FIFTHS[(tonic + 3) % 12]


def spelling(tonic, minor):
    """{pitch class: (letter 0-6, accidental)} for the key's seven notes."""
    n = fifths(tonic, minor)
    acc = {c: 1 for c in SHARP_ORDER[:n]} if n > 0 else {c: -1 for c in FLAT_ORDER[:-n]} if n < 0 else {}
    return {(NATURAL[i] + acc.get(c, 0)) % 12: (i, acc.get(c, 0)) for i, c in enumerate(LETTERS)}


def place(midi, spell):
    """A MIDI note's diatonic place (C4 = 28), spelled in the key."""
    letter, acc = spell[midi % 12]
    return 7 * ((midi - acc) // 12 - 1) + letter


def at(name):
    return 7 * int(name[1]) + LETTERS.index(name[0])


def midis(seg):
    m = v.midi_of(seg)
    while min(m) < g.LOW:  # the harp's floor, as genverses.parts_for raises it: the book prints what is played
        m = [x + 12 for x in m]
    return m


WRITTEN = [4.0, 3.0, 2.0, 1.5, 1.0, 0.5]


def split(start, length):
    """A length beginning at a beat -> the written values it takes, none crossing a bar line."""
    out, t = [], start
    left = length
    while left > 1e-6:
        room = min(left, BAR - t % BAR)
        val = next(w for w in WRITTEN if w <= room + 1e-6)
        out.append(val)
        t, left = t + val, left - val
    return out


def events(seg):
    """[(bar, beat in bar, value, midi or None for a rest, syllable or None, tied to the next)]"""
    out, t = [], 0.0
    for m, b, r, syl in zip(midis(seg), seg["beats"], seg["rests"], seg["syls"]):
        vals = split(t, b)
        for i, val in enumerate(vals):
            out.append((int(t // BAR), t % BAR, val, m, (syl if i == 0 else None), i < len(vals) - 1))
            t += val
        for val in split(t, r):
            out.append((int(t // BAR), t % BAR, val, None, None, False))
            t += val
    return out, t


# ---------------------------------------------------------------------------------------------------------------------
# The signs
# ---------------------------------------------------------------------------------------------------------------------
def line(x1, y1, x2, y2, w=1.0, c=INK):
    return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f"/>' % (x1, y1, x2, y2, c, w)


def stroke(d, w=1.6, c=INK):
    return '<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round" stroke-linejoin="round"/>' % (d, c, w)


def dot(x, y, r=1.6, c=INK):
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (x, y, r, c)


def clef(kind, x, top):
    """Drawn in staff spaces: the treble's curl sits round the G line, the bass's dots either side of the F line."""
    if kind == "treble":
        y = top + 3 * GAP
        return stroke("M%.1f %.1f c-4 0 -5 -7 0 -8 c7 -1 9 9 1 11 c-9 2 -13 -8 -7 -15 c4 -5 8 -8 8 -15 c0 -6 -4 -7 -5 -1 "
                      "c-1 7 3 24 4 36 c0 5 -6 6 -7 2" % (x + 9, y + 3), 1.7) + dot(x + 5, y + 2 * GAP + 1, 2)
    y = top + GAP
    return dot(x + 4, y, 2.4) + stroke("M%.1f %.1f c1 -8 13 -8 12 3 c-1 9 -7 14 -13 17" % (x + 3, y - 1), 1.9) + \
        dot(x + 19, y - STEP, 1.4) + dot(x + 19, y + STEP, 1.4)


def accidental(sharp, x, y, cols):
    a, b = cols[0], cols[-1]
    if sharp:
        return line(x - 1.6, y - 8, x - 1.6, y + 9, 1.2, a) + line(x + 1.6, y - 9, x + 1.6, y + 8, 1.2, b) + \
            line(x - 4, y - 2, x + 4, y - 4, 2, a) + line(x - 4, y + 4, x + 4, y + 2, 2, b)
    return line(x - 2.5, y - 12, x - 2.5, y + 4.5, 1.2, a) + \
        stroke("M%.1f %.1f c8 -6 8 1 0 6.5" % (x - 2.5, y - 1.5), 1.5, b)


def rest(x, top, val):
    mid = top + 2 * GAP
    body, dotted = "", val in (1.5, 3.0)
    if val >= 4:
        body = '<rect x="%.1f" y="%.1f" width="9" height="4" fill="%s"/>' % (x - 4, top + GAP, INK)
    elif val >= 2:
        body = '<rect x="%.1f" y="%.1f" width="9" height="4" fill="%s"/>' % (x - 4, mid - 4, INK)
    elif val >= 1:
        body = stroke("M%.1f %.1f l4 5 l-4 5 l4 6 c-5 -2 -6 2 -2 5" % (x - 2, mid - 11), 1.9)
    else:
        body = dot(x - 2, mid - 4, 2) + stroke("M%.1f %.1f c3 3 6 1 7 -2 l-4 14" % (x - 3, mid - 4), 1.4)
    return body + (dot(x + 8, mid - STEP) if dotted else "")


_ids = [0]


def head(x, y, val, cols):
    """The notehead in its pitch's colour; a black key's is cut in two. Half notes and longer are hollow."""
    rx, ry, w = 4.9, 3.6, ""
    tilt = 'transform="rotate(-18 %.1f %.1f)"' % (x, y)
    hollow = val >= 2
    if len(cols) == 1:
        paint = cols[0]
    else:
        _ids[0] += 1
        paint = "url(#k%d)" % _ids[0]
        w = '<linearGradient id="k%d"><stop offset=".5" stop-color="%s"/><stop offset=".5" stop-color="%s"/></linearGradient>' \
            % (_ids[0], cols[0], cols[1])
    if hollow:
        return w + '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#fff" stroke="%s" stroke-width="2.2" %s/>' % (x, y, rx - .6, ry - .6, paint, tilt)
    return w + '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" %s/>' % (x, y, rx, ry, paint, tilt)


def signature(tonic, minor, kind, x, top):
    n = fifths(tonic, minor)
    places = SHARP_AT[:n] if n > 0 else FLAT_AT[:-n]
    out = []
    for i, name in enumerate(places):
        p = at(name) - (2 if kind == "bass" else 0)                  # the same shape, two places lower
        y = top + 4 * GAP - (p - at("E4")) * STEP
        pc = (NATURAL[LETTERS.index(name[0])] + (1 if n > 0 else -1)) % 12
        out.append(accidental(n > 0, x + 5 + i * 8.5, y, g.pc_colours(pc)))
    return "".join(out), abs(n) * 8.5


def svg(w, h, body, label):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.0f %.0f" width="100%%" role="img" aria-label="%s" '
            'font-family="Georgia, serif">%s</svg>' % (w, h, html.escape(label, quote=True), body))


# ---------------------------------------------------------------------------------------------------------------------
# A verse, and a section's opener
# ---------------------------------------------------------------------------------------------------------------------
def opener(ty, width=345):
    """A section's opening staff: its clef, its key signature and its scale, a step at a time, in their colours."""
    tonic, minor, _ = g.KEYS[ty]
    seg = {"tonic": tonic, "minor": minor, "stage": 1, "tune": list(range(8)), "beats": [1.0] * 8, "rests": [0.0] * 8,
           "syls": [None] * 8, "name": ty}
    return staff(seg, width, time=False, label="%s's scale, %s" % (ty, g.key_name(tonic, minor)))


def words_under(seg):
    """The quotation's syllables, one a note, as genverses sings them (no punctuation; a hyphen where the word goes on).
    The "la"s a short text is padded with are sung but have no words, so they are left blank."""
    sung = len(seg["syls"])
    while sung and seg["syls"][sung - 1] is not None and seg["syls"][sung - 1][0] == "la":
        sung -= 1
    out = [None if s is None or i >= sung else (s[0], s[1:]) for i, s in enumerate(seg["syls"])]
    marks = []
    for i, s in enumerate(out):
        nxt = out[i + 1] if i + 1 < len(out) else None
        marks.append(None if s is None else s[0] + ("-" if nxt and nxt[1][1] is False else ""))
    return marks


def text_w(word):
    """About how wide a lyric prints: Georgia at 11.5, whose m and w are half as wide again and whose i, l and t are narrow."""
    return sum(10 if c in "mwMW" else 4 if c in "iljtfr-'" else 6.5 if c.islower() else 8.5 for c in word)


def staff(seg, width=520, time=True, label=None, italic=None):
    """One verse or chorus as an SVG `width` units wide: as many whole bars to a row as fit, the key on every row."""
    tonic, minor = seg["tonic"], seg["minor"]
    spell = spelling(tonic, minor)
    ms = midis(seg)
    kind = "bass" if sorted(ms)[len(ms) // 2] < 60 else "treble"
    low_line = at("E4") if kind == "treble" else at("G2")
    evs, total = events(seg)
    sung = iter(words_under(seg))
    evs = [e[:4] + ((next(sung) if e[3] is not None and e[4] is not None else None),) + e[5:] for e in evs]
    nbars = int((total + BAR - 1e-6) // BAR)
    ev_bars = [[e for e in evs if e[0] == b] for b in range(nbars)]
    italic = seg.get("chorus", False) if italic is None else italic

    def ev_w(e):
        text = text_w(e[4]) + 8 if e[4] else 0
        return max(text, 15 + 8 * e[2])
    bar_w = [sum(ev_w(e) for e in b) + 12 for b in ev_bars]
    _, sig_w = signature(tonic, minor, kind, 0, 0)
    lead = 30 + sig_w + 6
    rows, cur, used = [], [], 0
    for i, bw in enumerate(bar_w):
        first = lead + (14 if time and not rows else 0)
        if cur and first + used + bw > width - 6:
            rows.append(cur)
            cur, used = [], 0
        cur.append(i)
        used += bw
    rows.append(cur)

    places = [place(m, spell) for m in ms]
    above = max(0, max(places) - (low_line + 8)) * STEP + 26
    below = max(0, low_line - min(places)) * STEP + 14
    lyric = 16 if any(e[4] for e in evs) else 4
    row_h = above + 4 * GAP + below + lyric
    body = []
    carry = None                                                     # a tie left open at a row's end
    for r, bars in enumerate(rows):
        top = r * row_h + above
        x0 = lead + (14 if time and r == 0 else 0)
        need = sum(bar_w[b] for b in bars)
        room = width - 6 - x0
        stretch = room / need if (r < len(rows) - 1 or need > room or need > room * .7) else 1.0
        end = x0 + need * stretch
        for i in range(5):
            body.append(line(2, top + i * GAP, end, top + i * GAP, 1.0, SOFT))
        body.append(clef(kind, 4, top))
        body.append(signature(tonic, minor, kind, 30, top)[0])
        if time and r == 0:
            for j, yy in ((0, 2 * GAP - 1), (1, 4 * GAP - 1)):
                body.append('<text x="%.1f" y="%.1f" font-size="18" font-weight="bold" text-anchor="middle" fill="%s">4</text>'
                            % (lead + 3, top + yy, INK))
        if carry:
            body.append(stroke("M%.1f %.1f q8 %d 16 0" % (x0 - 1, carry[1], carry[2]), 1.1))
            carry = None
        x = x0
        for b in bars:
            bx = x + 8 * stretch
            for j, (_, beat, val, m, word, tied) in enumerate(ev_bars[b]):
                w = ev_w(ev_bars[b][j]) * stretch
                cx = bx + (max(12, text_w(word) / 2 + 3) if word and m is not None else min(w / 2, 14))
                if m is None:
                    body.append(rest(cx, top, val))
                else:
                    p = place(m, spell)
                    y = top + 4 * GAP - (p - low_line) * STEP
                    for q in list(range(low_line - 2, p - 1, -2)) + list(range(low_line + 10, p + 1, 2)):
                        ly = top + 4 * GAP - (q - low_line) * STEP
                        body.append(line(cx - 8, ly, cx + 8, ly, .8, INK))
                    up = p < low_line + 4
                    if val < 4:
                        sx = cx + 4.4 if up else cx - 4.4
                        sy = y - 25 if up else y + 25
                        body.append(line(sx, y, sx, sy, 1.1))
                        if val < 1:
                            body.append(stroke("M%.1f %.1f c1 %d 8 %d 5 %d" % ((sx, sy) + ((6, 7, 15) if up else (-6, -7, -15))), 1.5))
                    body.append(head(cx, y, val, g.pc_colours(m)))
                    if val in (1.5, 3.0):
                        body.append(dot(cx + 9, y - (STEP if (p - low_line) % 2 == 0 else 0)))
                    if tied:
                        bow = 7 if up else -7
                        ty_ = y + (6 if up else -6)
                        last_in_row = b == bars[-1] and j == len(ev_bars[b]) - 1
                        span = (end + 2 - cx) if last_in_row else (w + (20 * stretch if j == len(ev_bars[b]) - 1 else 0))
                        body.append(stroke("M%.1f %.1f q%.1f %d %.1f 0" % (cx + 2, ty_, (span - 4) / 2, bow, span - 4), 1.1))
                        if last_in_row:
                            carry = (cx, ty_ + row_h, bow)
                    if word:
                        body.append('<text x="%.1f" y="%.1f" font-size="11.5" text-anchor="middle" fill="%s"%s>%s</text>' % (
                            cx, top + 4 * GAP + below + 8, INK, ' font-style="italic"' if italic else "", html.escape(word)))
                bx += w
            x += bar_w[b] * stretch
            last = b == nbars - 1
            body.append(line(x, top, x, top + 4 * GAP, .9))
            if last:
                body.append(line(x - 3.5, top, x - 3.5, top + 4 * GAP, .9))
    return svg(width, len(rows) * row_h + 2, "".join(body), label or "%s, %s" % (seg.get("name", ""), g.key_name(tonic, minor)))


# ---------------------------------------------------------------------------------------------------------------------
# The checks, the sheet
# ---------------------------------------------------------------------------------------------------------------------
def check(seg):
    """What a wrong staff would get wrong: a note out of the key, a note whose place and signature do not give back
    its pitch, a bar that does not add up, a syllable lost."""
    bad = []
    spell = spelling(seg["tonic"], seg["minor"])
    for m in midis(seg):
        if m % 12 not in spell:
            bad.append("note %d is not in %s" % (m, g.key_name(seg["tonic"], seg["minor"])))
            continue
        p = place(m, spell)
        letter, acc = p % 7, spell[m % 12][1]
        if 12 * (p // 7 + 1) + NATURAL[letter] + acc != m:
            bad.append("note %d is written as another note" % m)
    evs, total = events(seg)
    for b in range(int(total // BAR)):
        n = sum(e[2] for e in evs if e[0] == b)
        if abs(n - BAR) > 1e-6:
            bad.append("bar %d holds %.1f beats" % (b + 1, n))
    if any(e[1] + e[2] > BAR + 1e-6 for e in evs):
        bad.append("a note crosses a bar line")
    if sum(1 for e in evs if e[4] is not None) != len(seg["syls"]):
        bad.append("a syllable is lost")
    if abs(total - sum(seg["beats"]) - sum(seg["rests"])) > 1e-6:
        bad.append("the length changed")
    return bad


def sprite(k, sp):
    """The daemon as the build draws it, in its own colours, as a data URL; none before the engine is built."""
    import base64, io
    import manual
    base, name = os.path.join(ROOT, "engineGba/graphics/pokemon"), sp[k]["constant"].lower()
    home = "nexus_" + sp[k]["name"].lower()                                  # a NEXUS resident's; UNOWN's is its A
    for front, pal in ((name, name), (home, home), (name + "/a", name)):
        try:
            im = manual.gba_picture(os.path.join(base, front, "front.4bpp"),
                                    manual.gba_pal(os.path.join(base, pal, "normal.gbapal")))
            break
        except OSError:
            continue
    else:
        return ""
    buf = io.BytesIO()
    im.save(buf, "PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


CSS = """body{font:15px/1.45 Georgia,serif;color:#2b2a33;background:#f6f0e2;margin:32px auto;max-width:1000px;padding:0 20px}
h1{font-size:24px;margin:0 0 4px}h2{font-size:18px;margin:36px 0 10px;border-bottom:1px solid #cfc6b2;padding-bottom:4px}
.keys{display:grid;grid-template-columns:repeat(3,1fr);gap:14px 22px}.keys b{border-bottom:3px solid var(--hue)}
.line{display:flex;align-items:flex-start;gap:6px;margin:14px 0}.form{flex:1;min-width:0;text-align:center}
.form img{height:96px;image-rendering:pixelated;max-width:100%}.arrow{align-self:flex-start;margin-top:36px;font-size:22px}
.q{font-size:14px;margin:4px 6px}.whole{border-top:1px solid #cfc6b2;padding-top:8px}.ch{font-style:italic;text-align:center}
.note{color:#6d6778;font-size:13px}"""


def line_html(k, ln, sp, paths):
    """T-613's layout: a line's forms side by side, arrows between, each verse's music and quotation under its sprite;
    under them all the whole song, the chorus's words in italics between the verses."""
    verses = [s for s in ln["segs"] if not s.get("chorus")]
    col = {1: 620, 2: 440, 3: 310}.get(len(verses), 300)
    cells = []
    for f, s in zip(paths[k], verses):
        pic = sprite(f, sp)
        cells.append('<div class="form">%s<div><b>%s</b></div>%s<div class="q">&ldquo;%s&rdquo;</div></div>' % (
            '<img alt="" src="%s">' % pic if pic else "", s["name"], staff(s, col), html.escape(s["text"])))
    whole = []
    for s in ln["segs"]:
        whole.append(('<div class="ch">%s</div>' % html.escape(ln["chorus_words"]) if s.get("chorus") else "") + staff(s, 900))
    return '<h2>%s</h2><div class="line">%s</div>%s' % (
        " &rarr; ".join(ln["forms"]), '<div class="arrow">&rarr;</div>'.join(cells),
        '<div class="whole"><div class="note">The whole song</div>%s</div>' % "".join(whole) if len(ln["segs"]) > 1 else "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    sp, paths, _, lines, sample = v.build_lines()
    segs = verses = 0
    failures = []
    for k, ln in lines.items():
        for s in ln["segs"]:
            segs += 1
            verses += not s.get("chorus")
            for bad in check(s):
                failures.append("%s / %s: %s" % (ln["final"], s["name"], bad))
            if "NaN" in staff(s):
                failures.append("%s / %s: cannot be drawn" % (ln["final"], s["name"]))
    missing = [ty for ty in TYPES if ty not in g.KEYS]
    failures += ["%s has no key" % ty for ty in missing]
    print("  %d lines, %d verses and %d choruses written as music; %d keys" % (len(lines), verses, segs - verses, len(g.KEYS)))
    for f in failures[:20]:
        print("  FAIL", f)
    if failures:
        sys.exit(1)
    keys = "".join('<div style="--hue:rgb%s"><b>%s</b> %s%s</div>' % (HUE[ty], ty, g.key_name(*g.KEYS[ty][:2]), opener(ty))
                   for ty in TYPES)
    shown = []
    for k, ln in lines.items():
        if ln["final"] in v.SAMPLE:
            shown.append((v.SAMPLE.index(ln["final"]), line_html(k, ln, sp, paths)))
    page = ('<!doctype html><meta charset="utf-8"><title>T-600: the staff</title><style>%s</style><h1>The staff</h1>'
            '<p class="note">T-600 step 2, DRAFT. Each note is its pitch\'s colour; a black key is cut between two.</p>'
            '<h2>The eighteen keys</h2><div class="keys">%s</div>%s\n' % (CSS, keys, "".join(h for _, h in sorted(shown))))
    path = os.path.join(OUT, "staff.html")
    have = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    if not all(sprite(k, sp) for k in list(lines)[:3]):
        print("  the engine is not built here, so the sheet's pictures cannot be drawn: staff.html left as it is")
    elif have == page:
        print("  staff.html is current")
    elif a.write:
        os.makedirs(OUT, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(page)
        print("  wrote", os.path.relpath(path, ROOT))
    else:
        print("  would write staff.html (report only; pass --write)")


if __name__ == "__main__":
    main()
