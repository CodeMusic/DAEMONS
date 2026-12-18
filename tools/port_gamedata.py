#!/usr/bin/env python3
"""Rewrite the AI harness's name tables from OUR build.

    python3 tools/port_gamedata.py [--write]

WHY. engineAi/game_data_firered/mappings.json carries the names the agent is
shown for species, moves, items and maps -- and they are retail Kanto's. So the
agent reads BULBASAUR where the screen says our name, PALLET_TOWN where the
game says BLANCHE, and it reasons about a game that does not exist. Same class
of error as the prompts, and less visible: nothing errors, the words are simply
wrong.

The tables are keyed by ID and the names are VALUES, so rewriting them is safe:
game_data.py builds a group/number lookup out of MAP_NAME_TABLE and never
matches on the string.

WHAT COMES FROM WHERE. Species, moves and items are read out of our own source
rather than transcribed, so they cannot drift from the ROM:
    SPECIES_NAME  src/data/text/species_names.h
    MOVE_NAME     src/data/text/move_names.h
    ITEM_NAME     src/data/items.json
Map names have no such table -- 3.3 renames what the PLAYER reads, while these
are internal identifiers -- so they go through a word substitution instead, and
only the towns 3.3 actually renamed.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GBA  = os.path.join(ROOT, "engineGba")
MAPS = os.path.join(ROOT, "engineAi", "game_data_firered", "mappings.json")
WRITE = "--write" in sys.argv

#  3.3's town renames, and the places 3.1 renamed outright. Applied to internal
#  identifiers, so they are the SCREAMING_SNAKE forms.
#  ALL SIXTEEN, not the four that happened to get typed. This list had
#  PALLET, VERMILION, CINNABAR and CELADON and stopped -- so the agent read
#  BLANCHE for its home town and VIRIDIAN_CITY for the next one along, and
#  wrote "head toward Viridian City" into its own objectives. Kept in step with
#  port_vocab.py's table, which is the one that has always been complete.
PLACES = [
    ("PALLET", "BLANCHE"), ("VERMILION", "ARDOR"), ("CINNABAR", "QUICKSILVER"),
    ("CELADON", "VERDIGRIS"), ("VIRIDIAN_FOREST", "THE_UNDERTONE"),
    ("VIRIDIAN", "CALLOW"), ("PEWTER", "SLATE"), ("CERULEAN", "DOLDRUM"),
    ("LAVENDER", "HALFTONE"), ("FUCHSIA", "LURID"), ("SAFFRON", "BRAZEN"),
    ("INDIGO", "UMBRA"), ("SEAFOAM", "GLAUCOUS"),
    ("ROCK_TUNNEL", "THE_BLACKOUT"), ("VICTORY_ROAD", "UMBRAL_ASCENT"),
    ("POKEMON_TOWER", "HALFTONE_TOWER"), ("POKEMON_MANSION", "DAEMON_MANSION"),
    ("POKEMON_LEAGUE", "REVIEW_BOARD"), ("MT_MOON", "DEADSTACK"),
    #  The two buildings the lexicon renamed and the port kept calling
    #  DAEMON MART / DAEMON CENTER. These are the AGENT's copy of the map
    #  names, so leaving them vanilla means the agent reasons about a Mart
    #  while the game shows it a REPO -- and it then writes "Pokemon Mart"
    #  into its own markers, which persist and teach it again next turn.
    #
    #  Safe as bare words here: checked against all 427 map names, MART and
    #  CENTER never appear inside a longer word, and the substitution runs
    #  longest-first so POKEMON_CENTER is consumed before CENTER is reached.
    ("POKEMON_CENTER", "CHECKPOINT"), ("DAEMON_CENTER", "CHECKPOINT"),
    ("CENTER", "CHECKPOINT"), ("MART", "REPO"),
    #  Her lab. port_oak.py renames every OAK the PLAYER reads and this table
    #  was never given the same treatment, so the agent read
    #  BLANCHE_TOWN_PROFESSOR_OAKS_LAB as the lab door's destination on every
    #  single turn -- and then wrote "I hope this NPC is Professor Oak" into
    #  its own inner voice. It was not recalling vanilla; it was reading ours.
    #
    #  NO TITLE, per the lexicon: she is CRYSTAL CLEAR, never PROF. So
    #  PROFESSOR_OAKS_LAB becomes CRYSTALS_LAB rather than PROFESSOR_CRYSTALS.
    ("PROFESSOR_OAKS_LAB", "CRYSTALS_LAB"), ("PROFESSOR_OAK", "CRYSTAL_CLEAR"),
    ("OAKS_LAB", "CRYSTALS_LAB"), ("PROF_OAK", "CRYSTAL_CLEAR"),
    ("OAK", "CRYSTAL_CLEAR"),
    #  Lexicon words that reach these tables too. TRAINER -> USER and
    #  POKEDEX -> INDEX are settled everywhere else in the game and were
    #  simply never applied to the agent's copies.
    ("COOLTRAINER", "COOLUSER"), ("TRAINER_TOWER", "USER_TOWER"),
    ("TRAINER_TIPS", "USER_TIPS"), ("TRAINER", "USER"),
    #  T-707 renamed the GAME CORNER the DAEMICOM everywhere a player reads it.
    ("GAME_CORNER", "DAEMICOM"),
    ("POKEDEX", "INDEX"),
    ("POKEMON", "DAEMON"),          # last: anything else that still says it
]


#  T-319 (2026-10-20): the people the object table named by vanilla's cast. The
#  names are the ROM's (src/data/trainers.h, port_vocab.py's people); the leaders
#  in vanilla's order, and THE REVIEW BOARD by seat.
OBJECT_NAMES = {
    "BROCK": "CAIRN", "MISTY": "BASIN", "LT_SURGE": "GAUGE", "ERIKA": "TRELLIS",
    "KOGA": "TILT", "SABRINA": "MATTE", "BLAINE": "ANNEAL", "GIOVANNI": "SCORN",
    "LORELEI": "PHLEGMATIC", "BRUNO": "CHOLERIC", "AGATHA": "MELANCHOLIC", "LANCE": "SANGUINE",
    "ROCKET_M": "CORPUS_STAFF_M", "ROCKET_F": "CORPUS_STAFF_F",
    "BILL": "HOLT", "DAISY": "VERA", "MR_FUJI": "INIT", "BLUE": "RIVAL",
    "TEACHY_TV_HOST": "STREAM_HOST", "GYM_GUY": "BENCHMARK_GUIDE", "GYM_SIGN": "BENCHMARK_SIGN",
    #  NOT ITEM_BALL, CUT_TREE, ROCK_SMASH_ROCK or PUSHABLE_BOULDER: the bridge draws
    #  the minimap's tile for an object BY THIS NAME (constants/tiles.py,
    #  OBJECT_EVENT_TILE_BY_TYPE), so those four are a contract, not prose.
}


#  The dashboard's PROGRESS panel. Labels only -- id and trigger are matched
#  against game flags and must not move.
PROGRESS_LABELS = {
    "Starter Pokémon": "Starter DAEMON",   "Get Pokédex": "Get the INDEX",
    "Boulder Badge": "SLATE MARK",         "Cascade Badge": "SLOPE MARK",
    "Thunder Badge": "SENSE MARK",         "Rainbow Badge": "FIT MARK",
    "Soul Badge": "SKEW MARK",             "Marsh Badge": "FRAME MARK",
    "Volcano Badge": "HEAT MARK",          "Earth Badge": "TRUE MARK",
    "Mt. Moon": "DEADSTACK",               "Rock Tunnel": "THE BLACKOUT",
    "Victory Road": "UMBRAL ASCENT",       "Elite Four": "THE REVIEW BOARD",
    "Pokémon Tower": "HALFTONE TOWER",     "Pokémon Mansion": "DAEMON MANSION",
    "Rocket Hideout": "CORPUS HIDEOUT",
}


# Gen 3's badge order, which is fixed and is the only thing here that never
# changes. The bridge's BADGES table is read for what WE call each one, so the
# rename lives in exactly one place.
VANILLA_BADGES = ["BOULDER", "CASCADE", "THUNDER", "RAINBOW",
                  "SOUL", "MARSH", "VOLCANO", "EARTH"]


def our_badge_ids():
    """The eight MARK ids, read out of the bridge rather than typed here."""
    f = os.path.join(ROOT, "engineAi/firered_bridge/constants/addresses.py")
    if not os.path.isfile(f):
        return {}
    m = re.search(r"BADGES = \[(.*?)\n\]", open(f, encoding="utf-8").read(), re.S)
    if not m:
        return {}
    ids = [x[0] for x in re.findall(r'\(\s*"([^"]+)"\s*,\s*"([^"]*)"', m.group(1))]
    return dict(zip(VANILLA_BADGES, ids))


def port_progress():
    """Rewrite the milestone labels AND the badge triggers. Both copies --
    server/progress_steps.json and the gpt_data mirror -- or the dashboard and
    the agent disagree.

    The trigger is a CONTRACT with the bridge: gameLoop matches a step's
    trigger against the badge id the bridge reports. Renaming BADGES to the
    eight MARKS broke it silently -- the card showed the SLATE MARK and the
    step stayed unticked, because the step was still waiting for BOULDER.
    Nothing errored, which is why it took a screenshot to find."""
    badges = our_badge_ids()
    #  The map table this function has to agree with. Read here rather than
    #  passed in, because port_progress runs before main() loads it and the
    #  whole point is that these two files must not drift apart.
    try:
        valid = {nm for mm in json.load(open(MAPS, encoding="utf-8"))["MAP_NAME_TABLE"].values()
                 for nm in mm.values()}
    except Exception:
        valid = set()
    total = 0
    for rel in ("engineAi/server/progress_steps.json",
                "engineAi/server/gpt_data/progress_steps.json"):
        f = os.path.join(ROOT, rel)
        if not os.path.isfile(f):
            continue
        doc = json.load(open(f, encoding="utf-8"))
        steps = doc if isinstance(doc, list) else doc.get("steps", [])
        n = 0
        t = 0
        m = 0
        for e in steps:
            lab = e.get("label")
            if lab in PROGRESS_LABELS:
                e["label"] = PROGRESS_LABELS[lab]; n += 1
            if e.get("type") == "badge" and e.get("trigger") in badges:
                e["trigger"] = badges[e["trigger"]]; t += 1
            #  AND THE SAME BUG AGAIN, ONE STEP TYPE OVER.
            #
            #  This function's own docstring records it for BADGES -- "the card
            #  showed the SLATE MARK and the step stayed unticked, because the
            #  step was still waiting for BOULDER. Nothing errored, which is
            #  why it took a screenshot to find." It then fixed labels and
            #  badges and left map_visit alone.
            #
            #  So all four map_visit triggers stayed vanilla while their labels
            #  became ours: a step LABELLED "DEADSTACK" waiting on
            #  CERULEAN_CITY, which this very tool had renamed to DOLDRUM_CITY
            #  in MAP_NAME_TABLE. gameLoop matches `map_name == trigger` by
            #  exact string, so the panel showed DEADSTACK incomplete for
            #  eight hundred steps after the agent walked through it. Found by
            #  a second screenshot, which is once more than it should take.
            #
            #  PLACES is the right transform and not a parallel list: these
            #  triggers ARE map names, and the map table above is substituted
            #  with exactly this, longest-first so VIRIDIAN_FOREST beats
            #  VIRIDIAN.
            if e.get("type") == "map_visit" and isinstance(e.get("trigger"), str):
                trig = e["trigger"]
                new_trig = trig
                for old_p, rep in sorted(PLACES, key=lambda p: -len(p[0])):
                    new_trig = new_trig.replace(old_p, rep)
                if new_trig != trig:
                    e["trigger"] = new_trig; m += 1
        #  Reported rather than assumed: a trigger that names no map can never
        #  fire, and that is the failure mode this whole comment is about.
        unresolved = [(e.get("label"), e.get("trigger")) for e in steps
                      if valid and e.get("type") == "map_visit" and e.get("trigger") not in valid]
        print("  %-40s %2d of %d labels, %d badge, %d map trigger(s)"
              % (os.path.basename(rel), n, len(steps), t, m))
        for label, trig in unresolved:
            print("     UNRESOLVED  %-18s %s  (names no map; can never fire)"
                  % (label or "?", trig))
        total += n
        if WRITE:
            json.dump(doc, open(f, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    return total


def upstream_header(path):
    """Vanilla's copy of the same file, from the fork's upstream remote."""
    import daemonslib  # T-421: daemonslib's, which stops on a failed git; a file vanilla never had is "", as before
    return daemonslib.upstream(GBA, path, missing="")


def names_from_text(src, macro):
    """[MOVE_X] = _("NAME") -> [NAME, ...] in declaration order."""
    found = re.findall(r"\[%s_(\w+)\]\s*=\s*_\(\"([^\"]*)\"\)" % macro, src)
    #  The harness's tables are SCREAMING_SNAKE identifiers -- KARATE_CHOP, not
    #  "KARATE CHOP". Writing our spaced display strings in would have "renamed"
    #  200 moves we never touched, changing only the separator, and anything
    #  matching on those identifiers would have quietly stopped matching.
    return [n.replace(" ", "_") for _, n in found]


def names_from_header(path, macro):
    return names_from_text(open(os.path.join(GBA, path), encoding="utf-8").read(), macro)


def main():
    raw = json.load(open(MAPS, encoding="utf-8"))
    report = []

    #  species and moves: our source lists them in ID order
    #  ABILITY_NAME was missing from this list until 2026-09-11, which is why
    #  the bridge went on reporting TORRENT at a daemon whose ability the ROM
    #  calls SPILLOVER. Nothing errored; the agent was told the wrong word about
    #  the thing it was holding. Found by widening check_agent_vocab to cover
    #  abilities -- the tool and the check were blind in the same place.
    for key, path, macro in (("SPECIES_NAME", "src/data/text/species_names.h", "SPECIES"),
                             ("MOVE_NAME", "src/data/text/move_names.h", "MOVE"),
                             ("ABILITY_NAME", "src/data/text/abilities.h", "ABILITY")):
        try:
            ours = names_from_header(path, macro)
        except FileNotFoundError:
            report.append((key, 0, "source missing")); continue
        #  DIFF AGAINST UPSTREAM, DO NOT ZIP. CLAUDE.md records why for
        #  port_names.py and it is the same trap here: writing every name whose
        #  string differs would have "renamed" 23 moves we never touched --
        #  DOUBLESLAP to DOUBLE_SLAP and the like, which is the harness's own
        #  normalisation and better than our raw display strings -- plus index
        #  0, whose value in our source is the padding "-$$$$$$".
        #
        #  Only where OUR source differs from VANILLA's is a rename ours.
        van = names_from_text(upstream_header(path), macro)
        table = raw[key]
        changed = 0
        added = 0
        for i, name in enumerate(ours):
            k = str(i)
            #  T-319 (2026-10-20): an id vanilla never had is ours by definition,
            #  and it was never written -- this loop only renamed keys already in
            #  the table. CONSENSUS and the eight routines after it reached the
            #  bridge as no name at all.
            if k not in table and i >= len(van):
                table[k] = name; added += 1
                continue
            if i >= len(van) or van[i] == name:
                continue                      # unchanged from vanilla
            if k in table and table[k] != name:
                table[k] = name; changed += 1
        report.append((key, changed + added, "%d ours of %d, %d new" % (changed, len(ours), added)))

    #  items come from the json the build generates its header from
    try:
        doc = json.load(open(os.path.join(GBA, "src/data/items.json"), encoding="utf-8"))
        items = doc if isinstance(doc, list) else next(v for v in doc.values() if isinstance(v, list))
        table, changed = raw["ITEM_NAME"], 0
        import subprocess
        vdoc = json.loads(upstream_header("src/data/items.json") or "[]")   # T-421: through daemonslib
        vitems = vdoc if isinstance(vdoc, list) else next(
            (v for v in (vdoc.values() if isinstance(vdoc, dict) else []) if isinstance(v, list)), [])
        for i, it in enumerate(items):
            k, name = str(i), str(it.get("english", "")).replace(" ", "_")
            van = str(vitems[i].get("english", "")).replace(" ", "_") if i < len(vitems) else None
            if van is None and name and k not in table:
                table[k] = name; changed += 1  # T-319: appended after vanilla's last (OPUS)
                continue
            if van is not None and van == name:
                continue                      # unchanged from vanilla
            if name and k in table and table[k] != name:
                table[k] = name; changed += 1
        report.append(("ITEM_NAME", changed, "%d in items.json" % len(items)))
    except Exception as e:
        report.append(("ITEM_NAME", 0, "skipped: %s" % str(e)[:40]))

    #  map names: substitution, longest first so VIRIDIAN_FOREST beats VIRIDIAN
    changed = 0
    for grp, maps in raw["MAP_NAME_TABLE"].items():
        for num, name in maps.items():
            new = name
            for old, rep in sorted(PLACES, key=lambda p: -len(p[0])):
                new = new.replace(old, rep)
            if new != name:
                maps[num] = new; changed += 1
    #  T-319 (2026-10-20): maps vanilla never had -- the school's upper floors, the
    #  fourteen groves, THE NEXUS, BREATHVERSE -- were never written, so the bridge
    #  called them Unknown(5-6). Every one is APPENDED to its group (checked: the
    #  existing 427 still line up with map_groups.json), so an append is safe; a map
    #  inserted mid-group would renumber the rest, and that is refused.
    added = 0
    mg = json.load(open(os.path.join(GBA, "data/maps/map_groups.json"), encoding="utf-8"))
    for gi, g in enumerate(mg["group_order"]):
        have = raw["MAP_NAME_TABLE"].setdefault(str(gi), {})
        for i, folder in enumerate(mg[g]):
            if str(i) in have:
                continue
            if any(int(k) > i for k in have):
                sys.exit("  !! %s inserted mid-group %s: the table would renumber" % (folder, g))
            mid = json.load(open(os.path.join(GBA, "data/maps", folder, "map.json"), encoding="utf-8"))["id"]
            name = re.sub(r"(\d)F\b", r"\1_F", mid[len("MAP_"):])
            for old, rep_ in sorted(PLACES, key=lambda p: -len(p[0])):
                name = name.replace(old, rep_)
            if name == "NEXUS":
                name = "THE_NEXUS"
            have[str(i)] = name; added += 1
    report.append(("MAP_NAME_TABLE", changed + added, "%d maps, %d new" % (sum(len(m) for m in raw["MAP_NAME_TABLE"].values()), added)))

    #  EVENT_OBJECT_NAME is how the agent is told WHO IT IS LOOKING AT -- the
    #  NPC entries in the prompt come from here. It still held PROF_OAK, so the
    #  sprite standing in her lab announced itself as Oak on every turn the
    #  agent could see her, and the inner voice duly read "I hope this NPC is
    #  Professor Oak". No tool had ever touched this table.
    #  T-319 (2026-10-20): the agent is told who an NPC is from this table, and it
    #  still said LORELEI, GIOVANNI, BROCK, ROCKET_M and MEWTWO -- PLACES only ever
    #  reached towns. Species objects are renamed through the constants (vanilla's
    #  SPECIES_X -> our display name), so a renamed daemon follows on the next run.
    species_by_const = {}
    try:
        cpat = r"\[SPECIES_(\w+)\]\s*=\s*_\(\"([^\"]*)\"\)"
        ours_sp = dict(re.findall(cpat, open(os.path.join(GBA, "src/data/text/species_names.h"), encoding="utf-8").read()))
        van_sp = dict(re.findall(cpat, upstream_header("src/data/text/species_names.h")))
        for c, v in van_sp.items():
            o = ours_sp.get(c)
            if o and o != v:
                species_by_const[c] = re.sub(r"[^A-Z0-9]+", "_", o.upper()).strip("_")
    except Exception:
        species_by_const = {}
    #  T-319 (2026-10-28): the table is now BUILT from the engine's own constants, then renamed. It only ever renamed
    #  vanilla's 153 ids, and the engine has moved on: T-461 freed ids vanilla had (63 was CAPTAIN, 104 TRAINER_TIPS)
    #  for new people, and the cast, CRYSTAL's receiver and the desk (229-239) were never in it -- so the agent was
    #  told CAPTAIN for whoever is drawn as 63 and nothing at all for the rest. Every `OBJ_EVENT_GFX_<NAME> <number>`
    #  in include/constants/event_objects.h names its id (an id's first name wins over an alias); FREE_* and the VAR_*
    #  stand-ins are left out, since nothing is drawn as them, and CAST_ is dropped (the KINGFISHER, not CAST_...).
    class_by_const = {}
    try:
        cls = re.findall(r"\[TRAINER_CLASS_(\w+)\]\s*=\s*_\(\"([^\"]*)\"\)",
                         open(os.path.join(GBA, "src/data/text/trainer_class_names.h"), encoding="utf-8").read())
        van_cls = dict(re.findall(r"\[TRAINER_CLASS_(\w+)\]\s*=\s*_\(\"([^\"]*)\"\)",
                                  upstream_header("src/data/text/trainer_class_names.h")))
        for c, o in cls:
            if c.startswith("RS_") or not o.strip() or van_cls.get(c) == o:
                continue                     # Ruby/Sapphire's leftovers, and a class we did not rename
            class_by_const.setdefault(c.replace("_", ""), re.sub(r"[^A-Z0-9]+", "_", o.upper()).strip("_"))
    except Exception:
        class_by_const = {}
    if isinstance(raw.get("EVENT_OBJECT_NAME"), dict):
        objs = raw["EVENT_OBJECT_NAME"]
        header = open(os.path.join(GBA, "include/constants/event_objects.h"), encoding="utf-8").read()
        defs = {}
        for name, num in re.findall(r"^#define OBJ_EVENT_GFX_(\w+)\s+(\d+)\b", header, re.M):
            if name.startswith(("FREE_", "VAR_")) or name in ("VARS", "WIDE_START", "ID_LIMIT"):
                continue
            defs.setdefault(int(num), name[len("CAST_"):] if name.startswith("CAST_") else name)
        if len(defs) < 150:
            sys.exit("  !! event_objects.h gave %d object ids -- the header's shape changed; not rebuilding" % len(defs))
        before = dict(objs)
        objs.clear()
        objs.update({str(i): defs[i] for i in sorted(defs)})
        nchanged = 0
        for k, name in list(objs.items()):
            if not isinstance(name, str):
                continue
            new_name = OBJECT_NAMES.get(name, name)
            #  a daemon's overworld object, by its species (LAPRAS_DOLL, DEOXYS_D) -- and T-319 (2026-10-28) the
            #  seasonal ones, DAEMON_PIKACHU_S2 or DAEMON_NIDORAN_F_SSPECIAL, by the longest species after DAEMON_
            head, _, tail = new_name.partition("_")
            for cand in (new_name, head):
                if cand in species_by_const:
                    new_name = species_by_const[cand] + (new_name[len(cand):])
                    break
            else:
                if new_name.startswith("DAEMON_"):
                    rest = new_name[len("DAEMON_"):]
                    for c in sorted(species_by_const, key=len, reverse=True):
                        if rest == c or rest.startswith(c + "_"):
                            new_name = "DAEMON_" + species_by_const[c] + rest[len(c):]
                            break
            #  T-319 (2026-10-28): a person drawn as a trainer class is told by the game's name for it -- ARCHIVIST,
            #  not POKE_MANIAC (which put POKE in front of the model); TINKERER, not SUPER_NERD. Matched without
            #  underscores (the sprite is POKE_MANIAC, the class POKEMANIAC), and with an _M or _F kept.
            base, sex = (new_name[:-2], new_name[-2:]) if new_name.endswith(("_M", "_F")) else (new_name, "")
            ours_class = class_by_const.get(base.replace("_", ""))
            if ours_class:
                new_name = ours_class + sex
            for old_w, rep in sorted(PLACES, key=lambda p: -len(p[0])):
                new_name = new_name.replace(old_w, rep)
            if new_name != name:
                objs[k] = new_name; nchanged += 1
        nchanged = sum(1 for k in set(objs) | set(before) if before.get(k) != objs.get(k))   # against the table as it was
        report.append(("EVENT_OBJECT_NAME", nchanged, "%d objects, from the engine's constants" % len(objs)))
        globals()["_OBJ_DIFF"] = sorted(((int(k), before.get(k), objs.get(k)) for k in set(objs) | set(before)
                                         if before.get(k) != objs.get(k)))

    port_progress()

    for k, n, note in report:
        print("  %-18s %4d renamed   (%s)" % (k, n, note))

    #  The leftover check used to look for POKEMON|PALLET|CINNABAR|CELADON|
    #  VERMILION -- which is to say, only the names the list already handled.
    #  It printed "vanilla place names left: none" while VIRIDIAN_CITY,
    #  PEWTER_CITY and six others sat untouched in the table it had just
    #  written. A check that can only find what you already fixed is not a
    #  check. Derived from the full vanilla set now, so adding a town to
    #  PLACES and forgetting the guard is no longer possible.
    VANILLA = ["POKEMON", "PALLET", "VIRIDIAN", "PEWTER", "CERULEAN",
               "VERMILION", "LAVENDER", "CELADON", "FUCHSIA", "SAFFRON",
               "CINNABAR", "INDIGO", "SEAFOAM", "MART", "CENTER", "OAK", "GAME_CORNER"]
    left = [n for m in raw["MAP_NAME_TABLE"].values() for n in m.values()
            if re.search("|".join(VANILLA), n)]
    print("  vanilla place names left: %s" % (", ".join(sorted(set(left))[:4]) if left else "none"))

    if not WRITE:
        print("\n  (report only; pass --write)")
        return
    json.dump(raw, open(MAPS, "w", encoding="utf-8"), indent=1)
    print("\n  written %s" % MAPS)


if __name__ == "__main__":
    main()
