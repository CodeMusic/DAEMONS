#!/usr/bin/env python3
"""The GROVES: hidden places entered through a tree (T-221; docs/school.md 8a).

    python3 tools/gbagrove.py            # report what each grove would add
    python3 tools/gbagrove.py --write    # layout, map, scripts, map group, includes, encounters, the tree

WHAT A GROVE IS, as built. A tree that is not part of any wall -- one standing apart in the open -- answers A: the
screen fades and you are somewhere the map never showed. A tree inside the grove takes you back. Nothing is said
either way. The player can find it blind, by pressing A on the tree that stands alone; REVEAL makes the tree twinkle
(src/reveal.c reads GROVES below from the same table this tool writes), so the driver shows which tree, and is
never the key.

FOURTEEN (the user, 2026-10-01: the table, the families and their names). Seven on the mainland, whose residents are
named in psychology's register, and one on each Sevii island, named in computing's: each world hides the other half.

HOW ONE IS MADE. Two ways:
  crop   THE UNDERTONE, the first: a clearing LIFTED from its own forest's map, with its collision.
  synth  the other thirteen: a clearing drawn in the general tileset's own trees and grass -- a ring of trees, tall
         grass where the residents live, and one tree standing alone in it, the way out. The general tileset is
         every outdoor map's primary, so a synthesised clearing looks like the route it hangs off.
The way IN is a tree that already stands alone (ROUTE 25's bush, FIVE ISLAND's meadow, SIX ISLAND's water path,
THREE ISLAND's berry forest, ROUTE 13's copse) or one PLANTED where the map has open ground: a 2x2 tree, or on a
cramped island a bush. Planting writes the parent's map.bin; check_reach proves no way was closed.

THE FIR IN EVERY GROVE (T-395, the user, 2026-10-09; docs/nexus.md). Every grove holds the singing fir: flat and
washed out (OBJ_EVENT_GFX_SINGING_FIR_DIM) until the band's sheet has given it its key, then the fir itself, and a door
into THE NEXUS. Both stand on one tile, the dim one first and the bright one next (EventScript_SingingFir swaps them
by local id); FLAG_HIDE_FIR_UNKEYED keeps the bright one hidden until then, set on every arrival. Arriving in a grove
also sets its FOUND flag, which is what makes its tree in THE NEXUS an ordinary one (tools/gbanexusmap.py). The flags
are written into include/constants/flags.h here, one per row, so a new grove needs no edit there.

THE FIFTEENTH (T-395, the user, 2026-10-09: "a grove through the fir"), as first planned. The singing fir on the S.S. Anne's empty pier
(T-10) is its door: no tree tile answers A -- the fir's own script goes in, once it sings in key (FLAG_FIR_IN_KEY). A
row with `enter_at` empty is such a grove: its way in is written, and called from the script that owns the door. Who
lives there is the user's (family None: nobody yet, and no encounter table).

THE RESIDENTS. Each grove's encounter table is its family alone (FAMILY below), in both editions. Every one of them
is past the first 151, so -- FireRed's own rule -- its INDEX page shows and it evolves only once the GLOBAL INDEX is
held. That is the user's to keep or lift (T-221).

A LINE CARVED AT EACH ISLAND FIR (T-657, the user 2026-11-30, by multiple choice; DRAFT). The islands' groves speak the
other half's tongue (bible 9.40), so pressing A on an island grove's fir first reads, in words (it is narration), that
something is carved low on the trunk -- then the carved line, in the mirror alphabet (A for Z, the S.S. ANNE painting's
and DAVID's COMPASS's), and nothing translates it. CARVINGS below holds each line held still; the tool mirrors it.
EventScript_SingingFir (THE NEXUS's, tools/gbanexusmap.py) calls EventScript_FirCarving first, which this tool writes
into data/scripts/fir_carvings.inc with each grove's line: one file, so the fir keeps its one script (src/play.c knows
a fir by it) and the mainland's groves are untouched.

    python3 tools/gbagrove.py --engine DIR        # (or T657_ENGINE=DIR) another engine tree than engineGba
"""
import json, os, re, struct, sys

