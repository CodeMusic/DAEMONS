#!/usr/bin/env python3
"""SUNG INTO BEING's cover art, drawn from the songs themselves (tools/manual.py --book sung fills {art} with it).

A choir of daemons round a ring. Every note on the cover is a real one: each singer's stream is the opening of its own
song, each head in its pitch's colour (gensongs.pc_colours), and the ring is those openings end to end on a staff bent
into a circle. Where a stream reaches the ring its last notes turn into their pitch written in four bits, in the
binary green; inside the ring one daemon arrives, half drawn and half still ones and noughts. The digits round the
inside of the ring are the book's title in eight-bit ASCII.

    python3 tools/sungcover.py OUT.svg       # the art alone, to look at
"""
import base64, hashlib, io, math, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

W, H = 750, 925                      # the cover, 7.5in by 9.25in, a hundredth of an inch a unit
CX, CY = 375, 338                    # the ring's centre
RING = (120, 128, 136, 144, 152)     # the five lines of the bent staff
CHOIR = ("ROVERCUB", "PENPHIN", "TANGENT", "CADENCE", "ECHO", "HEARTBEAT", "PING", "BEACON", "LOOP", "LABEL",
         "CLUSTER", "LODESTAR")
ARRIVING = "ROVERBYTE"
TITLE = "SUNG INTO BEING"
MONO = "Menlo, 'SF Mono', 'Courier New', monospace"


def h(s, n):
    return int(hashlib.md5(s.encode()).hexdigest(), 16) % n


def pixels(url):
    from PIL import Image
    return Image.open(io.BytesIO(base64.b64decode(url.split(",", 1)[1]))).convert("RGBA")


def head(x, y, r, cols, turn=0.0, stem=None, opacity=1.0):
    """A note head in its pitch's colours (a black key wears the two either side), a soft light behind it."""
    out = ['<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" opacity="%.2f"/>' % (x, y, r * 2.3, cols[0], 0.16 * opacity)]
    if stem:
        out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" opacity="%.2f"/>'
                   % (x + stem[0], y + stem[1], x + stem[2], y + stem[3], cols[-1], max(0.9, r * 0.24), 0.85 * opacity))
    out.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" opacity="%.2f" transform="rotate(%.0f %.1f %.1f)"/>'
               % (x, y, r, r * 0.74, cols[0], opacity, turn, x, y))
    if len(cols) > 1:
        out.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" opacity="%.2f" transform="rotate(%.0f %.1f %.1f)"/>'
                   % (x, y, r * 0.5, r * 0.37, cols[1], opacity, turn, x, y))
    return "".join(out)


def bits(x, y, pc, size, green, opacity=0.95):
    return ('<text x="%.1f" y="%.1f" font-family="%s" font-size="%.1f" font-weight="bold" text-anchor="middle" fill="%s" '
            'opacity="%.2f">%s</text>' % (x, y + size * 0.35, MONO, size, green, opacity, format(pc % 12, "04b")))


def arriving(im, size, green):
    """The daemon in the ring: its left drawn, its right still digits, the seam between them mixed."""
    n, px, out = im.width, im.load(), []
    s = size / n
    x0, y0 = CX - size / 2, CY - size / 2 + 4
    seam_a, seam_b = int(n * 0.40), int(n * 0.60)
    for by in range(0, n, 2):
        for bx in range(0, n, 2):
            cell = [(bx + i, by + j) for j in (0, 1) for i in (0, 1) if px[bx + i, by + j][3] > 40]
            if not cell:
                continue
            drawn = bx < seam_a or (bx < seam_b and h("seam%d,%d" % (bx, by), 100) >= 100 * (bx - seam_a) / (seam_b - seam_a))
            if drawn:
                for (x, y) in cell:
                    r, g, b, _ = px[x, y]
                    out.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="rgb(%d,%d,%d)"/>'
                               % (x0 + x * s, y0 + y * s, s + 0.15, s + 0.15, r, g, b))
            else:
                r, g, b, _ = px[cell[0]]
                lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255
                out.append('<text x="%.1f" y="%.1f" font-family="%s" font-size="%.1f" font-weight="bold" fill="%s" '
                           'opacity="%.2f">%d</text>' % (x0 + bx * s, y0 + (by + 1.75) * s, MONO, s * 2.5, green,
                                                         0.38 + 0.62 * lum, h("bit%d,%d" % (bx, by), 2)))
    return "".join(out)


