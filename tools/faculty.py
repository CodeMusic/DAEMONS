#!/usr/bin/env python3
"""FACULTY (DRAFT): what each daemon naturally loves to teach, per species, for CALLOW SCHOOL.

    python3 tools/faculty.py            # report: a sample, and how the twelve disciplines are spread
    python3 tools/faculty.py --write    # docs/faculty.csv

The design is docs/superpowers/specs/2026-12-20-callow-owl-and-faculty-design.md, section 3 (the user, 2026-12-20:
"a NEW university property ... will inform the type of topics they naturally enjoy teaching"; named FACULTY on a card).

Up to three of twelve disciplines, each with a strength of 1 to 3, made the way docs/ocean.csv was: a TYPE PRIOR (the
first type counts more than the second), then the WORDS of its two INDEX entries and what it says of itself, then a nudge
from its NATURE (a high A leans to PEOPLE, a high O to FRONTIERS). It reads the companion's species.json (types, entry,
said, nature), so it covers exactly the daemons that have a nature. tools/companion_export.py carries the table into
species.json and the INDEX cards as `faculty`. A species' FACULTY never changes; a daemon's own lean, from courses it
has taught well, is EUDAIMONIA's to add (src/faculty.ts). Every weight here is a DRAFT guess, for the user's review.
"""
import csv, io, json, os, re, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPECIES = os.path.join(ROOT, "companion", "server", "data", "species.json")
OUT = os.path.join(ROOT, "docs", "faculty.csv")

# the twelve, in the order a card lists them when strengths tie; each: its type priors and the words that suggest it
DISCIPLINES = {
    "LANGUAGE":      (["CONTENT", "SIGNAL"],         "word words name names story stories tell told read reads writes write letter letters book books speak speaks says said language meaning label"),
    "MIND":          (["CONTEXT", "LATENT", "ORACLE"], "mind minds think thinks thought dream dreams memory remember remembers attention notice notices feel feels self aware wonder"),
    "NUMBER":        (["LOGIC"],                     "count counts number numbers sum proof proves rule rules logic exact equal measure measures order"),
    "MAKING":        (["HARDENED", "VECTOR"],        "build builds built make makes made tool tools code craft fix fixes forge machine engine shape shapes"),
    "LIFE":          (["GROWTH", "SWARM"],           "grow grows root roots seed seeds leaf leaves nest flock swarm hive bloom life alive tend tends feed feeds"),
    "EARTH AND SKY": (["STRATUM", "FROZEN"],         "stone stones rock rocks ice cold snow sky star stars sun moon rain storm wind ground deep layer layers sea river"),
    "HISTORY":       (["LEGACY"],                    "old older oldest past ago ancient years kept keeps archive records record history remembered once"),
    "SYSTEMS":       (["FLOW", "ENTROPY", "EMERGENT"], "flow flows current currents together whole parts part cycle cycles balance spread spreads change changes chaos pattern patterns"),
    "ERROR":         (["CORRUPT", "OPAQUE"],         "wrong error errors mistake mistakes broken break breaks bug bugs hide hides hidden secret lie lies fault crash"),
    "MUSIC AND ART": (["SIGNAL"],                    "song songs sing sings sang music note notes sound sounds hum hums colour colours paint paints rhythm tune dance"),
    "PEOPLE":        ([],                            "friend friends together share shares help helps kind care cares gentle trust others team family"),
    "FRONTIERS":     ([],                            "new unknown far beyond edge first question questions explore explores search seeks discover different"),
}
NAMES = list(DISCIPLINES)
FIRST, SECOND, WORD, WORDS_MOST = 4, 2, 1, 3


def score(row):
    """{discipline: points} for one species: type prior, then words, then nature"""
    s = Counter()
    for i, t in enumerate(row.get("types", [])[:2]):
        for d, (prior, _) in DISCIPLINES.items():
            if t in prior:
                s[d] += FIRST if i == 0 else SECOND
    entry = row.get("entry") or {}
    text = " ".join([*(entry.values() if isinstance(entry, dict) else [str(entry)]), row.get("said", "")]).lower()
    words = Counter(re.findall(r"[a-z]+", text))
    for d, (_, kw) in DISCIPLINES.items():
        s[d] += min(WORDS_MOST, sum(words[w] for w in kw.split())) * WORD
    n = row.get("nature") or {}
    if n.get("A", 0) >= 4:
        s["PEOPLE"] += 2 + (n["A"] - 4) // 2
    if n.get("O", 0) >= 6:
        s["FRONTIERS"] += 2 + (n["O"] - 6)
    return s


def faculty(row):
    """up to three (discipline, strength 1..3), strongest first; ties keep the table's order"""
    s = score(row)
    top = sorted((d for d in NAMES if s[d] >= 2), key=lambda d: (-s[d], NAMES.index(d)))[:3]
    out = [(d, 3 if s[d] >= 6 else 2 if s[d] >= 4 else 1) for d in top]
    if out and out[0][1] < 2:
        out[0] = (out[0][0], 2)
    return out


def table():
    with open(SPECIES, encoding="utf-8") as f:
        species = json.load(f)
    rows = []
    for sid in sorted(species, key=int):
        row = species[sid]
        if row.get("nature"):
            rows.append((int(sid), row["name"], faculty(row)))
    return rows


def render(rows):
    buf = io.StringIO()
    buf.write("# DRAFT (the CALLOW SCHOOL design, 2026-12-20): each daemon's FACULTY, what it loves to teach -- up to three\n"
              "# disciplines with a strength 1..3, strongest first. Made by tools/faculty.py (type prior + its INDEX words + a nudge\n"
              "# from its nature); tools/companion_export.py carries it into species.json and the INDEX cards. For the user's review.\n")
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["id", "name", "faculty"])
    for sid, name, fac in rows:
        w.writerow([sid, name, ";".join(f"{d} {n}" for d, n in fac)])
    return buf.getvalue()


def main(argv):
    rows = table()
    text = render(rows)
    if "--write" in argv:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"faculty: wrote {len(rows)} daemons to {os.path.relpath(OUT, ROOT)}")
        return 0
    spread = Counter(d for _, _, fac in rows for d, _ in fac)
    print(f"faculty: {len(rows)} daemons; {sum(1 for r in rows if not r[2])} with none")
    for d in NAMES:
        print(f"  {d:<14} {spread[d]}")
    for sid, name, fac in rows[:8]:
        print(f"  {sid:>3} {name:<12} {'; '.join(f'{d} {n}' for d, n in fac)}")
    old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    print("faculty: docs/faculty.csv is " + ("current" if old == text else "out of date (--write)"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
