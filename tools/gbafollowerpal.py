#!/usr/bin/env python3
"""T-18 P1: the follower's colours -- each daemon's party icon in its own TYPE colours (invariant 5).

    python3 tools/gbafollowerpal.py            # report: how many palettes, which fell back, what would change
    python3 tools/gbafollowerpal.py --write    # write engineGba/src/data/follower_palettes.h

The follower draws the lead's party icon (graphics/pokemon/*/icon.png), and the icons are drawn in one of three SHARED
palettes (gMonIconPaletteIndices), which carry no type: derive_icon() in gbasprite.py says why. The follower has an
OBJ palette slot of its own, so it can keep the rule the party menu cannot. Its pixels do not change -- only what each
index means: every colour of the icon's shared palette is replaced by the NEAREST colour of the daemon's own front
palette (normal.pal, the 9.4 type ramp with its streaks), by squared RGB distance. Index 0 stays transparent.
This is the remap the plan's mock-up showed (follower_typecolour.png, 2026-10-20) and the user chose (option b).

One 16-colour palette per icon species (gMonIconTable's order, the UNOWN letters included), ~14 KB of ROM. An icon
whose folder has no normal.pal (the EGG, the question mark) keeps its shared palette; the report names them.
daemons_follower.c greys it by friendship (T-424's Saturation_ApplyToBuffer) after this.

T-18 P3 (the user, 2026-10-20: "shiny daemons follow in shiny colours"): a SECOND set, sFollowerShinyPalettes, made
the same way from each daemon's shiny.pal -- the same pixels, the same nearest-colour remap, its shiny ramp in place
of its normal one. An icon with no shiny.pal takes its normal set's palette. MEASURED when it was built: tools/gbasprite.py
writes each redrawn daemon's shiny.pal as a copy of its normal.pal, so only the vanilla-drawn few have shiny colours
that differ -- and the set is written SPARSE: only the species whose shiny follower palette differs from its normal
one, in a species list beside it (~1 KB, not ~14). A daemon that gains its own shiny.pal joins it on the next run.

T-534 (the user, 2026-11-11: "Yes, draw them"): the MUSAI branch's followers are DRAWN in each form's own palette
(tools/gbafollower.py's DRAWN), so for those 24 icon species there is nothing to remap: the follower's palette is
normal.pal as it stands (and shiny.pal for the shiny set), index for index.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GBA = os.path.join(ROOT, "engineGba")
OUT = os.path.join(GBA, "src", "data", "follower_palettes.h")


def read_pal(path):
    lines = open(path, encoding="utf-8", errors="ignore").read().split()
    # JASC-PAL / 0100 / 16 / r g b ...
    n = int(lines[2])
    vals = [int(v) for v in lines[3:3 + n * 3]]
    return [tuple(vals[i * 3:i * 3 + 3]) for i in range(n)]


def to15(c):
    r, g, b = c
    return (r >> 3) | ((g >> 3) << 5) | ((b >> 3) << 10)


def icon_species():
    """[(SPECIES_X, icon symbol)] in gMonIconTable's order, and {symbol: icon.4bpp path}."""
    src = open(os.path.join(GBA, "src", "pokemon_icon.c"), encoding="utf-8").read()
    table = src.split("const u8 *const gMonIconTable[] = {", 1)[1].split("};", 1)[0]
    rows = re.findall(r"\[(SPECIES_\w+)\]\s*=\s*(gMonIcon_\w+)", table)
    idx = src.split("const u8 gMonIconPaletteIndices[] = {", 1)[1].split("};", 1)[0]
    palidx = dict(re.findall(r"\[(SPECIES_\w+)\]\s*=\s*(\d+)", idx))
    gfx = open(os.path.join(GBA, "src", "data", "graphics", "pokemon.h"), encoding="utf-8").read()
    paths = dict(re.findall(r"const u8 (gMonIcon_\w+)\[\]\s*=\s*INCBIN_U8\(\s*\"([^\"]+)\"", gfx))
    return rows, palidx, paths


#  T-604: a later form given a region in its new part's colours keeps its follower as it was -- the follower is reduced
#  from the clean drawing, which has no region, so it is remapped onto the palette that drawing was reduced to, filed
#  beside the approved reductions (gfx/daemons/reduced/clean/<folder>.pal and .shiny.pal) by t604_regions.py --install.
CLEAN = os.path.join(ROOT, "gfx", "daemons", "reduced", "clean")


def front_pal_for(icon_path, name="normal.pal"):
    """normal.pal (or shiny.pal) beside the icon, or in the folder above (the UNOWN letters share UNOWN's)."""
    d = os.path.dirname(os.path.join(GBA, icon_path))
    kept = os.path.join(CLEAN, os.path.basename(d) + (".pal" if name == "normal.pal" else ".shiny.pal"))
    if os.path.exists(kept):
        return kept
    for cand in (d, os.path.dirname(d)):
        p = os.path.join(cand, name)
        if os.path.exists(p) and os.path.basename(cand) != "pokemon":
            return p
    return None


