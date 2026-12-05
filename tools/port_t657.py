#!/usr/bin/env python3
"""T-657: the islands' people speak in pictures (bible 9.40) -- DRAFT. Batch 1 ONE ISLAND; batch 2 (2026-12-01) the
GARDEN OF ECHOES and TWO ISLAND; batch 3 (2026-12-01) THREE ISLAND; batch 4 (2026-12-04) FOUR ISLAND;
batch 5 (2026-12-04) FIVE ISLAND;
batch 6 (2026-12-04) SIX ISLAND;
batch 7 (2026-12-04) SEVEN ISLAND.

    python3 tools/port_t657.py --engine ENGINE            # report: every line built and measured, nothing written
    python3 tools/port_t657.py --engine ENGINE --write    # rewrite each people's line in its .inc
    python3 tools/port_t657.py --section garden ...       # one section only (one_island, garden, two_island, three_island,
                                                            four_island, five_island,
                                                            six_island, seven_island)

SECTIONS. `speech.json` holds the vocabulary and batch 1's `one_island`; `speech2.json` beside it holds batch 2's
`garden` and `two_island`, `speech3.json` batch 3's `three_island` and `speech4.json` batch 4's `four_island` and `speech5.json` batch 5's
`five_island`, `speech6.json` batch 6's `six_island` and `speech7.json` batch 7's `seven_island`, in the same shapes. Every section is read and reported on its own line, so batch 1's
"already" count stays as it was. A visitor is any line whose `visitor` is set (HOLT; batch 2's shopkeeper, biker and
game corner info man, kept in words by the user, 2026-12-01; batch 3's bikers and PAXTON, the same day; batch 4's AL and the CORPUS grunt, by that precedent; batch 5's TEAM CORPUS, GIDEON, TY and SCORN; batch 6's AL, a CORPUS grunt and GIDEON, and its doctrine scientist, answered words; batch 7's save prompt, TIME ATTACK rules and time). A line whose `asked`
is set waits on a question to the user and stays in words; its pictures are in `emoji_proposed` (batch 4's PHLEGMATIC and batch 6's doctrine scientist, both answered words; batch 7's USER TOWER).

WHAT IT DOES. `speech.json`'s `one_island` list holds each line's label, its words exactly as in the .inc and its
draft in glyph ids. For every line with a draft that is not a mainland visitor's (HOLT keeps his words) and not
`keep_words` -- except CELIO's DOLDRUM page, which the user chose as pictures with DOLDRUM left as a word
(2026-11-30) -- it finds the label in the engine's text and writes the draft in its place:

    an id            {E_<ID>}, a glyph of the island font (tools/genemojifont.py --write puts it in the charmap)
    QUESTION EXCLAIM the font's own ? and !
    _                a space, 6px: the gap between ideas
    /  |             a new line (\\n; \\l past the box's second line) and a new page (\\p)
    NAME:X {PLAYER}  a name, kept as a word; {STR_VAR_1} and {STR_VAR_2} too (a species, a ROUTINE: batch 2's
                     cape tutor), measured as ten and twelve W
    …                the font's own ellipsis

A speaker's tag the words had (`CELIO: `, `KIA: `, `MIK: `) stays in front, as the names do. Every line is measured
against the 208px box with the engine's own widths: FONT_NORMAL's table, the emoji font's header, {PLAYER} as
seven W (as check_lexicon counts it). A line over is reported and its string is not written.

It writes a line only while the .inc still holds the words speech.json read; a line already in pictures is left,
and one that changed since (later work, engine.md trap 32) stops the write, named. Every line it writes carries an
`@ T-657, DRAFT` comment above its label.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SPEECH = os.environ.get("T657_SPEECH") or os.path.join(os.path.dirname(HERE), "docs", "drafts", "t657", "speech.json")
SPEECH2 = os.environ.get("T657_SPEECH2") or os.path.join(os.path.dirname(SPEECH), "speech2.json")
SPEECH3 = os.environ.get("T657_SPEECH3") or os.path.join(os.path.dirname(SPEECH), "speech3.json")
SPEECH4 = os.environ.get("T657_SPEECH4") or os.path.join(os.path.dirname(SPEECH), "speech4.json")
SPEECH5 = os.environ.get("T657_SPEECH5") or os.path.join(os.path.dirname(SPEECH), "speech5.json")
SPEECH6 = os.environ.get("T657_SPEECH6") or os.path.join(os.path.dirname(SPEECH), "speech6.json")
SPEECH7 = os.environ.get("T657_SPEECH7") or os.path.join(os.path.dirname(SPEECH), "speech7.json")
SECTIONS = [("one_island", "ONE ISLAND", SPEECH), ("garden", "GARDEN", SPEECH2), ("two_island", "TWO ISLAND", SPEECH2),
            ("three_island", "THREE ISLAND", SPEECH3), ("four_island", "FOUR ISLAND", SPEECH4),
            ("five_island", "FIVE ISLAND", SPEECH5),
            ("six_island", "SIX ISLAND", SPEECH6), ("seven_island", "SEVEN ISLAND", SPEECH7)]
ONLY = sys.argv[sys.argv.index("--section") + 1] if "--section" in sys.argv else None
WRITE = "--write" in sys.argv
ENGINE = os.environ.get("T657_ENGINE")
if "--engine" in sys.argv:
    ENGINE = sys.argv[sys.argv.index("--engine") + 1]
if not ENGINE:
    ENGINE = os.path.join(os.path.dirname(HERE), "engineGba")
ENGINE = os.path.abspath(ENGINE)

DOLDRUM = "OneIsland_PokemonCenter_1F_Text_SomethingElseAnswered"    # keep_words, overruled by the user's choice
FONT_CHARS = {"QUESTION": "?", "EXCLAIM": "!"}
BOX = 208
DRAFT_NOTE = "@ T-657, DRAFT: in pictures (bible 9.40; DAEMONS tools/port_t657.py from speech.json)"
DRAFT_NOTES = {SPEECH3: DRAFT_NOTE.replace("from speech.json", "from speech3.json"),      # batch 3 names its file
               SPEECH4: DRAFT_NOTE.replace("from speech.json", "from speech4.json"),      # and batch 4
               SPEECH5: DRAFT_NOTE.replace("from speech.json", "from speech5.json"),      # and batch 5
               SPEECH6: DRAFT_NOTE.replace("from speech.json", "from speech6.json"),      # and batch 6
               SPEECH7: DRAFT_NOTE.replace("from speech.json", "from speech7.json")}      # and batch 7
FILES = ["data/maps/OneIsland/text.inc", "data/maps/OneIsland_House1/text.inc", "data/maps/OneIsland_House2/text.inc",
         "data/maps/OneIsland_KindleRoad/text.inc", "data/maps/OneIsland_KindleRoad_EmberSpa/text.inc",
         "data/maps/OneIsland_PokemonCenter_1F/text.inc", "data/maps/OneIsland_TreasureBeach/text.inc",
         "data/text/trainers.inc",
         # batch 2 (2026-12-01): the GARDEN OF ECHOES' words live in its script; TWO ISLAND's people
         "data/scripts/garden_of_echoes.inc",
         "data/maps/TwoIsland/text.inc", "data/maps/TwoIsland_PokemonCenter_1F/text.inc",
         "data/maps/TwoIsland_House/text.inc", "data/maps/TwoIsland_CapeBrink_House/text.inc",
         "data/maps/TwoIsland_JoyfulGameCorner/text.inc"] + [
         # batch 3 (2026-12-01): THREE ISLAND's people (its trainers' rematch intros are in data/text/trainers.inc)
         "data/maps/%s/text.inc" % m for m in
         ["ThreeIsland", "ThreeIsland_Port", "ThreeIsland_House1", "ThreeIsland_House2", "ThreeIsland_House3",
          "ThreeIsland_House4", "ThreeIsland_House5", "ThreeIsland_Mart", "ThreeIsland_PokemonCenter_1F",
          "ThreeIsland_DunsparceTunnel", "ThreeIsland_BondBridge", "ThreeIsland_BerryForest"]] + [
         # batch 4 (2026-12-04): FOUR ISLAND's people (the BLOCK WRITE tutor's words live in its centre's file) and the
         # DAY-CARE couple, whose words only FOUR ISLAND prints (Route 5's man has his own)
         "data/maps/%s/text.inc" % m for m in
         ["FourIsland", "FourIsland_House1", "FourIsland_LoreleisHouse", "FourIsland_Mart", "FourIsland_PokemonCenter_1F",
          "FourIsland_IcefallCave_Back"]] + ["data/text/day_care.inc"] + [
         # batch 5 (2026-12-04): FIVE ISLAND's people (its trainers' rematch intros are in data/text/trainers.inc)
         "data/maps/%s/text.inc" % m for m in
         ["FiveIsland", "FiveIsland_House1", "FiveIsland_House2", "FiveIsland_LostCave_Room1", "FiveIsland_LostCave_Room4",
          "FiveIsland_LostCave_Room10", "FiveIsland_PokemonCenter_1F", "FiveIsland_WaterLabyrinth",
          "FiveIsland_MemorialPillar", "FiveIsland_ResortGorgeous", "FiveIsland_ResortGorgeous_House"]] + [
         # batch 6 (2026-12-04): SIX ISLAND's people (its trainers' rematch intros are in data/text/trainers.inc)
         "data/maps/%s/text.inc" % m for m in
         ["SixIsland", "SixIsland_House", "SixIsland_Mart", "SixIsland_PokemonCenter_1F", "SixIsland_GreenPath",
          "SixIsland_OutcastIsland", "SixIsland_RuinValley", "SixIsland_PatternBush", "SixIsland_WaterPath",
          "SixIsland_WaterPath_House1", "SixIsland_WaterPath_House2"]] + [
         # batch 7 (2026-12-04): SEVEN ISLAND's people (its tutor's words live in the town's file; rematch intros in
         # data/text/trainers.inc; USER TOWER's lobby and roof, asked, are read only)
         "data/maps/%s/text.inc" % m for m in
         ["SevenIsland", "SevenIsland_House_Room1", "SevenIsland_Mart", "SevenIsland_PokemonCenter_1F",
          "SevenIsland_SevaultCanyon", "SevenIsland_SevaultCanyon_Entrance", "SevenIsland_SevaultCanyon_House",
          "SevenIsland_TanobyRuins", "SevenIsland_TrainerTower", "TrainerTower_Lobby"]]
NAMES = {"PLAYER": 7, "STR_VAR_1": 10, "STR_VAR_2": 12, "STR_VAR_3": 12}   # STR_VAR_3: batch 6's DRIVE record       # a name the game fills in, measured as so many W

_ESCAPED = {"'\\''": "'", '"\\""': '"', "'\\\\'": "\\"}


# ---- the engine's widths (DAEMONS tools/fontwidth.py's reading, pointed at ENGINE) ---------------------------------
def charmap():
    cm = {}
    for line in open(os.path.join(ENGINE, "charmap.txt"), encoding="utf-8"):
        line = line.split("@")[0].strip()
        if "=" not in line:
            continue
        k, v = (p.strip() for p in line.split("=", 1))
        if k in _ESCAPED:
            k = _ESCAPED[k]
        elif len(k) == 3 and k[0] == k[2] == "'":
            k = k[1]
        try:
            cm[k] = [int(x, 16) for x in v.split()]
        except ValueError:
            pass
    return cm


def latin_widths():
    src = open(os.path.join(ENGINE, "src/text.c"), encoding="utf-8").read()
    body = re.search(r"sFontNormalLatinGlyphWidths\[\]\s*=\s*\{(.*?)\};", src, re.S).group(1)
    return [int(x) for x in re.findall(r"\d+", body)]


def emoji_widths():
    h = open(os.path.join(ENGINE, "src/data/text/emoji_font_widths.h"), encoding="utf-8").read()
    body = re.search(r"sFontEmojiGlyphWidths\[\w*\]\s*=\s*\{(.*?)\};", h, re.S).group(1)
    return [int(x) for x in re.findall(r"^\s*(\d+),", body, re.M)]


CM = charmap()
LW = latin_widths()
EW = emoji_widths()


def text_width(s):
    """One line of .inc text (no \\n), in px: {E_X} by the emoji header, {PLAYER} as seven W, letters by the table."""
    w = 0
    for tok in re.findall(r"\{[^}]*\}|.", s):
        if tok.startswith("{"):
            name = tok[1:-1]
            if name in NAMES:
                w += NAMES[name] * LW[CM["W"][0]]
            elif name.startswith("E_"):
                code = CM[name]
                assert code[:2] == [0xFC, 0x19], name
                w += EW[code[2]]
            else:
                raise SystemExit("  unmeasured code %s" % tok)
            continue
        w += LW[CM[tok][0]]
    return w


# ---- the draft, built ----------------------------------------------------------------------------------------------
def vocab():
    return {v["id"] for v in json.load(open(SPEECH))["vocabulary"]}


VOCAB = vocab()


def token(t):
    if t == "_":
        return " "
    if t in FONT_CHARS:
        return FONT_CHARS[t]
    if t == "…" or (t.startswith("{") and t[1:-1] in NAMES):
        return t
    if t.startswith("NAME:"):
        return t[5:]
    if t in VOCAB:
        assert "E_" + t in CM, "charmap.txt has no E_%s: run genemojifont.py --write first" % t
        return "{E_%s}" % t
    raise SystemExit("  unknown token %r" % t)


def build(entry):
    """(the .inc string, [(line text, px)]) for a draft; the words' speaker tag kept in front."""
    tag = re.match(r"^([A-Z]+): ", entry["words"])
    pages = []
    for page in entry["emoji"].split("|"):
        pages.append([[token(t) for t in ln.split()] for ln in page.split("/")])
    if tag:
        pages[0][0].insert(0, tag.group(0))
    out, measured = "", []
    for pi, lines in enumerate(pages):
        for li, toks in enumerate(lines):
            text = "".join(toks)
            measured.append((text, text_width(text)))
            out += text
            if li + 1 < len(lines):
                out += "\\n" if li == 0 else "\\l"
        out += "\\p" if pi + 1 < len(pages) else "$"
    return out, measured


