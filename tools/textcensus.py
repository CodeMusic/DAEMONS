#!/usr/bin/env python3
"""T-706: how much of FireRed's text is still FireRed's -- the sprite census's companion (gbaspritecensus.py).

    python3 tools/textcensus.py                 # a line a place, most of FireRed's left first
    python3 tools/textcensus.py --list PLACE    # the blocks still FireRed's in one place (its name, or part of it)
    python3 tools/textcensus.py --write         # docs/text-census-<today>.md

A block is one label and its .string lines, in data/. It is read beside the same label in pret's pokefirered, at the
commit this fork left from (git merge-base HEAD upstream/master), and is one of

    same       every byte pret's
    touched    pret's sentence with our words in it: more than 60% of its words, in order, are still pret's
    ours       rewritten, or a label pret never had (the islands' pictures, T-657, are ours)

A block nothing refers to is left out: no player reads it. So is the DEBUG build's. A place is what the map's name
card says (region_map_section), and a trainer's lines in data/text/trainers.inc go to the map their label names.
It counts and judges nothing: some of pret's lines were kept on purpose (vision.md), and this cannot tell which.
"""
import collections, datetime, difflib, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GBA = os.path.join(ROOT, "engineGba")
LABEL = re.compile(r"^(\w+)::?\s*(?:@.*)?$")
STRING = re.compile(r'^\s*\.string\s+"((?:[^"\\]|\\.)*)"')


def git(*a):
    return subprocess.run(["git", "-C", GBA, *a], capture_output=True, check=True).stdout.decode("utf-8")


def blocks(text):
    """{label: the words under it}. Two labels on one block (pret does it) each name it."""
    out, names, words = {}, [], []
    for line in text.split("\n") + ["END::"]:
        s = STRING.match(line)
        if s:
            words.append(s.group(1))
            continue
        m = LABEL.match(line.strip()) if line[:1] not in (" ", "\t") else None
        if m or (words and line.strip() and not line.lstrip().startswith(("@", "#"))):
            if words:
                for n in names:
                    out[n] = "".join(words)
                names, words = [], []
            if m:
                names.append(m.group(1))
            else:
                names = []
        elif line.strip() and not line.lstrip().startswith(("@", "#")):
            names = []
    return out


def upstream(base):
    files = [f for f in git("ls-tree", "-r", "--name-only", base, "data").split() if f.endswith((".inc", ".s"))]
    p = subprocess.run(["git", "-C", GBA, "cat-file", "--batch"], capture_output=True, check=True,
                       input="".join("%s:%s\n" % (base, f) for f in files).encode()).stdout
    out, at = {}, 0
    while at < len(p):
        end = p.index(b"\n", at)
        size = int(p[at:end].split()[2])
        out.update(blocks(p[end + 1:end + 1 + size].decode("utf-8")))
        at = end + size + 2
    return out


def tree():
    """our data/, as it stands: {label: (file, words)}; and every word used anywhere a label could be"""
    out, used = {}, collections.Counter()
    for top in ("data", "src", "asm", "include"):
        for d, _, files in os.walk(os.path.join(GBA, top)):
            for f in files:
                if not f.endswith((".inc", ".s", ".c", ".h", ".json")):
                    continue
                path = os.path.join(d, f)
                text = open(path, encoding="utf-8", errors="replace").read()
                used.update(re.findall(r"\w+", text))
                if top == "data" and f.endswith((".inc", ".s")) and "debug" not in f:
                    for k, v in blocks(text).items():
                        out[k] = (os.path.relpath(path, GBA), v)
    return out, used


def places():
    names = {}
    for s in json.load(open(os.path.join(GBA, "src/data/region_map/region_map_sections.json")))["map_sections"]:
        names[s.get("id") or s.get("map_section")] = s.get("name") or ""
    out = {}
    maps = os.path.join(GBA, "data/maps")
    for m in os.listdir(maps):
        j = os.path.join(maps, m, "map.json")
        if os.path.exists(j):
            out[m] = names.get(json.load(open(j)).get("region_map_section")) or m
    return out