def remap(shared, front):
    fc = front[1:16]
    out = [shared[0]]
    for c in shared[1:16]:
        out.append(min(fc, key=lambda d: sum((a - b) ** 2 for a, b in zip(c, d))))
    return out


def drawn_species():
    """The icon species whose follower.png is drawn in its own palette: the MUSAI branch's drawn followers (T-534)
    and every later form's, reduced from its front (T-763)."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import gbafollower
    return set(gbafollower.drawn()) | set(gbafollower.song_forms())


def build():
    rows, palidx, paths = icon_species()
    own = drawn_species()
    shared = [read_pal(os.path.join(GBA, "graphics", "pokemon", "icon_palettes", "icon_palette_%d.pal" % i))
              for i in range(3)]
    entries, shinies, fell_back, shiny_fell_back = [], [], [], []
    for sp, sym in rows:
        base = shared[int(palidx.get(sp, 0))]
        path = paths.get(sym)
        fp = front_pal_for(path) if path else None
        if fp and sp in own:
            pal = [base[0]] + read_pal(fp)[1:16]          # T-534: drawn in its own palette
        elif fp:
            pal = remap(base, read_pal(fp))
        else:
            pal = base
            fell_back.append(sp)
        entries.append((sp, pal))
        sfp = front_pal_for(path, "shiny.pal") if path else None
        if sfp and sp in own:
            shinies.append((sp, [base[0]] + read_pal(sfp)[1:16]))
        elif sfp:
            shinies.append((sp, remap(base, read_pal(sfp))))
        else:
            shinies.append((sp, pal))
            shiny_fell_back.append(sp)
    return entries, shinies, fell_back, shiny_fell_back


def render(entries, shinies):
    out = ["//  GENERATED by DAEMONS tools/gbafollowerpal.py -- do not edit. T-18 P1: each icon in its own TYPE colours,",
           "//  every colour of its shared icon palette replaced by the nearest of its front palette (normal.pal).",
           "//  Indexed by ICON species (GetIconSpecies), as gMonIconTable is. T-18 P3: the same from shiny.pal.",
           ""]
    out.append("static const u16 sFollowerPalettes[][16] = {")
    for sp, pal in entries:
        out.append("    [%s] = {%s}," % (sp, ", ".join("0x%04X" % to15(c) for c in pal)))
    out.append("};")
    normal = dict(entries)
    differ = [(sp, pal) for sp, pal in shinies if pal != normal[sp]]
    out += ["",
            "//  Shiny: only the species whose shiny follower palette differs from its normal one (the rest are the same).",
            "static const u16 sFollowerShinySpecies[] = {"]
    out += ["    %s," % sp for sp, _ in differ]
    out += ["};", "", "static const u16 sFollowerShinyPalettes[][16] = {"]
    out += ["    {%s},   // %s" % (", ".join("0x%04X" % to15(c) for c in pal), sp) for sp, pal in differ]
    out.append("};")
    #  T-763: the later forms whose follower is its approved front reduced in its own palette, index for index, so
    #  daemons_follower.c greys it slot by slot with the battle sprite's keeps. Sorted by species, for a binary search.
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import gbafollower
    order = {sp: i for i, (sp, _) in enumerate(entries)}
    sung = sorted((sp for sp in gbafollower.song_forms() if sp in order), key=order.get)
    out += ["", "//  T-763: followers in their own palette, greyed slot by slot by their song (sorted by species).",
            "static const u16 sFollowerSungSpecies[] = {"]
    out += ["    %s," % sp for sp in sung]
    out.append("};")
    return "\n".join(out) + "\n"


def main():
    entries, shinies, fell_back, shiny_fell_back = build()
    text = render(entries, shinies)
    old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else None
    print("  %d icon palettes, %d bytes of ROM; %d keep the shared palette (%s)"
          % (len(entries), len(entries) * 32, len(fell_back), ", ".join(fell_back)))
    normal = dict(entries)
    differ = [sp for sp, pal in shinies if pal != normal[sp]]
    print("  %d shiny palettes differ from their normal one, %d bytes of ROM (the rest are the same); %d icons have"
          " no shiny.pal" % (len(differ), len(differ) * 34, len(shiny_fell_back)))
    if old == text:
        print("  follower_palettes.h is current")
        return 0
    if "--write" in sys.argv:
        open(OUT, "w", encoding="utf-8").write(text)
        print("  wrote %s" % os.path.relpath(OUT, ROOT))
    else:
        print("  follower_palettes.h would change (%s) -- --write to write it" % ("new" if old is None else "differs"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
