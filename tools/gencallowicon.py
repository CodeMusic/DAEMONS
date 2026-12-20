#!/usr/bin/env python3
"""CALLOW SCHOOL's app icon: THE SCHOLAR (the Owl) at the board (DRAFT; the user chose B on 2026-12-20).

    python3 tools/gencallowicon.py            # preview to /tmp/callow_icon_preview.png
    python3 tools/gencallowicon.py --write    # gfx/apps/callow_owl.png (the Owl alone, 64x64) and callow_icon.png (64x64)

The design is docs/superpowers/specs/2026-12-20-callow-owl-and-faculty-design.md, section 1. The Owl is drawn from his
own reference (gfx/characters/owl_ow_ref_front.png, the drawing tools/genowl.py works from), cut to 64 pixels in a
fixed palette, his waistcoat in CALLOW's green with CALLOW's yellow buttons (T-366), a dark outline so he reads at
phone size. Behind him the board with five chalk lines: THE BOARD, THEN THE BOOK. Our own drawing, nothing of
Nintendo's. daemons-callow's icon (x16) and splash (x8), and daemons-kit's CALLOW face, are copied from these.
"""
import os, sys
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(ROOT, "gfx", "characters", "owl_ow_ref_front.png")
OUT = os.path.join(ROOT, "gfx", "apps")

GREEN, GREEN_DARK, GREEN_LIGHT = (88, 176, 64), (52, 112, 40), (132, 204, 96)   # CALLOW's green (T-366)
YELLOW = (240, 224, 96)
INK = (40, 28, 22)
OWL = [(92, 72, 52), (128, 102, 74), (164, 136, 100), (206, 186, 150), (238, 228, 204), (196, 150, 60), (24, 20, 18)]
CREAM, WALL, WALL_DARK = (244, 239, 226), (196, 170, 120), (172, 146, 100)
BOARD, BOARD_EDGE, WOOD, CHALK = (40, 68, 54), (30, 52, 42), (120, 84, 50), (226, 230, 218)


def owl(height):
    """the Owl at `height` pixels: RGBA, palette-fixed, outlined"""
    a = np.array(Image.open(REF).convert("RGB")).astype(int)
    alpha = (a.min(axis=2) <= 235).astype(np.uint8) * 255
    im = Image.fromarray(np.dstack([a, alpha]).astype(np.uint8), "RGBA").crop((70, 4, 330, 372))
    w = round(im.width * height / im.height)
    small = np.array(im.resize((w, height), Image.BOX)).astype(int)
    pal = np.array(OWL)
    out = np.zeros((height, w, 4), np.uint8)
    for y in range(height):
        for x in range(w):
            r, g, b, al = small[y, x]
            if al < 120:
                continue
            c = pal[np.argmin(((pal - (r, g, b)) ** 2).sum(axis=1))]
            out[y, x] = (*c, 255)
    # the waistcoat: the brown between the folded wings, from below the face disc to above the legs, in CALLOW's green
    top, bottom = int(height * 0.33), int(height * 0.72)
    for y in range(top, bottom):
        xs = [x for x in range(w) if out[y, x, 3]]
        if not xs:
            continue
        mid = (xs[0] + xs[-1]) / 2
        half = (xs[-1] - xs[0]) * 0.27
        for x in range(int(mid - half), int(mid + half) + 1):
            if tuple(out[y, x, :3]) in (OWL[0], OWL[1], OWL[2]):
                out[y, x, :3] = GREEN_DARK if tuple(out[y, x, :3]) == OWL[0] else GREEN
    cx = int(round(np.mean([x for x in range(w) if out[int(height * 0.5), x, 3]])))
    for y in (int(height * 0.44), int(height * 0.53), int(height * 0.62)):
        out[y, cx, :3] = YELLOW
    # outline: an empty pixel touching the figure becomes ink
    lined = np.zeros((height + 2, w + 2, 4), np.uint8)
    lined[1:-1, 1:-1] = out
    solid = lined[:, :, 3] > 0
    edge = np.zeros_like(solid)
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        edge |= np.roll(np.roll(solid, dy, 0), dx, 1)
    edge &= ~solid
    lined[edge] = (*INK, 255)
    return Image.fromarray(lined, "RGBA")


def icon():
    im = Image.new("RGBA", (64, 64), (*CREAM, 255))
    px = im.load()
    for y in range(3, 61):
        for x in range(3, 61):
            px[x, y] = WALL if y < 50 else WALL_DARK
    for y in range(6, 33):
        for x in range(5, 47):
            edge = y in (6, 32) or x in (5, 46)
            px[x, y] = WOOD if edge else (BOARD_EDGE if y in (7, 31) or x in (6, 45) else BOARD)
    for i, n in enumerate((28, 22, 32, 18, 25)):
        for x in range(9, 9 + n):
            if (x + i) % 9:   # chalk skips a little
                px[x, 10 + i * 4] = CHALK
    for x in range(8, 44):
        px[x, 33] = WOOD   # the chalk ledge
    o = owl(44)
    im.alpha_composite(o, (60 - o.width, 60 - o.height + 1))
    return im


def main(argv):
    o, i = owl(60), icon()
    alone = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    alone.alpha_composite(o, ((64 - o.width) // 2, 63 - o.height))
    if "--write" in argv:
        os.makedirs(OUT, exist_ok=True)
        alone.save(os.path.join(OUT, "callow_owl.png"))
        i.save(os.path.join(OUT, "callow_icon.png"))
        print("gencallowicon: wrote gfx/apps/callow_owl.png and callow_icon.png")
        return 0
    sheet = Image.new("RGBA", (64 * 8 * 2 + 16, 64 * 8), (250, 248, 244, 255))
    sheet.paste(i.resize((512, 512), Image.NEAREST), (0, 0))
    sheet.alpha_composite(alone.resize((512, 512), Image.NEAREST), (528, 0))
    sheet.save("/tmp/callow_icon_preview.png")
    print("gencallowicon: /tmp/callow_icon_preview.png")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