def place_of(label, path, where, longest):
    m = re.match(r"data/maps/(\w+)/", path)
    if m and m.group(1) in where:
        return where[m.group(1)]
    for k in longest:
        if label.startswith(k + "_"):
            return where[k]
    return "(shared: %s)" % os.path.splitext(os.path.basename(path))[0]


def words(s):
    return re.sub(r"\\[nlp]", " ", s).rstrip("$").split()


def kind(ours, pret):
    if pret is None:
        return "ours"
    if ours == pret:
        return "same"
    a, b = words(pret), words(ours)
    kept = sum(m.size for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())
    return "touched" if a and kept > 0.6 * len(a) else "ours"


def census():
    base = git("merge-base", "HEAD", "upstream/master").strip()
    pret, (ours, used), where = upstream(base), tree(), places()
    longest = sorted(where, key=len, reverse=True)
    rows = collections.defaultdict(list)
    skipped = 0
    for label, (path, text) in ours.items():
        if used[label] < 2:      # itself, and nothing else
            skipped += 1
            continue
        rows[place_of(label, path, where, longest)].append((label, path, kind(text, pret.get(label)), text))
    return base, rows, skipped


def line(rs):
    c = collections.Counter(k for _, _, k, _ in rs)
    w = collections.Counter()
    for _, _, k, t in rs:
        w[k] += len(words(t))
    total = sum(w.values())
    return c, w, total, (100.0 * (total - w["same"]) / total if total else 100.0)


def main():
    base, rows, skipped = census()
    if "--list" in sys.argv:
        want = sys.argv[sys.argv.index("--list") + 1].lower()
        for p in sorted(rows):
            if want in p.lower():
                for label, path, k, t in rows[p]:
                    if k == "same":
                        print("%s  %s\n    %s" % (p, label, " ".join(words(t))))
        return
    table = sorted(((p,) + line(rs) for p, rs in rows.items()), key=lambda r: (-r[2]["same"], r[0]))
    everything = line([r for rs in rows.values() for r in rs])
    head = ["place", "blocks", "same", "touched", "ours", "words", "pret's words", "changed"]
    body = [[p, sum(c.values()), c["same"], c["touched"], c["ours"], n, w["same"], "%.0f%%" % pc]
            for p, c, w, n, pc in table]
    c, w, n, pc = everything
    body.append(["EVERYWHERE", sum(c.values()), c["same"], c["touched"], c["ours"], n, w["same"], "%.0f%%" % pc])
    if "--write" in sys.argv:
        out = os.path.join(ROOT, "docs", "text-census-%s.md" % datetime.date.today().isoformat())
        with open(out, "w", encoding="utf-8") as f:
            f.write("# How much of FireRed's text is still FireRed's\n\n*Written by `python3 tools/textcensus.py --write` (T-706), "
                    "at engine `%s`, beside pret's `%s`. Never edited by hand.*\n\n"
                    "**same**: every byte pret's. **touched**: pret's sentence with our words in it. **ours**: rewritten, or new. "
                    "*changed* is the share of the words a player can read that are not in a **same** block. %d blocks nothing "
                    "refers to are left out. Some of pret's lines were kept on purpose; this only counts.\n\n"
                    % (git("rev-parse", "--short", "HEAD").strip(), base[:9], skipped))
            f.write("| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n")
            for r in [body[-1]] + body[:-1]:
                f.write("| " + " | ".join(str(x) for x in r) + " |\n")
        print("textcensus: wrote %s" % os.path.relpath(out, ROOT))
    for r in [head] + body:
        print("%-34s %6s %6s %8s %6s %7s %13s %8s" % tuple(r))
    print("%d blocks nothing refers to, left out" % skipped)


if __name__ == "__main__":
    main()
