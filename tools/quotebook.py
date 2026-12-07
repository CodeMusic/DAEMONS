#!/usr/bin/env python3
"""THE BOOK OF THE QUOTATIONS (T-600 step 3), printed as a DRAFT to read: tools/quotebook.py OUT.pdf [TYPE ...]

    python3 tools/quotebook.py /tmp/book.pdf            # the whole book
    python3 tools/quotebook.py /tmp/book.pdf GROWTH     # one section

The book's own words are docs/quotations-book-draft.md; the daemons' are docs/quotations.md through genverses, so each
is the one its song sings. A section opens on its key (genscore.opener); then each line in the INDEX's order, laid out as
T-613 has it: its forms side by side, under each its quotation in its type's hand (genhands) and its music, and under
them the whole song with the hidden chorus. A line stands in its first form's section; MISSINGNO alone is ORACLE's.

It is not one of manual.py's books yet, on purpose: a book there must have a voice (T-543) and is filed in docs/, and the
title, the voice and how the full book is opened (C-489) are the user's. Nothing here writes into the repository.
"""
import base64, html, io, os, re, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import genhands as hands_   # noqa: E402
import genscore as score    # noqa: E402
import gensongs as g        # noqa: E402
import genverses as v       # noqa: E402
from PIL import Image       # noqa: E402

WORDS = os.path.join(ROOT, "docs/quotations-book-draft.md")

CSS = """
@page{size:216mm 216mm;margin:15mm 14mm}
*{-webkit-print-color-adjust:exact}
body{font:11.5pt/1.5 Georgia,serif;color:#2b2a33;margin:0}
h1{font-size:30pt;font-weight:normal;letter-spacing:.04em;margin:0}
h2{font-size:20pt;font-weight:normal;margin:0 0 6mm}
.cover{height:184mm;display:flex;flex-direction:column;justify-content:center;text-align:center}
.cover p{color:#8d8798}.page{break-before:page}.preface{max-width:130mm;margin:0 auto}
.section{break-before:page;break-after:page;min-height:178mm;display:flex;flex-direction:column;justify-content:center;
  border-left:6mm solid var(--hue);padding-left:12mm}
.section .staff{max-width:120mm;margin:6mm 0}
.line{break-inside:avoid;break-before:page;margin-bottom:9mm;display:flex;align-items:flex-start;justify-content:center;gap:2mm}
.form{flex:1;min-width:0;max-width:110mm;text-align:center}.form img.d{width:26mm;height:26mm;image-rendering:pixelated}
.form .n{font-size:9pt;letter-spacing:.08em;color:#6d6778;margin-bottom:2mm}
.arrow{margin-top:9mm;font-size:16pt;color:#8d8798}
.q{break-inside:avoid;display:flex;align-items:flex-start;justify-content:center;margin:2mm 0 4mm}
.q img{width:var(--w);image-rendering:pixelated;margin-top:2mm}.q span{font-size:34pt;line-height:1;color:var(--hue)}
.whole{break-inside:avoid;border-top:.3mm solid #d8d1c2;padding-top:3mm;margin-bottom:10mm}.whole>div{break-inside:avoid}
.whole .ch{font-style:italic;text-align:center;color:#6d6778}
.contents{columns:2;column-gap:12mm;font-size:8.5pt;line-height:1.4}.contents div{break-inside:avoid;margin-bottom:4mm}
"""