ROOT = os.environ.get("DAEMONS_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
GBA = os.environ.get("T657_ENGINE") or os.path.join(ROOT, "engineGba")
if "--engine" in sys.argv:
    GBA = os.path.abspath(sys.argv[sys.argv.index("--engine") + 1])
WRITE = "--write" in sys.argv

#  The general tileset's own pieces (the primary every outdoor map shares). A tree is 2x2; which corner piece each
#  quarter takes depends on whether a tree stands beside or below it, as the routes draw them.
TREE_TOP = {(True, True): (0x01C, 0x01D), (False, True): (0x01E, 0x01D), (True, False): (0x01C, 0x01F),
            (False, False): (0x01E, 0x01F)}                                     # (tree left, tree right)
TREE_BOT_OVER_TREE = {(True, True): (0x014, 0x015), (False, True): (0x016, 0x015), (True, False): (0x014, 0x017),
                      (False, False): (0x016, 0x017)}
TREE_BOT_OVER_GROUND = {(True, True): (0x024, 0x025), (False, True): (0x026, 0x025), (True, False): (0x024, 0x027),
                        (False, False): (0x026, 0x027)}
LONE_TREE = (0x01E, 0x01F, 0x026, 0x027)                                        # top-left, top-right, bottom-left, -right
CHANNEL_ROCK = (0x110, 0x111, 0x118, 0x119)                                     # T-434: a rock in a surfable channel
BUSH = 0x005

#  T-337 (the user, 2026-10-01): A GROVE'S TREE IS SUBTLY NOT LIKE THE OTHERS. Where an ordinary tree's trunk has two
#  bark notches, a grove's has one dark slot -- a little door; a grove's bush has a small dark gap at its foot. Enough
#  that someone could learn the pattern, little enough to walk past (T-297: findable blind first, REVEAL only makes it
#  plain). Drawn in the tileset's own colours into general tiles nothing outdoor uses, as four metatiles in slots the
#  general tileset left empty. FIXED 2026-10-02, found by PLAYING it (the theatre, ROUTE 24): the door was first drawn
#  into 462 and the bush's foot into 463, which no outdoor METATILE uses -- but 416..463 is where the general set's
#  water animation writes in VRAM every few frames, so in the game the tell was striped blue water. A decoded sheet
#  cannot see this (engine.md trap 39). Now 626 and 637, which no metatile of the general set or of any secondary it
#  pairs with references, and no animation touches; check_tell_tiles() refuses any other kind of choice.
#  The tile: (the tile it is drawn from, {(x, y): colour index}).
TELL_TILES = {626: (0x57, {(7, 0): 6, (7, 1): 6, (7, 2): 6, (7, 3): 6}),            # the trunk: the notches, one slot
              637: (0x1C, {(6, 4): 15, (7, 4): 15, (6, 5): 15, (7, 5): 15}),        # the bush's foot, left half
              597: (0x1D, {(0, 4): 15, (1, 4): 15, (0, 5): 15, (1, 5): 15}),        # and right half
              #  SIX ISLAND's door is a rock in the water, the general set's own (0x212..0x21B): a small dark cave-mouth
              #  on the seam of its lower half, in its darkest grey (0x1A6 is the lower half's left, 0x1A7 its right,
              #  neither mirrored: the seam is the right edge of one and the left edge of the other)
              605: (0x1A6, {(x, y): 11 for x in (6, 7) for y in (4, 5, 6)}),
              620: (0x1A7, {(x, y): 11 for x in (0, 1) for y in (4, 5, 6)})}
#  The metatile: plain one -> (its grove twin, {tile it uses: tile the twin uses}). Flip and palette bits carry over.
TELL = {0x026: (553, {0x57: 626}), 0x027: (554, {0x57: 626}), 0x025: (555, {0x57: 626}), BUSH: (556, {0x1C: 637, 0x1D: 597}),
        0x21A: (557, {0x1A6: 605}), 0x21B: (558, {0x1A7: 620}),                   # the rock's lower half
        #  T-434: the CHANNEL's rock, the same rock drawn on its own rounded patch of deep water (the outer sea's
        #  0x21A/0x21B sit on a square one, which reads as a hole cut in the channel). Two slots past the last twin,
        #  which only Emerald's unused SS TIDAL layouts (no map) name.
        0x118: (559, {0x1A6: 605}), 0x119: (560, {0x1A7: 620})}

#  The three doors that are their own area's art (T-337, second pass): VIRIDIAN FOREST's and the BERRY FOREST's big round
#  tree (one drawing, two palettes) gets the same little door down its stub of a trunk (tile 84, the hollow's darkest
#  brown, mirrored as the trunk is), in a tile its own tileset
#  leaves unused, as a metatile past the set's last. Secondary tiles are numbered from 0x280 in a metatile; a swap may
#  also name a QUARTER ("at", n) where a tile repeats inside the metatile. (SIX ISLAND's rock is the general set's own,
#  so its tell is in TELL above.)
SECONDARY_TELL = {
    "gTileset_ViridianForest": ("secondary/viridian_forest",
                                {10: (84, {(7, 1): 8, (7, 2): 8, (7, 3): 8})},
                                {0x2A4: (0x2AB, {0x2D4: 0x28A})}),
    "gTileset_BerryForest":    ("secondary/berry_forest",
                                {10: (84, {(7, 1): 8, (7, 2): 8, (7, 3): 8})},
                                {0x2A4: (0x2AA, {0x2D4: 0x28A})}),
}


#  The general set's VRAM animations (src/tileset_anims.c): flowers at 508, water and its land edge at 416 (48 tiles),
#  the sand edge at 464 (18). A tile drawn into any of these is overwritten in the game every few frames.
GENERAL_ANIMATED = set(range(416, 416 + 48)) | set(range(464, 464 + 18)) | set(range(508, 508 + 4))


def check_tell_tiles():
    """Refuse a general tell tile that an animation overwrites, or that a metatile other than our own twins uses."""
    import json
    bad = [t for t in TELL_TILES if t in GENERAL_ANIMATED]
    twins = {twin - 0 for twin, _ in TELL.values()}
    layouts = json.load(open(os.path.join(GBA, "data/layouts/layouts.json")))["layouts"]
    secs = {l["secondary_tileset"] for l in layouts if l.get("primary_tileset") == "gTileset_General"}
    paths = [("general", os.path.join(GBA, "data/tilesets/primary/general/metatiles.bin"))]
    folders = {f.replace("_", ""): f for f in os.listdir(os.path.join(GBA, "data/tilesets/secondary"))}
    for sym in secs:
        f = folders.get(sym[len("gTileset_"):].lower())
        if f:
            paths.append((sym, os.path.join(GBA, "data/tilesets/secondary", f, "metatiles.bin")))
    for who, p in paths:
        b = open(p, "rb").read()
        for m in range(len(b) // 16):
            if who == "general" and m in twins:
                continue
            for e in struct.unpack_from("<8H", b, m * 16):
                if (e & 0x3FF) in TELL_TILES:
                    bad.append("%d (metatile %s of %s)" % (e & 0x3FF, hex(m), who))
    if bad:
        raise SystemExit("  refused: tell tiles that something else draws over: %s" % ", ".join(map(str, sorted(set(bad), key=str))))


def tell_tables():
    """(tileset dir, metatile base, {new tile: (drawn from, edits)}, {plain: (twin, swap)}) for every set with a tell."""
    yield "primary/general", 0, TELL_TILES, TELL
    for d, tiles, metas in SECONDARY_TELL.values():
        yield d, 0x280, tiles, metas


def tell_for(layout):
    """{plain metatile: its grove twin} for a layout's own two tilesets."""
    table = {base: twin for base, (twin, _) in TELL.items()} if layout["primary_tileset"] == "gTileset_General" else {}
    sec = SECONDARY_TELL.get(layout["secondary_tileset"])
    if sec:
        table.update({base: twin for base, (twin, _) in sec[2].items()})
    return table


def ensure_tell():
    """What each tileset needs for the tell, and writes it with --write. Returns what is (or was) missing."""
    from PIL import Image
    check_tell_tiles()
    todo = []
    for sub, base0, tiles, metas in tell_tables():
        d = os.path.join(GBA, "data/tilesets", sub)
        mine = []
        im = Image.open(os.path.join(d, "tiles.png"))
        px, tw = im.load(), im.width // 8
        for tid, (src, edits) in tiles.items():
            want = {(i, j): edits.get((i, j), px[(src % tw) * 8 + i, (src // tw) * 8 + j]) for i in range(8) for j in range(8)}
            if any(px[(tid % tw) * 8 + i, (tid // tw) * 8 + j] != v for (i, j), v in want.items()):
                mine.append("tile %d drawn" % tid)
                for (i, j), v in want.items():
                    px[(tid % tw) * 8 + i, (tid // tw) * 8 + j] = v
        meta = bytearray(open(os.path.join(d, "metatiles.bin"), "rb").read())
        attr = bytearray(open(os.path.join(d, "metatile_attributes.bin"), "rb").read())
        for base, (twin, swap) in metas.items():
            b, t = base - base0, twin - base0
            if len(meta) < (t + 1) * 16:                               # a twin past the set's last metatile
                meta += bytes((t + 1) * 16 - len(meta))
                attr += bytes((t + 1) * 4 - len(attr))
            ents = struct.unpack_from("<8H", meta, b * 16)
            new = struct.pack("<8H", *[(e & ~0x3FF) | swap.get(("at", k), swap.get(e & 0x3FF, e & 0x3FF))
                                       for k, e in enumerate(ents)])
            if meta[t * 16:t * 16 + 16] != new or attr[t * 4:t * 4 + 4] != attr[b * 4:b * 4 + 4]:
                mine.append("metatile %s (%s's twin)" % (hex(twin), hex(base)))
                meta[t * 16:t * 16 + 16] = new
                attr[t * 4:t * 4 + 4] = attr[b * 4:b * 4 + 4]
        if WRITE and mine:
            im.save(os.path.join(d, "tiles.png"), bits=4)
            open(os.path.join(d, "metatiles.bin"), "wb").write(meta)
            open(os.path.join(d, "metatile_attributes.bin"), "wb").write(attr)
        todo += ["%s: %s" % (sub.split("/")[1], m) for m in mine]
    return todo


def mark_doors(raw, W, cells, table):
    """RAW with each cell's plain tree, bush or rock turned into its grove twin (TABLE from tell_for)."""
    raw = bytearray(raw)
    for cx, cy in cells:
        old = struct.unpack_from("<H", raw, (cy * W + cx) * 2)[0]
        if (old & 0x3FF) in table:
            struct.pack_into("<H", raw, (cy * W + cx) * 2, (old & ~0x3FF) | table[old & 0x3FF])
    return bytes(raw)


def unmark_doors(raw, W, cells, table):
    """RAW with each cell's grove twin turned back into its plain tree, bush or rock: a door that moved (T-434), so
    the tell is not left on a tree, or a rock, that no longer leads anywhere."""
    back = {twin: base for base, twin in table.items()}
    raw = bytearray(raw)
    for cx, cy in cells:
        old = struct.unpack_from("<H", raw, (cy * W + cx) * 2)[0]
        if (old & 0x3FF) in back:
            struct.pack_into("<H", raw, (cy * W + cx) * 2, (old & ~0x3FF) | back[old & 0x3FF])
    return bytes(raw)
GRASS = ((0x008, 0x009), (0x010, 0x011))                                        # even rows, odd rows
TALL = 0x00D
COLLIDE = 0x0C00
ELEVATION = 0x3000                                                              # the routes' ground, elevation 3

#  The clearing, in 2x2 cells: T a tree, . grass, g tall grass, X the lone tree that leads out, a where you arrive.
CLEARING = [
    "TTTTTTTT",
    "T......T",
    "T..X...T",
    "Tgg..ggT",
    "Tgg.agg T".replace(" ", ""),
    "TTggggTT",
    "TTTTTTTT",
]

#  name, parent, how in, the way in (bg_events), where you stand after leaving, what lives there.
#    plant  ("tree", x, y) a 2x2 at (x,y)..(x+1,y+1), or ("bush", x, y); None where a tree already stands alone;
#           ("rock", x, y) a 2x2 rock in surfable water (T-434), its lower half the door, reached by Surf
#    unmark cells where a door USED to be: their twin goes back to the plain metatile (T-434)
GROVES = [
    dict(name="ViridianForest_Grove", parent="ViridianForest", parent_layout="LAYOUT_VIRIDIAN_FOREST",
         crop=(38, 39, 16, 17), enter_at=[(30, 57)], back_to=(30, 58), arrive=(4, 6), tell_at=[(29, 57)], fir=(10, 4),
         leave_at=[(7, 3), (8, 3), (9, 3)], family="KECLEON", levels=(6, 9)),
    dict(name="Route25_Grove", parent="Route25", synth=True, plant=None,
         enter_at=[(18, 5)], back_to=(18, 6), family="RALTS", levels=(12, 16)),
    dict(name="Route1_Grove", parent="Route1", synth=True, plant=("tree", 4, 7),
         enter_at=[(4, 8), (5, 8)], back_to=(4, 9), family="SPOINK", levels=(4, 7)),
    dict(name="Route24_Grove", parent="Route24", synth=True, plant=("tree", 6, 11),
         enter_at=[(6, 12), (7, 12)], back_to=(6, 13), family="MEDITITE", levels=(12, 16)),
    dict(name="Route8_Grove", parent="Route8", synth=True, plant=("tree", 63, 8),
         enter_at=[(63, 9), (64, 9)], back_to=(63, 10), family="DUSKULL", levels=(20, 24)),
    dict(name="Route11_Grove", parent="Route11", synth=True, plant=("tree", 55, 3),
         enter_at=[(55, 4), (56, 4)], back_to=(55, 5), family="SLAKOTH", levels=(14, 18)),
    dict(name="Route13_Grove", parent="Route13", synth=True, plant=None,
         enter_at=[(44, 10), (45, 10)], back_to=(44, 11), family="SHUPPET", levels=(24, 28)),
    dict(name="FiveIsland_Meadow_Grove", parent="FiveIsland_Meadow", synth=True, plant=None,
         enter_at=[(17, 14), (18, 14)], back_to=(17, 15), family="BELDUM", levels=(40, 44)),
    #  T-434 (the user, 2026-10-21): the door was vanilla's sea rock at (21,32), outside the rock wall on outer sea
    #  that joins only GREEN PATH's top strip -- unreachable in play, and THE NEXUS's door 12 stranded you there. Now a
    #  rock planted in the channel the WATER PATH is, at its north end; the old rock is a plain one again.
    dict(name="SixIsland_WaterPath_Grove", parent="SixIsland_WaterPath", synth=True, plant=("rock", 11, 37),
         enter_at=[(11, 38), (12, 38)], back_to=(11, 39), unmark=[(21, 33), (22, 33)],
         family="NOSEPASS", levels=(42, 46)),
    dict(name="ThreeIsland_BerryForest_Grove", parent="ThreeIsland_BerryForest", synth=True, plant=None,
         enter_at=[(14, 9), (15, 9), (16, 9)], back_to=(15, 10), family="GULPIN", levels=(38, 42)),
    dict(name="OneIsland_Grove", parent="OneIsland", synth=True, plant=("bush", 16, 10),
         enter_at=[(16, 10)], back_to=(16, 11), family="WURMPLE", levels=(35, 39)),
    dict(name="TwoIsland_Grove", parent="TwoIsland", synth=True, plant=("tree", 35, 4),
         enter_at=[(35, 5), (36, 5)], back_to=(35, 6), family="CASTFORM", levels=(36, 40)),
    dict(name="FourIsland_Grove", parent="FourIsland", synth=True, plant=("tree", 10, 16),
         enter_at=[(10, 17), (11, 17)], back_to=(10, 18), family="NINCADA", levels=(40, 44)),
    dict(name="SevenIsland_Grove", parent="SevenIsland", synth=True, plant=("bush", 3, 10),
         enter_at=[(3, 10)], back_to=(3, 11), family="BALTOY", levels=(44, 48)),
    #  T-395: the fir's door -- now THE NEXUS (the user, 2026-10-09), its own design (docs/nexus.md), not a row here yet.
]

#  Who lives in each grove: (species, share of the twelve slots, levels above the grove's floor). A family's later
#  forms live there too where they are old enough to, so a player without the GLOBAL INDEX can still meet them.
FAMILY = {
    "KECLEON":  [("SPECIES_KECLEON", 12, 0)],
    "RALTS":    [("SPECIES_RALTS", 10, 0), ("SPECIES_KIRLIA", 2, 6)],
    "SPOINK":   [("SPECIES_SPOINK", 12, 0)],
    "MEDITITE": [("SPECIES_MEDITITE", 12, 0)],
    "DUSKULL":  [("SPECIES_DUSKULL", 12, 0)],
    "SLAKOTH":  [("SPECIES_SLAKOTH", 9, 0), ("SPECIES_VIGOROTH", 3, 4)],
    "SHUPPET":  [("SPECIES_SHUPPET", 12, 0)],
    "BELDUM":   [("SPECIES_BELDUM", 7, 0), ("SPECIES_METANG", 5, 0)],
    "NOSEPASS": [("SPECIES_NOSEPASS", 12, 0)],
    "GULPIN":   [("SPECIES_GULPIN", 7, 0), ("SPECIES_SWALOT", 5, 0)],
    "WURMPLE":  [("SPECIES_WURMPLE", 4, 0), ("SPECIES_SILCOON", 2, 0), ("SPECIES_CASCOON", 2, 0),
                 ("SPECIES_BEAUTIFLY", 2, 0), ("SPECIES_DUSTOX", 2, 0)],
    "CASTFORM": [("SPECIES_CASTFORM", 12, 0)],
    "NINCADA":  [("SPECIES_NINCADA", 7, 0), ("SPECIES_NINJASK", 5, 0)],
    "BALTOY":   [("SPECIES_BALTOY", 7, 0), ("SPECIES_CLAYDOL", 5, 0)],
}
RATE = 20

#  Doors that are not a grove's row but are found the same way, so REVEAL twinkles them too: (the way in, the way out).
#  T-417 (the user, 2026-10-18): BREATHVERSE, the islet where CONTEXT's FLUTE lies -- in by ROUTE 2's lone palm, out by
#  the islet's own (tools/gbabreathverse.py builds it; it is not one of the fourteen, so it has no row above).
OTHER_DOORS = [("Route2_EventScript_Breathverse", "Breathverse_EventScript_Leave")]

#  T-585 THE GARDEN OF ECHOES (the user, 2026-11-17, by multiple choice: "A, the three at the fir"; vision 3.4; the
#  game lane's pick of grove, 2026-11-18): three animals at ROUTE 24's grove fir, there only once the fir is in its key.
#  Their scripts and words are the engine's data/scripts/garden_of_echoes.inc, the sprites tools/gengarden.py's. This
#  tool writes what is the grove's: the objects below, after every other (so the fir is 1 and 2 and the LARK 3, as
#  EventScript_SingingFir and the garden's own local ids expect), and two hooks in its map scripts -- the arrival, which
#  decides every hide flag, and the frame table that plays the hare's one visit. Positions: the fir stands at (11,3); the
#  cairn at its foot on the left, the magpie beside the cairn; the mole across the clearing, its sheaf beside it; the
#  hare on the fir's right, and its tracks down the east side where it hopped out, on bare ground above the grass.
GARDEN_GROVE = "Route24_Grove"
_garden = lambda gfx, x, y, move, script, flag: {
    "type": "object", "graphics_id": gfx, "x": x, "y": y, "elevation": 3, "movement_type": move,
    "movement_range_x": 0, "movement_range_y": 0, "trainer_type": "TRAINER_TYPE_NONE",
    "trainer_sight_or_berry_tree_id": "0", "script": script, "flag": flag}
GARDEN_OBJECTS = [                                                                      # local ids 4..10
    _garden("OBJ_EVENT_GFX_GARDEN_HARE", 12, 3, "MOVEMENT_TYPE_FACE_LEFT", "EventScript_Garden_Nothing", "FLAG_HIDE_GARDEN_HARE"),
    _garden("OBJ_EVENT_GFX_GARDEN_MAGPIE", 9, 3, "MOVEMENT_TYPE_FACE_DOWN", "EventScript_Garden_Magpie", "FLAG_HIDE_GARDEN"),
    _garden("OBJ_EVENT_GFX_GARDEN_STONES", 10, 3, "MOVEMENT_TYPE_FACE_DOWN", "EventScript_Garden_Cairn", "FLAG_HIDE_GARDEN"),
    _garden("OBJ_EVENT_GFX_GARDEN_MOLE", 3, 3, "MOVEMENT_TYPE_FACE_DOWN", "EventScript_Garden_Mole", "FLAG_HIDE_GARDEN"),
    _garden("OBJ_EVENT_GFX_GARDEN_SHEAF", 4, 3, "MOVEMENT_TYPE_FACE_DOWN", "EventScript_Garden_Nothing", "FLAG_HIDE_GARDEN"),
    _garden("OBJ_EVENT_GFX_GARDEN_STONES", 13, 4, "MOVEMENT_TYPE_FACE_UP", "EventScript_Garden_Nothing", "FLAG_HIDE_GARDEN_TRACKS"),
    _garden("OBJ_EVENT_GFX_GARDEN_STONES", 13, 5, "MOVEMENT_TYPE_FACE_UP", "EventScript_Garden_Nothing", "FLAG_HIDE_GARDEN_TRACKS"),
]

#  T-657 (DRAFT): the line carved low on each island fir's trunk, held still; the game prints it mirrored (mirror()).
#  Each is about the grove's family and what it stands for (docs/school.md, *Fourteen families*), as fable, never named.
CARVINGS = {
    "OneIsland_Grove": "ONE SEED, TWO WAYS.",                              # WURMPLE: the random seed
    "TwoIsland_Grove": "SAME TREE, EVERY WEATHER.",                        # CASTFORM: context, not the weights
    "ThreeIsland_BerryForest_Grove": "IT ATE THE BOOK WHOLE.",             # GULPIN: memorising, not learning
    "FourIsland_Grove": "ONE SMALL MARK, AND IT SAW A FIR.",               # NINCADA: an adversarial example
    "FiveIsland_Meadow_Grove": "FOUR VOICES, ONE ANSWER.",                 # BELDUM: an ensemble
    "SixIsland_WaterPath_Grove": "EVERY STEP A LITTLE DOWNHILL.",          # NOSEPASS: the gradient
    "SevenIsland_Grove": "SHAPED FROM CLAY NOBODY SEES.",                  # BALTOY: latent space
}
CARVED_INTRO = "Something is carved low on the trunk."
CARVINGS_INC = "data/scripts/fir_carvings.inc"


def mirror(s):
    """The mirror alphabet: A for Z, B for Y ... Punctuation and spaces stay."""
    return "".join(chr(ord("Z") - (ord(c) - ord("A"))) if "A" <= c <= "Z" else c for c in s)


def carvings_inc():
    """data/scripts/fir_carvings.inc: EventScript_FirCarving, which EventScript_SingingFir calls first, and each line."""
    import fontwidth
    w, cm = fontwidth.font(GBA)
    for line in [CARVED_INTRO] + [mirror(v) for v in CARVINGS.values()]:
        px = sum(w[cm[c]] for c in line)
        assert px <= 208, "fir carving %r is %dpx, past the 208px box" % (line, px)
    rows = {g["name"]: g for g in GROVES}
    out = ["@ T-657, DRAFT: a line carved low on each island grove's fir, in the mirror alphabet (bible 9.40).",
           "@ tools/gbagrove.py writes this file (DAEMONS); EventScript_SingingFir calls EventScript_FirCarving first.",
           "EventScript_FirCarving::",
           "\tspecial Compass_CurrentMap"]
    for name in CARVINGS:
        out.append("\tgoto_if_eq VAR_RESULT, %s, %s_EventScript_Carving" % (map_const(rows[name]), name))
    out += ["\treturn", ""]
    for name in CARVINGS:
        out += ["%s_EventScript_Carving::" % name, "\tmsgbox %s_Text_Carving" % name, "\treturn", ""]
    for name, plain in CARVINGS.items():
        out += ["%s_Text_Carving::" % name,
                '\t.string "%s\\p"' % CARVED_INTRO, '\t.string "%s$"' % mirror(plain), ""]
    return "\n".join(out)


def ensure_carvings():
    """T-657: the carvings' file and its include. Returns what is (or was) missing."""
    todo = []
    p = os.path.join(GBA, CARVINGS_INC)
    text = carvings_inc()
    if not os.path.exists(p) or open(p).read() != text:
        todo.append("the fir carvings (%s)" % CARVINGS_INC)
        if WRITE:
            open(p, "w").write(text)
    ep = os.path.join(GBA, "data/event_scripts.s")
    ev = open(ep).read()
    inc = '\t.include "%s"   @ T-657: a line carved at each island fir\n' % CARVINGS_INC
    if inc not in ev:
        todo.append("its include in event_scripts.s")
        anchor = '\t.include "data/scripts/garden_of_echoes.inc"   @ T-585: the three at ROUTE 24\'s grove fir\n'
        assert anchor in ev, "event_scripts.s: no garden_of_echoes include to follow"
        if WRITE:
            open(ep, "w").write(ev.replace(anchor, anchor + inc, 1))
    return todo


FIR_SYNTH = (11, 3)                                     # the fir in a drawn clearing: row 1's open ground, right of the way out
FLAG_BASE = 0x110                                       # FLAG_<GROVE>_FOUND, DAEMONS_FLAGS_START + 0x110 up, in GROVES order


def grove_music(name, parents):
    """T-408: a grove plays its universe's own song once tools/gengrovemusic.py has made its slot (MUS_GROVE_<X> in
    songs.h); until then, its parent's. Read here so a --write of this tool never puts the parent's music back."""
    import gengrovemusic
    u = next((u for u, g in gengrovemusic.GROVES.items() if g[0] == name), None)
    const = "MUS_GROVE_%s" % u if u else None
    songs = open(os.path.join(GBA, "include/constants/songs.h")).read()
    return const if const and re.search(r"^#define\s+%s\b" % const, songs, re.M) else parents


def found_flag(mapc):
    return "FLAG_%s_FOUND" % mapc[4:]


def fir_of(g):
    """Where the grove's fir stands; the player arriving from THE NEXUS stands one below it, facing it."""
    return g.get("fir", FIR_SYNTH)


def map_const(g):
    """The grove's MAP_ constant, as main() names it (T-395: from the parent's own id)."""
    pm = load("data/maps/%s/map.json" % g["parent"])
    return pm["id"] + "_GROVE" if g["name"] == g["parent"] + "_Grove" else const(g["name"])


def flags_block():
    lines = ["//  BEGIN gbagrove -- T-395: each grove once arrived in, so its tree in THE NEXUS is an ordinary one",
             "//  (tools/gbagrove.py writes this block; tools/gbanexusmap.py reads it)."]
    for k, g in enumerate(GROVES):
        lines.append("#define %-40s (DAEMONS_FLAGS_START + 0x%X)" % (found_flag(map_const(g)), FLAG_BASE + k))
    return "\n".join(lines + ["//  END gbagrove"]) + "\n"


def ensure_flags():
    p = os.path.join(GBA, "include/constants/flags.h")
    t = open(p).read()
    blk = flags_block()
    m = re.search(r"//  BEGIN gbagrove.*?//  END gbagrove\n", t, re.S)
    new = t[:m.start()] + blk + t[m.end():] if m else t.replace("#define DAEMONS_FLAGS_COUNT", blk + "\n#define DAEMONS_FLAGS_COUNT", 1)
    if new != t and WRITE:
        open(p, "w").write(new)
    return [] if new == t else ["the FOUND flags in flags.h"]


def load(p):
    return json.load(open(os.path.join(GBA, p)))


def save_json(p, d):
    open(os.path.join(GBA, p), "w").write(json.dumps(d, indent=2) + "\n")


def const(name):
    return "MAP_" + re.sub(r"(?<!^)(?=[A-Z])", "_", name).upper().replace("__", "_")


def synth_clearing():
    """The clearing's map.bin, the cell of the tree that leads out, and where you arrive."""
    rows = [r.ljust(8, "T") for r in CLEARING]
    ch, cw = len(rows), len(rows[0])
    W, H = cw * 2, ch * 2
    tree = lambda c, r: not (0 <= c < cw and 0 <= r < ch) or rows[r][c] in "TX"
    grid = [[0] * W for _ in range(H)]
    out = arrive = None
    for r in range(ch):
        for c in range(cw):
            k = rows[r][c]
            x, y = 2 * c, 2 * r
            if k == "X":
                tl, tr, bl, br = LONE_TREE[:2] + tuple(TELL[m][0] for m in LONE_TREE[2:])   # T-337
                out = (x, y)
                for (dx, dy), m in zip(((0, 0), (1, 0), (0, 1), (1, 1)), (tl, tr, bl, br)):
                    grid[y + dy][x + dx] = m | COLLIDE | ELEVATION
            elif k == "T":
                lr = (tree(c - 1, r) and rows[r][c - 1] != "X" if c > 0 else True,
                      tree(c + 1, r) and rows[r][c + 1] != "X" if c + 1 < cw else True)
                below = tree(c, r + 1) and (r + 1 >= ch or rows[r + 1][c] != "X")
                top = TREE_TOP[lr]
                bot = (TREE_BOT_OVER_TREE if below else TREE_BOT_OVER_GROUND)[lr]
                for dx in (0, 1):
                    grid[y][x + dx] = top[dx] | COLLIDE | ELEVATION
                    grid[y + 1][x + dx] = bot[dx] | COLLIDE | ELEVATION
            else:
                for dy in (0, 1):
                    for dx in (0, 1):
                        m = TALL if k == "g" else GRASS[(y + dy) % 2][(x + dx) % 2]
                        grid[y + dy][x + dx] = m | ELEVATION
                if k == "a":
                    arrive = (x, y)
    raw = b"".join(struct.pack("<H", v) for row in grid for v in row)
    return raw, W, H, out, arrive


def plant(parent_layout, how):
    """The parent's map.bin with a tree or a bush planted; None if it already stands there."""
    path = os.path.join(GBA, parent_layout["blockdata_filepath"])
    raw = bytearray(open(path, "rb").read())
    W = parent_layout["width"]
    kind, x, y = how
    cells = [((x, y), BUSH)] if kind == "bush" else \
        [((x + dx, y + dy), m) for (dx, dy), m in zip(((0, 0), (1, 0), (0, 1), (1, 1)),
                                                      CHANNEL_ROCK if kind == "rock" else LONE_TREE)]
    changed = False
    for (cx, cy), base in cells:
        m = TELL[base][0] if base in TELL else base                             # T-337: a grove's tree, not a plain one
        old = struct.unpack_from("<H", raw, (cy * W + cx) * 2)[0]
        new = (old & 0xF000) | COLLIDE | m
        if old != new:
            assert not (old >> 10) & 3 or (old & 0x3FF) in (m, base), "%s: (%d,%d) is not open ground" % (path, cx, cy)
            struct.pack_into("<H", raw, (cy * W + cx) * 2, new)
            changed = True
    return (path, bytes(raw)) if changed else None


def family_table(g, label):
    lo, hi = g["levels"]
    mons = []
    for species, share, up in FAMILY[g["family"]]:
        for k in range(share):
            mn = lo + up + (k % 3)
            mons.append({"min_level": mn, "max_level": min(mn + 1, hi + up), "species": species})
    assert len(mons) == 12, g["name"]
    return {"map": const(g["name"]), "base_label": label, "land_mons": {"encounter_rate": RATE, "mons": mons}}


def main():
    layouts = load("data/layouts/layouts.json")
    groups = load("data/maps/map_groups.json")
    wild = load("src/data/wild_encounters.json")
    changes = ensure_tell()
    print("  the tell (T-337): %s" % ("; ".join(changes) if changes else "drawn, nothing to do"))
    flag_todo = ensure_flags()
    carve_todo = ensure_carvings()      # T-657: before event_scripts.s is read below, so its include is kept
    print("  the fir carvings (T-657): %s" % ("; ".join(carve_todo) + (" -- written" if WRITE else "") if carve_todo else "current"))
    changes += carve_todo
    events = open(os.path.join(GBA, "data/event_scripts.s")).read()
    print("  the FOUND flags: %s" % ("written" if flag_todo and WRITE else "would change" if flag_todo else "current"))
    changes += flag_todo
    planted = []
    for g in GROVES:
        name, parent = g["name"], g["parent"]
        pm = load("data/maps/%s/map.json" % parent)
        #  the names, from the parent's own map.json id (T-395: SSAnne is MAP_SSANNE_..., which const() would split)
        parentc = pm["id"]
        mapc = parentc + "_GROVE" if name == parent + "_Grove" else const(name)
        lay_id = "LAYOUT_" + mapc[4:]
        pl = next(l for l in layouts["layouts"] if l.get("id") == g.get("parent_layout", pm["layout"]))
        W = pl["width"]
        if g.get("synth"):
            crop, w, h, (ox, oy), arrive = synth_clearing()
            leave_at = [(ox, oy + 1), (ox + 1, oy + 1)]
        else:
            raw = open(os.path.join(GBA, pl["blockdata_filepath"]), "rb").read()
            x0, y0, w, h = g["crop"]
            crop = b"".join(raw[((y0 + y) * W + x0) * 2:((y0 + y) * W + x0 + w) * 2] for y in range(h))
            arrive, leave_at = g["arrive"], g["leave_at"]
            crop = mark_doors(crop, w, leave_at, tell_for(pl))                  # T-337: the way out carries it too
        ax, ay = arrive
        assert (struct.unpack_from("<H", crop, (ay * w + ax) * 2)[0] >> 10) & 3 == 0, "%s: the arrival cell is blocked" % name
        assert any((struct.unpack_from("<H", crop, ((ly + 1) * w + lx) * 2)[0] >> 10) & 3 == 0 for (lx, ly) in leave_at), \
            "%s: nobody can stand below the way out" % name
        if g.get("plant"):
            p = plant(pl, g["plant"])
            if p:
                planted.append(p)
        #  the tree stands where the player will press A, and the player can stand below it
        praw = dict(planted).get(os.path.join(GBA, pl["blockdata_filepath"])) or \
            open(os.path.join(GBA, pl["blockdata_filepath"]), "rb").read()
        ppath = os.path.join(GBA, pl["blockdata_filepath"])
        marked = mark_doors(unmark_doors(praw, W, g.get("unmark", []), tell_for(pl)),       # T-434: a door that moved
                            W, g["enter_at"] + g.get("tell_at", []), tell_for(pl))   # T-337 (tell_at: the trunk,
        #  where the door's event stands on another cell of the tree, as VIRIDIAN FOREST's does)
        if marked != praw:
            planted = [p for p in planted if p[0] != ppath] + [(ppath, marked)]
            praw = marked
        bx, by = g["back_to"]
        assert not (struct.unpack_from("<H", praw, (by * W + bx) * 2)[0] >> 10) & 3, "%s: back_to is blocked" % name
        if g.get("plant"):
            for ex, ey in g["enter_at"]:
                assert (struct.unpack_from("<H", praw, (ey * W + ex) * 2)[0] >> 10) & 3, "%s: (%d,%d) is no tree" % (name, ex, ey)

        ldir = "data/layouts/%s" % name
        entry = {"id": lay_id, "name": name + "_Layout", "width": w, "height": h,
                 "border_width": pl["border_width"], "border_height": pl["border_height"],
                 "primary_tileset": pl["primary_tileset"], "secondary_tileset": pl["secondary_tileset"],
                 "border_filepath": ldir + "/border.bin", "blockdata_filepath": ldir + "/map.bin"}
        have_layout = any(l.get("id") == lay_id for l in layouts["layouts"])
        mdir = "data/maps/%s" % name
        fx, fy = fir_of(g)
        assert (struct.unpack_from("<H", crop, (fy * w + fx) * 2)[0] >> 10) & 3 == 0 and \
            (struct.unpack_from("<H", crop, ((fy + 1) * w + fx) * 2)[0] >> 10) & 3 == 0, "%s: the fir's tile or the one below is blocked" % name
        fir = lambda gfx, flag: {"type": "object", "graphics_id": gfx, "x": fx, "y": fy, "elevation": 3,
                                 "movement_type": "MOVEMENT_TYPE_NONE", "movement_range_x": 0, "movement_range_y": 0,
                                 "trainer_type": "TRAINER_TYPE_NONE", "trainer_sight_or_berry_tree_id": "0",
                                 "script": "EventScript_SingingFir", "flag": flag}
        mapjson = {
            "id": mapc, "name": name, "layout": lay_id, "music": grove_music(name, pm["music"]),
            "region_map_section": pm["region_map_section"], "requires_flash": False, "weather": pm["weather"],
            "map_type": pm["map_type"], "allow_cycling": pm["allow_cycling"], "allow_escaping": pm["allow_escaping"],
            "allow_running": pm["allow_running"], "show_map_name": False, "floor_number": 0,
            "battle_scene": pm["battle_scene"], "connections": None, "warp_events": [],
            #  T-395: the fir before the key, then the fir (the script swaps them by local id: keep them first, in order)
            "object_events": [fir("OBJ_EVENT_GFX_SINGING_FIR_DIM", "FLAG_FIR_IN_KEY"),
                              fir("OBJ_EVENT_GFX_SINGING_FIR", "FLAG_HIDE_FIR_UNKEYED")],
            "coord_events": [],
            "bg_events": [{"type": "sign", "x": lx, "y": ly, "elevation": 0, "player_facing_dir": "BG_EVENT_PLAYER_FACING_NORTH",
                           "script": "%s_EventScript_Leave" % name} for (lx, ly) in leave_at],
        }
        garden = name == GARDEN_GROVE           # T-585: the three at the fir (data/scripts/garden_of_echoes.inc)
        scripts = ("@ T-221: a grove (tools/gbagrove.py writes this).\n"
                   "%s_MapScripts::\n\tmap_script MAP_SCRIPT_ON_TRANSITION, %s_OnTransition\n%s\t.byte 0\n\n"
                   "@ T-395: found, so its tree in THE NEXUS is an ordinary one; and the fir as it stands (flat until the key).\n"
                   "%s%s_OnTransition::\n\tsetflag %s\n\tcall EventScript_FirKeyFlags\n%s\tend\n\n"
                   "@ The grove's own lone tree takes you back. Nothing is said.\n"
                   "%s_EventScript_Leave::\n\tlockall\n\tplayse SE_M_CUT\n\twarp %s, %d, %d\n\twaitstate\n\treleaseall\n\tend\n"
                   % (name, name,
                      "\tmap_script MAP_SCRIPT_ON_FRAME_TABLE, EventScript_Garden_OnFrame\n" if garden else "",
                      "@ T-585: and, the fir in its key, THE GARDEN OF ECHOES -- who is here this time.\n" if garden else "",
                      name, found_flag(mapc),
                      "\tcall EventScript_Garden_OnTransition\n" if garden else "",
                      name, parentc, bx, by))
        enter_label = "%s_EventScript_Grove" % parent
        enter = ("\n@ T-221: the tree that stands alone answers A -- the way into a grove. Nothing is said; REVEAL makes it\n"
                 "@ twinkle (src/reveal.c), and pressing A on the right tree finds it without.\n"
                 "%s::\n\tlockall\n\tplayse SE_M_CUT\n\twarp %s, %d, %d\n\twaitstate\n\treleaseall\n\tend\n"
                 % (enter_label, mapc, ax, ay))

        grp = next(k for k in groups["group_order"] if parent in groups[k])
        in_group = name in groups[grp]
        inc_s = '\t.include "data/maps/%s/scripts.inc"\n' % name
        inc_t = '\t.include "data/maps/%s/text.inc"\n' % name
        #  the residents: the family, in both editions, in place of any placeholder
        wg = next(x for x in wild["wild_encounter_groups"] if x.get("label") == "gWildMonHeaders")
        tables = [] if g["family"] is None else \
            [family_table(g, "s%s_%s" % (name.replace("_", ""), ed)) for ed in ("FireRed", "LeafGreen")]   # T-395: nobody yet
        have = [e for e in wg["encounters"] if e["map"] == mapc]
        same = sorted(json.dumps(e, sort_keys=True) for e in have) == sorted(json.dumps(e, sort_keys=True) for e in tables)
        pscripts = open(os.path.join(GBA, "data/maps/%s/scripts.inc" % parent)).read()
        enter_events = [b for b in pm["bg_events"] if b.get("script") == enter_label]
        layout_now = open(os.path.join(GBA, ldir, "map.bin"), "rb").read() if os.path.exists(os.path.join(GBA, ldir, "map.bin")) else None
        mapjson_now = load(mdir + "/map.json") if os.path.exists(os.path.join(GBA, mdir, "map.json")) else None
        if mapjson_now:                         # another tool's events in a grove stay (gbadocs puts a page in one)
            for k in ("object_events", "warp_events", "coord_events", "bg_events"):
                mapjson[k] = mapjson[k] + [e for e in mapjson_now.get(k) or []
                                           if e.get("script") != "%s_EventScript_Leave" % name and e not in mapjson[k]]
        if name == GARDEN_GROVE:                # T-585: the garden's objects last, whatever else stands there
            mapjson["object_events"] = [e for e in mapjson["object_events"] if e not in GARDEN_OBJECTS] + GARDEN_OBJECTS
        todo = []
        if not have_layout: todo.append("layout %dx%d %s" % (w, h, "drawn" if g.get("synth") else "cut from %s" % parent))
        elif layout_now != crop: todo.append("the clearing redrawn")
        if mapjson_now != mapjson: todo.append("map %s" % mapc)
        sp = os.path.join(GBA, mdir, "scripts.inc")
        if mapjson_now and (open(sp).read() if os.path.exists(sp) else None) != scripts:     # T-434: back_to moved
            todo.append("its scripts (the way out lands at %s)" % (g["back_to"],))
        if not in_group: todo.append("appended to %s" % grp)
        if inc_s not in events: todo.append("scripts included")
        if not same: todo.append("its residents (%s)" % g["family"])
        if enter_label not in pscripts: todo.append("the way in, in %s's scripts" % parent)
        if sorted((b["x"], b["y"]) for b in enter_events) != sorted(g["enter_at"]):          # T-434: where, not how many
            todo.append("the tree's bg_event at %s" % g["enter_at"])
        if any(p[0].endswith(pl["blockdata_filepath"]) for p in planted):
            todo.append("a %s planted at %s" % (g["plant"][0], g["plant"][1:]) if g.get("plant") else "the door's tell (T-337)")
        print("  %-30s %s" % (name, "; ".join(todo) if todo else "built, nothing to do"))
        changes += todo
        if not WRITE or not todo:
            continue
        os.makedirs(os.path.join(GBA, ldir), exist_ok=True)
        open(os.path.join(GBA, ldir, "map.bin"), "wb").write(crop)
        open(os.path.join(GBA, ldir, "border.bin"), "wb").write(open(os.path.join(GBA, pl["border_filepath"]), "rb").read())
        if not have_layout:
            layouts["layouts"].append(entry)
        os.makedirs(os.path.join(GBA, mdir), exist_ok=True)
        save_json(mdir + "/map.json", mapjson)
        open(os.path.join(GBA, mdir, "scripts.inc"), "w").write(scripts)
        if not os.path.exists(os.path.join(GBA, mdir, "text.inc")):
            open(os.path.join(GBA, mdir, "text.inc"), "w").write("")
        if not in_group:
            groups[grp].append(name)
        if inc_s not in events:
            events = events.replace('\t.include "data/maps/%s/scripts.inc"\n' % parent,
                                    '\t.include "data/maps/%s/scripts.inc"\n' % parent + inc_s, 1)
            events = events.replace('\t.include "data/maps/%s/text.inc"\n' % parent,
                                    '\t.include "data/maps/%s/text.inc"\n' % parent + inc_t, 1)
        if not same:
            wg["encounters"] = [e for e in wg["encounters"] if e["map"] != mapc] + tables
        if enter_label not in pscripts:
            open(os.path.join(GBA, "data/maps/%s/scripts.inc" % parent), "a").write(enter)
        pm["bg_events"] = [b for b in pm["bg_events"] if b.get("script") != enter_label] + \
            [{"type": "sign", "x": ex, "y": ey, "elevation": 0, "player_facing_dir": "BG_EVENT_PLAYER_FACING_NORTH",
              "script": enter_label} for (ex, ey) in g["enter_at"]]
        save_json("data/maps/%s/map.json" % parent, pm)
    if WRITE:
        for path, raw in planted:
            open(path, "wb").write(raw)
    # The trees REVEAL marks: every grove's way in and way out, written as a header src/reveal.c includes, so a new
    # row here needs no edit in C.
    hdr = ["// GENERATED by tools/gbagrove.py -- do not edit by hand.",
           "//",
           "// T-221: the trees that lead into a GROVE and out of one. src/reveal.c twinkles a bg_event whose script is",
           "// one of these, as it does a hidden item.",
           "#ifndef GUARD_DATA_GROVE_TREES_H",
           "#define GUARD_DATA_GROVE_TREES_H",
           ""]
    names = []
    for g in GROVES:
        names += ["%s_EventScript_Grove" % g["parent"], "%s_EventScript_Leave" % g["name"]]
    names += [n for pair in OTHER_DOORS for n in pair]
    hdr += ["extern const u8 %s[];" % n for n in names]
    hdr += ["", "static const u8 *const sGroveTrees[] =", "{"] + ["    %s," % n for n in names] + \
           ["};", "", "#endif // GUARD_DATA_GROVE_TREES_H", ""]
    htext = "\n".join(hdr)
    hpath = os.path.join(GBA, "src/data/grove_trees.h")
    hold = open(hpath).read() if os.path.exists(hpath) else None
    print("  src/data/grove_trees.h: %s" % ("unchanged" if hold == htext else "written" if WRITE else "would change"))
    if WRITE and hold != htext:
        open(hpath, "w").write(htext)
    if WRITE and changes:
        save_json("data/layouts/layouts.json", layouts)
        save_json("data/maps/map_groups.json", groups)
        save_json("src/data/wild_encounters.json", wild)
        open(os.path.join(GBA, "data/event_scripts.s"), "w").write(events)
        print("  written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
