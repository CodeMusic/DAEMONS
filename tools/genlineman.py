#!/usr/bin/env python3
"""T-626 THE LINEMAN: a crow on BLANCHE's one telephone pole, mending a wire, who asks the player to connect THE WIRE.

    python3 tools/genlineman.py            # report, and a preview in the scratch folder
    python3 tools/genlineman.py --write    # graphics/object_events/pics/people/lineman.png, and his graphics id

The user, 2026-12-04, by multiple choice (T-626): THE LINEMAN, a crow on BLANCHE's telephone pole (docs/wire-spike.md
2). BLANCHE has no pole, so he brings his own: one 16x32 object, the crow standing on the crossarm of a short wooden
pole, two white insulators at its ends. Every person is an animal; this one is simply the bird, black with a purple
sheen, and from the side a loose end of wire in his beak.

Drawn by hand in Python, in npc_green's sixteen colours (black, its purples, its browns, white), so he shares BLANCHE's
old toad's palette and slot and repaints no one (engine.md trap 17). Nine frames like every walking sheet; he never
walks, so the walking frames repeat the standing ones. His id is a wide one (T-461), recorded in the recap as the
LYREBIRD, the other bird. Every pixel is DRAFT.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from genfolk import ensure_rule, sheet, PEOPLE, GBA          # noqa: E402
from gentowns import register_one                             # noqa: E402

PAL = os.path.join(GBA, "graphics/object_events/palettes/npc_green.pal")
OUT = os.path.join(PEOPLE, "lineman.png")
WRITE = "--write" in sys.argv
SCRATCH = os.environ.get("DAEMONS_SCRATCH", "/tmp/genlineman")

# npc_green: 4 brown, 6 tan, 7 dark olive, 12 mid purple, 13 dark purple, 14 white, 15 black.
INDEX = {" ": 0, "b": 4, "t": 6, "d": 7, "m": 12, "p": 13, "w": 14, "K": 15}

#  The pole under every frame: the crossarm (rows 16-17, lit above, dark below) and the post (columns 6-9).
CROSSARM = ["KttttttttttttttK", "KddddddddddddddK"]
POST = ["      KbtK      "] * 13 + ["     KKbtKK     "]

FRONT = [
    "                ",
    "                ",
    "                ",
    "      KKKK      ",
    "     KKKKKK     ",
    "     KwKKwK     ",    # an eye's light each side
    "     KKppKK     ",
    "      KppK      ",    # the beak, down at the middle
    "     KKKKKK     ",
    "    KKmKKmKK    ",
    "    KKpKKpKK    ",
    "   KKKpKKpKKK   ",
    "   KKpKKKKpKK   ",
    "   KKKKKKKKKK   ",
    "    KKKKKKKK    ",
    " w    pp  pp  w ",    # his feet; the insulators
] + CROSSARM + POST

BACK = [
    "                ",
    "                ",
    "                ",
    "      KKKK      ",
    "     KKKKKK     ",
    "     KKmmKK     ",
    "     KKKKKK     ",
    "      KKKK      ",
    "     KKKKKK     ",
    "    KKmKKmKK    ",
    "    KmpKKpmK    ",
    "   KKmpKKpmKK   ",
    "   KKpKKKKpKK   ",
    "   KKKKKKKKKK   ",
    "    KKKKKKKK    ",
    " w     KKKK   w ",    # the tail over the crossarm
    "KttttttKKttttttK",
    "KddddddddddddddK",
] + POST

#  Facing left: the beak leads, and a loose end of the wire he is mending hangs from it.
SIDE = [
    "                ",
    "                ",
    "                ",
    "     KKKK       ",
    "    KKKKKK      ",
    "   KKwKKKK      ",
    " ppKKKKKKK      ",
    " dpKKKKKKK      ",
    " d   KKKKKK     ",
    " d  KKKKKKKK    ",
    "d   KKmmmKKKK   ",
    "d   KKpmmpKKKK  ",
    "d   KKKppKKKKKK ",
    "d    KKKKKKKKKKK",
    "d     KKKKKK  KK",
    "dw     pp       ",
] + CROSSARM + POST


def frames():
    for name, fr in (("front", FRONT), ("back", BACK), ("side", SIDE)):
        assert len(fr) == 32, "%s is %d rows" % (name, len(fr))
        for line in fr:
            assert len(line) == 16 and not set(line) - set(INDEX), (name, line)
    return [FRONT, BACK, SIDE, FRONT, FRONT, BACK, BACK, SIDE, SIDE]


def jasc(path):
    lines = open(path, newline="").read().replace("\r\n", "\n").split("\n")
    return [tuple(int(v) for v in l.split()) for l in lines[3:19]]


def main():
    img = sheet(frames(), INDEX, jasc(PAL))
    os.makedirs(SCRATCH, exist_ok=True)
    prev = os.path.join(SCRATCH, "lineman_preview.png")
    big = img.convert("RGBA").resize((img.width * 8, img.height * 8), 0)
    big.save(prev)
    if not WRITE:
        state = "current" if os.path.exists(OUT) and list(img.getdata()) == list(__import__("PIL.Image").Image.open(OUT).getdata()) else "would write"
        print("genlineman: %s %s; preview %s" % (state, os.path.relpath(OUT, GBA), prev))
        return

    img.save(OUT)

    def edit(path, fn):
        p = os.path.join(GBA, path); s = open(p).read(); s2 = fn(s)
        if s2 != s:
            open(p, "w").write(s2)

    register_one(edit, "OBJ_EVENT_GFX_LINEMAN", "Lineman", "lineman", "OBJ_EVENT_PAL_TAG_NPC_GREEN",
                 "T-626: THE LINEMAN, a crow on his pole in BLANCHE (tools/genlineman.py) -- npc_green, beside the old toad",
                 slot="PALSLOT_NPC_3", stand_in="OBJ_EVENT_GFX_TOWN_CALLOW_LYREBIRD")
    ensure_rule("lineman.png")
    print("genlineman: wrote %s and OBJ_EVENT_GFX_LINEMAN; preview %s" % (os.path.relpath(OUT, GBA), prev))


if __name__ == "__main__":
    main()