def url(im):
    buf = io.BytesIO()
    im.save(buf, "PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


class Hand:
    """A quotation in its type's hand, wrapped where the 208px message box would wrap it or narrower."""

    def __init__(self):
        self.widths, self.cm, glyphs = hands_.load_font()
        _, chars = hands_.quotation_chars()
        self.hands = {t: hands_.make_hand(t, glyphs, self.widths, self.cm, chars) for t in hands_.TYPES}

    def picture(self, text, t, limit):
        lines = hands_.wrap(text, self.widths, self.cm, limit)
        w = max(sum(self.widths[self.cm[c]] for c in x) for x in lines)
        im = Image.new("RGBA", (3 * w, 3 * 16 * len(lines)), (0, 0, 0, 0))
        for i, x in enumerate(lines):
            hands_.draw_text(im, 0, 3 * 16 * i, x, self.hands[t], self.widths, self.cm, t, 3)
        return url(im), w


def words():
    """The preface's HTML, and each section's, from the book's own draft."""
    import manual
    text = open(WORDS, encoding="utf-8").read()
    preface = re.search(r"^## A NOTE BEFORE THE PAGES\n(.*?)^---", text, re.M | re.S).group(1)
    body = re.search(r"^## The eighteen sections\n(.*?)^---", text, re.M | re.S).group(1)
    sections = {}
    for m in re.finditer(r"^### ([A-Z]+) -- [^\n]*\n(.*?)(?=^### |\Z)", body, re.M | re.S):
        sections[m.group(1)] = manual.pandoc(m.group(2))
    return manual.pandoc(preface), sections


def line_html(k, ln, sp, paths, hand):
    verses = [s for s in ln["segs"] if not s.get("chorus")]
    n = len(verses)
    units, limit, mm = {1: (400, 208, 80), 2: (340, 170, 60), 3: (300, 130, 42)}.get(n, (300, 130, 42))
    cells = []
    for f, s in zip(paths[k], verses):
        d = sp[f]
        t = d["types"][1] if d["name"] == "MISSINGNO" else d["types"][0]
        pic, w = hand.picture(s["text"], t, limit)
        cells.append(
            '<div class="form" style="--hue:rgb%s"><img class="d" alt="" src="%s"><div class="n">%03d %s</div><div class="q" '
            'style="--w:%.1fmm"><span>&ldquo;</span><img alt="%s" src="%s"><span>&rdquo;</span></div>%s</div>' % (
                hands_.HUE[t], score.sprite(f, sp), int(d["national"]), html.escape(d["name"]),
                mm * w / limit, html.escape(s["text"], quote=True), pic, score.staff(s, units)))
    out = '<div class="line">%s</div>' % '<div class="arrow">&rarr;</div>'.join(cells)
    if n > 1:
        whole = []
        for s in ln["segs"]:
            whole.append("<div>%s%s</div>" % ('<div class="ch">%s</div>' % html.escape(ln["chorus_words"])
                                               if s.get("chorus") else "", score.staff(s, 800)))
        out += '<div class="whole">%s</div>' % "".join(whole)
    return out


def book(only=None):
    import manual
    sp, paths, _, lines, _ = v.build_lines()
    hand = Hand()
    preface, sections = words()
    by = {t: [] for t in hands_.TYPES}
    for k, ln in lines.items():
        root = sp[paths[k][0]]
        by["ORACLE" if root["name"] == "MISSINGNO" else root["types"][0]].append(k)
    for t in by:
        by[t].sort(key=lambda k: (int(sp[paths[k][0]]["national"]), int(sp[k]["national"])))
    printed = {f for t in by for k in by[t] for f in paths[k]}
    lost = [sp[f]["name"] for f in sp if f not in printed]
    lost += [sp[f]["name"] + "'s picture (is the engine built?)" for f in sorted(printed) if not score.sprite(f, sp)]
    absent = [t for t in hands_.TYPES if t not in sections]
    if lost or absent:
        raise SystemExit("quotebook: left out of the book: %s" % ", ".join(lost + absent))
    toc = []
    for t in hands_.TYPES:
        seen = []
        for k in by[t]:
            seen += [sp[f]["name"] for f in paths[k] if sp[f]["name"] not in seen]
        toc.append("<div><b>%s</b> %s<br>%s</div>" % (t, g.key_name(*g.KEYS[t][:2]), html.escape(" · ".join(seen))))
    out = ['<!doctype html><meta charset="utf-8"><title>THE COLOURS WITHIN THE WORDS (DRAFT)</title><style>%s</style>' % CSS]
    if not only:
        out.append('<div class="cover"><h1>THE COLOURS<br>WITHIN THE WORDS</h1><p>DRAFT -- a working title</p></div>'
                   '<div class="page preface"><h2>A note before the pages</h2>%s</div>'
                   '<div class="page"><h2>Contents</h2><div class="contents">%s</div></div>' % (preface, "".join(toc)))
    for t in only or hands_.TYPES:
        out.append('<div class="section" style="--hue:rgb%s"><h1>%s</h1><p>%s</p><div class="staff">%s</div>%s</div>' % (
            hands_.HUE[t], t, g.key_name(*g.KEYS[t][:2]), score.opener(t), sections[t]))
        out += [line_html(k, lines[k], sp, paths, hand) for k in by[t]]
    print("  %d daemons in %d lines" % (len(printed), len(lines)))
    return "\n".join(out)


def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        raise SystemExit(__doc__)
    dest, only = os.path.abspath(sys.argv[1]), [t.upper() for t in sys.argv[2:]]
    bad = [t for t in only if t not in hands_.TYPES]
    if bad:
        raise SystemExit("quotebook: no such type: %s" % ", ".join(bad))
    import manual
    with tempfile.TemporaryDirectory() as d:
        page = os.path.join(d, "book.html")
        with open(page, "w", encoding="utf-8") as f:
            f.write(book(only))
        manual.chrome(page, dest)
    print("  wrote %s (%.1f MB)" % (dest, os.path.getsize(dest) / 1e6))


if __name__ == "__main__":
    main()
