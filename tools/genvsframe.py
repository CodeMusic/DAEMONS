#!/usr/bin/env python3
"""The link battle's VS screen (T-810): each side's daemons counted in the battle's own PORT marks (T-524's party row,
tiles 66-69 of healthbox_elements.png) instead of vanilla's balls, in a frame of the TERMINAL's teal.

    python3 tools/genvsframe.py                # report
    python3 tools/genvsframe.py --sheet OUT    # vanilla's beside ours
    python3 tools/genvsframe.py --write

The box's shape and its white are kept: the names' windows are filled to match it.
"""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import daemonslib
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GBA = os.path.join(ROOT, "engineGba")
PNG = "graphics/battle_transitions/vs_frame.png"
#  0 clear, 1 ink, 2 the box; 3-8 the frame, inner rim to outer; 9 lit screen, 10 amber, 11 dead screen, 12 bar, 15 case
PAL = [(0, 255, 0), (65, 65, 65), (255, 255, 255), (197, 246, 222), (115, 205, 189), (90, 123, 123), (41, 65, 65),
       (16, 24, 24), (41, 90, 90), (82, 180, 156), (230, 180, 40), (172, 180, 189), (16, 24, 32), (0, 0, 0), (0, 0, 0),
       (24, 41, 41)]
#  the marks' order in the sheet: tile 1 empty, 2 whole, 3 in a state, 4 down
SRC = [67, 66, 68, 69]
MAP = [{}, {1: 12, 3: 9}, {6: 15, 3: 10}, {4: 11, 1: 12}]


def image():
    im = Image.open(io.BytesIO(daemonslib.upstream(GBA, PNG, binary=True))).copy()
    im.putpalette([c for rgb in PAL for c in rgb] + [0] * 720)
    el = Image.open(os.path.join(GBA, "graphics/battle_interface/healthbox_elements.png"))
    for n, (s, m) in enumerate(zip(SRC, MAP), 1):
        for y in range(8):
            for x in range(8):
                c = el.getpixel((s % (el.width // 8) * 8 + x, s // (el.width // 8) * 8 + y))
                im.putpixel((n % 3 * 8 + x, n // 3 * 8 + y), 2 if c == 0 else 15 if c == 5 else m.get(c, 2))
    return im


def main():
    a = sys.argv[1:]
    im = image()
    if "--sheet" in a:
        v = Image.open(io.BytesIO(daemonslib.upstream(GBA, PNG, binary=True)))
        raw = open(os.path.join(GBA, "graphics/battle_transitions/vs_frame.bin"), "rb").read()
        o = Image.new("RGB", (1460, 480), "white")
        for k, src in enumerate((v, im)):
            rgb, scr = src.convert("RGB"), Image.new("RGB", (240, 160), (40, 48, 56))
            for y in range(20):
                for x in range(30):
                    e = raw[(y * 32 + x) * 2] | raw[(y * 32 + x) * 2 + 1] << 8
                    if y == 7 and 2 <= x < 8:
                        e = 1 + (2, 2, 3, 4, 2, 1)[x - 2] - 1
                    n = e & 1023
                    t = rgb.crop((n % 3 * 8, n // 3 * 8, n % 3 * 8 + 8, n // 3 * 8 + 8))
                    t = t.transpose(0) if e & 1024 else t
                    t = t.transpose(1) if e & 2048 else t
                    for j in range(8):
                        for i in range(8):
                            if t.getpixel((i, j)) != (0, 255, 0):
                                scr.putpixel((x * 8 + i, y * 8 + j), t.getpixel((i, j)))
            o.paste(scr.resize((720, 480), Image.NEAREST), (k * 740, 0))
        o = o.crop((0, 0, 1000, 270)); o.paste(o.crop((740, 0, 1000, 270)), (260, 0)); o = o.crop((0, 0, 520, 270)).resize((1560, 810), Image.NEAREST)
        o.save(a[a.index("--sheet") + 1])
        return 0
    p = os.path.join(GBA, PNG)
    was = Image.open(p)
    if was.tobytes() == im.tobytes() and was.getpalette()[:48] == im.getpalette()[:48]:
        print("  everything is as this makes it")
        return 0
    print("  %s vs_frame.png" % ("wrote" if "--write" in a else "differs:"))
    if "--write" in a:
        im.save(p, bits=4)
    return 0


if __name__ == "__main__":
    sys.exit(main())