def art(sp, segs, sprite):
    """The cover's SVG. sp and segs are genverses' species and each daemon's own verse; sprite(k) its picture's URL."""
    import genscore, gensongs
    green = gensongs.BINARY_GREEN
    key = {d["name"]: k for k, d in sp.items()}
    choir = [n for n in CHOIR if n in segs and n in key and sprite(key[n])]
    tunes = {n: genscore.midis(segs[n]) for n in choir}
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="100%%" height="100%%" role="img" '
         'aria-label="A choir of daemons sings a ring of coloured notes; inside it one daemon arrives, half of it '
         'still green ones and noughts.">' % (W, H),
         '<defs><radialGradient id="night" cx="50%%" cy="38%%" r="75%%"><stop offset="0" stop-color="#232a55"/>'
         '<stop offset=".45" stop-color="#141733"/><stop offset="1" stop-color="#090a17"/></radialGradient>'
         '<radialGradient id="well" cx="50%%" cy="50%%" r="50%%"><stop offset="0" stop-color="%s" stop-opacity=".22"/>'
         '<stop offset=".7" stop-color="%s" stop-opacity=".07"/><stop offset="1" stop-color="%s" stop-opacity="0"/>'
         '</radialGradient><path id="inner" d="M %d %d m -104 0 a 104 104 0 1 1 208 0 a 104 104 0 1 1 -208 0"/></defs>'
         % (green, green, green, CX, CY),
         '<rect width="%d" height="%d" fill="url(#night)"/>' % (W, H)]
    # the rain behind everything: faint columns of digits
    for c in range(34):
        x = 12 + c * 22 + h("rx%d" % c, 9)
        top, n = h("rt%d" % c, 500) - 120, 9 + h("rn%d" % c, 22)
        for i in range(n):
            y = top + i * 13
            if 0 < y < H:
                o.append('<text x="%d" y="%d" font-family="%s" font-size="10" fill="%s" opacity="%.3f">%d</text>'
                         % (x, y, MONO, green, 0.035 + 0.11 * i / n * (0.4 + h("ro%d" % c, 60) / 100), h("r%d,%d" % (c, i), 2)))
    o.append('<circle cx="%d" cy="%d" r="190" fill="url(#well)"/>' % (CX, CY))
    # each singer, and its own song's opening on its way to the ring
    for i, name in enumerate(choir):
        a = -math.pi / 2 + 2 * math.pi * (i + 0.5) / len(choir)
        sx, sy = CX + 296 * math.cos(a), CY + 268 * math.sin(a)
        ex, ey = CX + 166 * math.cos(a), CY + 166 * math.sin(a)
        nx, ny = -math.sin(a), math.cos(a)
        mx, my = (sx + ex) / 2 + nx * 34 * (1 if i % 2 else -1), (sy + ey) / 2 + ny * 34 * (1 if i % 2 else -1)
        tune = tunes[name][:9]
        mid = sorted(tune)[len(tune) // 2]
        for j, m in enumerate(tune):
            t = 0.2 + 0.8 * j / (len(tune) - 1)
            x = (1 - t) ** 2 * sx + 2 * (1 - t) * t * mx + t * t * ex
            y = (1 - t) ** 2 * sy + 2 * (1 - t) * t * my + t * t * ey
            lift = max(-9, min(9, (m - mid) * 1.6))
            x, y = x + nx * lift, y + ny * lift
            if j >= len(tune) - 3:
                o.append(bits(x, y, m, 8.6 - (j - len(tune) + 3) * 0.6, green))
            else:
                r = 6.2 - j * 0.38
                o.append(head(x, y, r, gensongs.pc_colours(m), -18, (r * 0.9, -1, r * 0.9, -r * 3.4)))
        size = 86
        o.append('<ellipse cx="%.1f" cy="%.1f" rx="30" ry="6" fill="#000" opacity=".28"/>' % (sx, sy + size * 0.44))
        o.append('<image href="%s" x="%.1f" y="%.1f" width="%d" height="%d" style="image-rendering:pixelated"/>'
                 % (sprite(key[name]), sx - size / 2, sy - size / 2, size, size))
    # the ring: a staff bent round, and the choir's openings end to end on it
    for r in RING:
        o.append('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="#cfd3ee" stroke-width=".8" opacity=".34"/>' % (CX, CY, r))
    ring = [m for name in choir for m in tunes[name][:5]]
    lo, hi = min(ring), max(ring)
    for j, m in enumerate(ring):
        a = -math.pi / 2 + 2 * math.pi * j / len(ring)
        r = RING[0] - 4 + (RING[-1] - RING[0] + 8) * (m - lo) / max(1, hi - lo)
        x, y = CX + r * math.cos(a), CY + r * math.sin(a)
        deg = math.degrees(a) + 90
        o.append(head(x, y, 5.0, gensongs.pc_colours(m), deg - 18,
                      (4.4 * math.cos(a + 1.57) , 4.4 * math.sin(a + 1.57),
                       4.4 * math.cos(a + 1.57) + 15 * math.cos(a), 4.4 * math.sin(a + 1.57) + 15 * math.sin(a))))
    # inside it: the title in eight-bit ASCII, and the one who is arriving
    code = " ".join(format(ord(c), "08b") for c in TITLE)
    o.append('<circle cx="%d" cy="%d" r="110" fill="#070912" opacity=".55"/>' % (CX, CY))
    o.append('<text font-family="%s" font-size="6.6" fill="%s" opacity=".8" letter-spacing=".38"><textPath href="#inner" '
             'startOffset="0">%s</textPath></text>' % (MONO, green, code))
    if ARRIVING in key and sprite(key[ARRIVING]):
        o.append(arriving(pixels(sprite(key[ARRIVING])), 176, green))
    o.append("</svg>")
    return "".join(o)


def from_build():
    import genverses, genscore
    sp, _, _, lines, _ = genverses.build_lines()
    segs = {}
    for ln in lines.values():
        for seg in ln["segs"]:
            if not seg.get("chorus"):
                segs.setdefault(seg["name"], seg)
    cache = {}
    return art(sp, segs, lambda k: cache.setdefault(k, genscore.sprite(k, sp)))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    open(sys.argv[1], "w", encoding="utf-8").write(from_build())