# ---- the .inc files --------------------------------------------------------------------------------------------------
def find(label):
    for rel in FILES:
        p = os.path.join(ENGINE, rel)
        s = open(p, encoding="utf-8").read()
        m = re.search(r"^" + re.escape(label) + r"::\n((?:[ \t]*\.string \"[^\"\n]*\"\n)+)", s, re.M)
        if m:
            return rel, s, m
    return None, None, None


def as_strings(text, indent):
    """One .string per printed line, broken after \\n, \\l and \\p as the files are."""
    parts = re.split(r"(?<=\\[nlp])", text)
    return "".join('%s.string "%s"\n' % (indent, p) for p in parts if p)


def survey(entries):
    """Sort a section's lines: (todo, done, over, kept, visitors, later)."""
    todo, done, over, kept, visitors, later = [], [], [], [], [], []
    for e in entries:
        if e.get("visitor") or not e.get("emoji"):
            visitors.append(e["label"])
            continue
        if e.get("keep_words") and e["label"] != DOLDRUM:
            kept.append(e["label"])
            continue
        built, measured = build(e)
        wide = [(t, w) for t, w in measured if w > BOX]
        if wide:
            over.append((e["label"], wide))
            continue
        rel, src, m = find(e["label"])
        assert rel, "no label %s in the engine" % e["label"]
        now = "".join(re.findall(r'\.string "([^"\n]*)"', m.group(1)))
        if now == built:
            done.append(e["label"])
        elif now == e["words"].replace("\\\\", "\\"):
            todo.append((e, rel, built, measured))
        else:
            later.append(e["label"])
    return todo, done, over, kept, visitors, later


