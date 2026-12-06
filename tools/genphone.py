#!/usr/bin/env python3
"""T-628 THE TELEPHONE: a black telephone on the table in the player's house in BLANCHE, the far end of THE WIRE.

    python3 tools/genphone.py            # report, and a preview in the scratch folder
    python3 tools/genphone.py --write    # graphics/object_events/pics/people/telephone.png, and its graphics id

The user, 2026-11-30, by multiple choice (T-628): the companion's nights reach the game through a telephone at home --
pick it up to receive, call out to send (docs/wire-spike.md 3). One 16x16 thing on the table, as vanilla's clipboard:
a black desk telephone, its handset in the cradle, a white dial with a red centre.

Drawn by hand in Python, in npc_white's sixteen colours (black, its greys, white, red), so it shares the house's
palette and slot with MOM and DAD and repaints no one (engine.md trap 17). One frame; it never moves. Its id is a wide
one (T-461), recorded in the recap as the CLIPBOARD, the other thing on a table. Every pixel is DRAFT.
"""
import os, sys
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from genfolk import ensure_rule, PEOPLE, GBA                  # noqa: E402
from gentowns import register_one, GEOM_16x16                 # noqa: E402

PAL = os.path.join(GBA, "graphics/object_events/palettes/npc_white.pal")
OUT = os.path.join(PEOPLE, "telephone.png")
WRITE = "--write" in sys.argv
SCRATCH = os.environ.get("DAEMONS_SCRATCH", "/tmp/genphone")

# npc_white: 9 red, 12 mid grey, 13 dark grey, 14 white, 15 black.
INDEX = {" ": 0, "r": 9, "m": 12, "g": 13, "w": 14, "K": 15}

PHONE = [
    "                ",
    "                ",
    "                ",
    "  KKKKKKKKKKKK  ",    # the handset
    " KgKKKKKKKKKKgK ",
    " KKKmKKKKKKmKKK ",    # where it rests in the cradle
    "  KKKKKKKKKKKK  ",
    " KggggggggggggK ",    # the body, lit along its top
    " KgKKwwwwwwKKgK ",    # the dial
    " KKKwKmKKmKwKKK ",
    " KKKwKKrrKKwKKK ",
    " KKKwKmKKmKwKKK ",
    " KKKKwwwwwwKKKK ",
    "  KKKKKKKKKKKK  ",
    "   gggggggggg   ",    # its shadow on the table
    "                ",
]


def check():
    assert len(PHONE) == 16, len(PHONE)
    for line in PHONE:
        assert len(line) == 16 and not set(line) - set(INDEX), line


def jasc(path):
    lines = open(path, newline="").read().replace("\r\n", "\n").split("\n")
    return [tuple(int(v) for v in l.split()) for l in lines[3:19]]


def image():
    check()
    img = Image.new("P", (16, 16))
    flat = [c for rgb in jasc(PAL) for c in rgb]
    img.putpalette(flat + [0] * (768 - len(flat)))
    px = img.load()
    for y, line in enumerate(PHONE):
        for x, ch in enumerate(line):
            px[x, y] = INDEX[ch]
    return img


def main():
    img = image()
    os.makedirs(SCRATCH, exist_ok=True)
    prev = os.path.join(SCRATCH, "telephone_preview.png")
    img.convert("RGBA").resize((128, 128), 0).save(prev)
    if not WRITE:
        state = "current" if os.path.exists(OUT) and list(img.getdata()) == list(Image.open(OUT).getdata()) else "would write"
        print("genphone: %s %s; preview %s" % (state, os.path.relpath(OUT, GBA), prev))
        return

    img.save(OUT)

    def edit(path, fn):
        p = os.path.join(GBA, path); s = open(p).read(); s2 = fn(s)
        if s2 != s:
            open(p, "w").write(s2)

    register_one(edit, "OBJ_EVENT_GFX_TELEPHONE", "Telephone", "telephone", "OBJ_EVENT_PAL_TAG_NPC_WHITE",
                 "T-628: THE TELEPHONE on the table in the player's house, THE WIRE's far end (tools/genphone.py) -- npc_white, as MOM and DAD",
                 frames=1, slot="PALSLOT_NPC_4", geom=GEOM_16x16, stand_in="OBJ_EVENT_GFX_CLIPBOARD", inanimate=True)
    ensure_rule("telephone.png", 2, 2)
    print("genphone: wrote %s and OBJ_EVENT_GFX_TELEPHONE; preview %s" % (os.path.relpath(OUT, GBA), prev))


if __name__ == "__main__":
    main()
