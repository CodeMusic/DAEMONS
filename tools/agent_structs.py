#!/usr/bin/env python3
"""T-319: the structs the AI playtester's bridge reads by fixed offset, as they stood when the bridge was last made to match.

    python3 tools/agent_structs.py            # which have changed since
    python3 tools/agent_structs.py --write    # record them as they are -- ONLY after making the bridge match

The bridge finds a static by name but a FIELD by a number. When the engine grew OPTIONS by two rows, the party menu by an
action and THE REPO by its list of kinds, nothing failed: the agent was shown the wrong row, no menu and a list that was
not on screen, for two months (found 2026-12-07). check_agent_vocab.py runs this on every push. Each entry is a hash of
the declaration with comments and spacing taken out; engineAi/tools/menutest.py proves the readers that were wrong.
"""
import hashlib, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GBA = os.path.join(ROOT, "engineGba")
KEPT = os.path.join(ROOT, "tools", "agent_structs.json")
#  file -> what is read from it: a struct by name, or "enum:X", the enum that has X in it
READ = {
    "src/option_menu.c": ["OptionMenu", "enum:MENUITEM_COUNT"],
    "src/party_menu.c": ["PartyMenuInternal"],
    "src/shop.c": ["ShopData", "enum:SHOP_CAT_COUNT"],
    "src/naming_screen.c": ["NamingScreenData"],
    "src/pokemon_summary_screen.c": ["PokemonSummaryScreenData"],
    "src/start_menu.c": ["enum:STARTMENU_EXIT"],
    "src/region_map.c": ["MapCursor"],
    "src/menu.c": ["Menu"],
    "include/list_menu.h": ["ListMenuItem", "ListMenuTemplate", "ListMenu"],
    "include/text.h": ["TextPrinter"],
    "include/item.h": ["Item"],
    "include/party_menu.h": ["PartyMenu"],
    "include/task.h": ["Task"],
    "include/script.h": ["ScriptContext"],
    "include/main.h": ["Main"],
    "include/pokemon.h": ["BoxPokemon", "Pokemon", "SpeciesInfo"],
    "include/pokemon_storage_system.h": ["PokemonStorage"],
    "include/global.h": ["SaveBlock1", "SaveBlock2", "Pokedex"],
    "include/global.fieldmap.h": ["ObjectEvent", "ObjectEventTemplate", "MapLayout", "Tileset", "MapHeader", "MapEvents",
                                  "WarpEvent", "BgEvent", "MapConnection"],
}


def block(text, at):
    """The {...} that opens at or after `at`."""
    i = text.index("{", at)
    depth = 0
    for j in range(i, len(text)):
        depth += {"{": 1, "}": -1}.get(text[j], 0)
        if depth == 0:
            return text[i:j + 1]
    raise ValueError


def bare(s):
    return re.sub(r"\s+", " ", re.sub(r"/\*.*?\*/|//[^\n]*", "", s, flags=re.S)).strip()


def now():
    out, missing = {}, []
    for path, names in READ.items():
        try:
            text = open(os.path.join(GBA, path), encoding="utf-8").read()
        except OSError:
            missing.append(path)
            continue
        for name in names:
            found = None
            if name.startswith("enum:"):
                for m in re.finditer(r"\benum\b[^;{]*\{", text):
                    b = block(text, m.start())
                    if re.search(r"\b%s\b" % name[5:], b):
                        found = re.sub(r"#if DAEMONS_DEBUG.*?#endif", "", b, flags=re.S)   # the DEBUG build's own rows
                        break
            else:
                m = re.search(r"\bstruct %s\s*\{" % name, text)
                found = block(text, m.start()) if m else None
            if found is None:
                missing.append("%s in %s" % (name, path))
            else:
                out["%s %s" % (path, name)] = hashlib.sha256(bare(found).encode()).hexdigest()[:12]
    return out, missing


def changed():
    kept = json.load(open(KEPT, encoding="utf-8"))
    out, missing = now()
    return sorted([k for k in kept if out.get(k) != kept[k]] + [k for k in out if k not in kept]), missing


def main():
    if "--write" in sys.argv:
        out, missing = now()
        for m in missing:
            print("  not found: %s" % m)
        with open(KEPT, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=1, sort_keys=True)
            f.write("\n")
        print("  %d recorded" % len(out))
        return 1 if missing else 0
    out, missing = changed()
    for k in out:
        print("  changed: %s" % k)
    for m in missing:
        print("  not found: %s" % m)
    if not out and not missing:
        print("  every struct the bridge reads is as it was when the bridge was made to match")
    return 1 if out or missing else 0


if __name__ == "__main__":
    sys.exit(main())