def main():
    print("port_t657 (T-657) against %s" % ENGINE)
    todo, over, later, note_for = [], [], [], {}
    for key, title, path in SECTIONS:
        if ONLY and key != ONLY:
            continue
        if not os.path.exists(path):
            print("  %s: no %s" % (title, os.path.basename(path)))
            continue
        t, done, o, kept, visitors, l = survey(json.load(open(path))[key])
        print("  %s: %d people's lines to pictures, %d already, %d visitors' kept in words, %d kept by keep_words"
              % (title, len(t), len(done), len(visitors), len(kept)))
        todo += t
        for e, _, _, _ in t:
            note_for[e["label"]] = DRAFT_NOTES.get(path, DRAFT_NOTE)
        over += o
        later += l
    if ONLY and ONLY not in [k for k, _, _ in SECTIONS]:
        raise SystemExit("  no section %r" % ONLY)
    widest = max((w for _, _, _, ms in todo for _, w in ms), default=0)
    print("  every line measured: widest %dpx of %d" % (widest, BOX))
    for label, wide in over:
        print("  OVER %s: %s" % (label, "; ".join("%dpx %s" % (w, t) for t, w in wide)))
    if later:
        print("  refused: %d line(s) changed since speech.json read them (trap 32): %s" % (len(later), ", ".join(later)))
        return 1
    if "--show" in sys.argv:
        for e, rel, built, ms in todo:
            print("  %s\n    %s" % (e["label"], built))
    if not WRITE or not todo:
        return 1 if over else 0
    by_file = {}
    for e, rel, built, ms in todo:
        by_file.setdefault(rel, []).append((e, built))
    for rel, items in by_file.items():
        p = os.path.join(ENGINE, rel)
        s = open(p, encoding="utf-8").read()
        for e, built in items:
            m = re.search(r"^" + re.escape(e["label"]) + r"::\n((?:[ \t]*\.string \"[^\"\n]*\"\n)+)", s, re.M)
            indent = re.match(r"([ \t]*)", m.group(1)).group(1)
            dn = note_for[e["label"]]
            note = "" if s[:m.start()].endswith(dn + "\n") else dn + "\n"
            s = s[:m.start()] + note + e["label"] + "::\n" + as_strings(built, indent) + s[m.end():]
        open(p + ".tmp", "w", encoding="utf-8").write(s)
        os.replace(p + ".tmp", p)
        print("  wrote %s (%d)" % (rel, len(items)))
    return 1 if over else 0


if __name__ == "__main__":
    sys.exit(main())
