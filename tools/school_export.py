#!/usr/bin/env python3
"""CALLOW SCHOOL's house course, written for the site (the apps plan, docs/superpowers/plans/2026-12-14-daemon-apps-suite.md,
stage 3.1): the seven floors as the game has them and the TEXTBOOK's chapter for each, so the CALLOW SCHOOL app teaches
the house course from one copy and nothing is typed twice.

    python3 tools/school_export.py            # report: what would change in eudaimonia's data/school/
    python3 tools/school_export.py --write    # write it
    python3 tools/school_export.py --check    # exit 1 if the site's copy is stale

Reads:
  the companion's server/data/school.json  each floor's subject, placard, syllabus and board, the paper, the pass mark and
                                           the grades (companion_export.py writes it from the game, C-129)
  docs/manual-textbook/manual.md           THE TEXTBOOK: each floor's chapter, its objectives, its five sections, their
                                           boxes (Research Spotlight, Try It, A Closer Look) and the chapter's review
  docs/manual-textbook/diagrams/           the chapters' drawings, copied as they are

Writes, into daemons-eudaimonia (--eudaimonia, default the sibling checkout, else ./eudaimonia):
  data/school/house.json      the house course: floors, each with its placard, syllabus, objectives, introduction, five
                              topics (THE BOARD, word for word, then THE BOOK: the section's text with its boxes kept as
                              ::: blocks and {{diagram}} as a ::: diagram block), summary, key terms, review questions and
                              reading; and the paper, the pass mark and the grades, as the game has them
  data/school/diagrams/*.svg  the drawings the text names

A {{board}} or {{placard}} mark is filled from school.json, so the board in the app is the board in the build. Nothing
from docs/private/ is read. Every pattern in the private secrets file (check_secrets.py's) is run over what would be
written, and the tool refuses on any match (where the file is not here, it says the scan was skipped).

Exit: 0 written, current or (without a source checkout) nothing to check; 1 stale (--check); 3 refused.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "docs/manual-textbook"
FLOORS = 7


class Refusal(Exception):
    pass


def school_json(companion: Path) -> dict:
    p = companion / "server/data/school.json"
    return json.loads(p.read_text(encoding="utf-8"))


# ---- the book -------------------------------------------------------------------------------------------------------
CHAPTER = re.compile(r"^# (?P<title>[^{\n]+?) \{#(?P<id>[a-z-]+)\}\s*$", re.M)
SECTION = re.compile(r"^## (?P<n>\d+\.\d+) (?P<title>[^{\n]+?) \{#(?P<id>[a-z-]+)\}\s*$", re.M)
BOARD = re.compile(r"^\{\{board (\dF) ([A-Z]+)\}\}\s*$", re.M)
PLACARD = re.compile(r"^\{\{placard (\dF)\}\}\s*$", re.M)
DIAGRAM = re.compile(r"^\{\{diagram (\w+) \| (.*?)\}\}\s*$", re.M | re.S)
BLOCK = lambda name: re.compile(r"^::: %s\n(.*?)^:::\s*$" % name, re.M | re.S)


def tidy(text: str) -> str:
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


def diagrams_in(text: str) -> tuple[str, list]:
    names = []

    def one(m):
        names.append(m.group(1))
        return "::: diagram %s\n%s\n:::\n\n" % (m.group(1), " ".join(m.group(2).split()))
    return DIAGRAM.sub(one, text), names


def numbered(block: str) -> list:
    items, cur = [], None
    for line in block.splitlines():
        m = re.match(r"^\d+\.\s+(.*)$", line)
        if m:
            cur = [m.group(1)]
            items.append(cur)
        elif cur is not None and line.strip():
            cur.append(line.strip())
    return [" ".join(i) for i in items]


def bullets(block: str) -> list:
    items, cur = [], None
    for line in block.splitlines():
        m = re.match(r"^- (.*)$", line)
        if m:
            cur = [m.group(1)]
            items.append(cur)
        elif cur is not None and line.strip():
            cur.append(line.strip())
    return [" ".join(i) for i in items]


def chapter(text: str, floor: dict, number: int, used: set) -> dict:
    f = floor["floor"]
    placards = PLACARD.findall(text)
    if placards != [f]:
        raise Refusal("chapter %d's placard mark is %s, not {{placard %s}}" % (number, placards or "missing", f))
    obj = BLOCK("objectives").search(text)
    if not obj:
        raise Refusal("chapter %d has no ::: objectives block" % number)
    objectives = numbered(obj.group(1))
    review_at = text.find(":::: review")
    if review_at < 0:
        raise Refusal("chapter %d has no :::: review" % number)
    body, review = text[:review_at], text[review_at:]
    secs = list(SECTION.finditer(body))
    if len(secs) != 5:
        raise Refusal("chapter %d has %d sections, not five (one for each topic on the board)" % (number, len(secs)))
    intro, d = diagrams_in(body[obj.end():secs[0].start()])
    used.update(d)
    boards = {b["topic"]: b["text"] for b in floor["board"]}
    topics = []
    for i, s in enumerate(secs):
        part = body[s.end(): secs[i + 1].start() if i + 1 < len(secs) else len(body)]
        marks = BOARD.findall(part)
        if len(marks) != 1 or marks[0][0] != f:
            raise Refusal("%s %s has %d board marks for %s" % (f, s.group("title"), len(marks), f))
        topic = marks[0][1]
        if topic not in boards:
            raise Refusal("%s's board has no topic %s (the book names it in %s)" % (f, topic, s.group("n")))
        part, d = diagrams_in(BOARD.sub("", part))
        used.update(d)
        topics.append({"n": s.group("n"), "topic": topic, "title": s.group("title").strip(), "board": boards[topic], "book": tidy(part)})
    if [t["topic"] for t in topics] != [b["topic"] for b in floor["board"]]:
        raise Refusal("%s: the book's topics %s are not the board's %s, in order" % (f, [t["topic"] for t in topics], [b["topic"] for b in floor["board"]]))

    def sub(heading):
        m = re.search(r"^### %s \{#[a-z-]+\}\s*$(.*?)(?=^### |^::::\s*$)" % heading, review, re.M | re.S)
        if not m:
            raise Refusal("chapter %d's review has no %s" % (number, heading))
        return m.group(1)
    terms = BLOCK("terms").search(sub("Key Terms"))
    questions = BLOCK("questions").search(sub("Review Questions"))
    reading = BLOCK("reading").search(sub("Further Reading"))
    if not (terms and questions and reading):
        raise Refusal("chapter %d's review is missing its terms, questions or reading block" % number)
    return {
        "floor": f, "subject": floor["subject"], "chapter": number, "title": CHAPTER.search(text).group("title").strip(),
        "placard": floor["placard"], "syllabus": floor["syllabus"], "objectives": objectives, "intro": tidy(PLACARD.sub("", intro)),
        "topics": topics, "summary": bullets(sub("Chapter Summary")), "terms": tidy(terms.group(1)),
        "questions": numbered(questions.group(1)), "reading": tidy(reading.group(1)),
    }


def build(companion: Path) -> dict:
    school = school_json(companion)
    floors = school["floors"]
    if len(floors) != FLOORS:
        raise Refusal("school.json has %d floors, not %d" % (len(floors), FLOORS))
    text = (BOOK / "manual.md").read_text(encoding="utf-8")
    heads = list(CHAPTER.finditer(text))
    # the chapters are the headings between the preface and the conclusion, one for each floor, in the floors' order
    chapters = [h for h in heads if "unnumbered" not in text[h.start():text.index("\n", h.start())]]
    if len(chapters) != FLOORS:
        raise Refusal("the textbook has %d numbered chapters, not %d" % (len(chapters), FLOORS))
    used, out_floors = set(), []
    for i, h in enumerate(chapters):
        end = heads[heads.index(h) + 1].start() if heads.index(h) + 1 < len(heads) else len(text)
        out_floors.append(chapter(text[h.start():end], floors[i], i + 1, used))
    house = {
        "_about": "Written by DAEMONS tools/school_export.py from the game's CALLOW SCHOOL (the companion's school.json) and "
                  "THE TEXTBOOK (docs/manual-textbook/manual.md). Never edit it here: change the game or the book and run the "
                  "tool. Every word DRAFT.",
        "course": "house", "school": "CALLOW SCHOOL", "title": "THE HOUSE COURSE",
        "pass_mark": school["pass_mark"], "grades": school["grades"], "floors": out_floors, "paper": school["paper"],
    }
    files = {"data/school/house.json": (json.dumps(house, ensure_ascii=False, indent=1) + "\n").encode("utf-8")}
    for name in sorted(used):
        svg = BOOK / "diagrams" / (name + ".svg")
        if not svg.is_file():
            raise Refusal("the textbook names a diagram with no file: %s" % svg.relative_to(ROOT))
        files["data/school/diagrams/%s.svg" % name] = svg.read_bytes()
    return files


# ---- the secrets scan (check_secrets.py's patterns; never what matched) ---------------------------------------------
def patterns():
    p = ROOT / "docs/private/secrets_patterns.txt"
    if not p.is_file():
        return None
    out = []
    for raw in p.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line and not line.startswith("#"):
            out.append(re.compile(line))
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Write CALLOW SCHOOL's house course for the site.")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    ap.add_argument("--companion", help="the daemons-companion checkout (default: ./companion, else the sibling checkout)")
    ap.add_argument("--eudaimonia", help="the daemons-eudaimonia checkout (default: ./eudaimonia, else the sibling checkout)")
    a = ap.parse_args(argv)
    companion = Path(a.companion) if a.companion else next((p for p in (ROOT / "companion", ROOT.parent / "daemons-companion")
                                                              if (p / "server/data/school.json").is_file()), None)
    site = Path(a.eudaimonia) if a.eudaimonia else next((p for p in (ROOT / "eudaimonia", ROOT.parent / "daemons-eudaimonia")
                                                         if (p / "package.json").is_file()), None)
    if not companion or not (companion / "server/data/school.json").is_file() or not site:
        print("school_export: the companion or the site is not checked out here; nothing to check.")
        return 0
    try:
        want = build(companion)
        pats = patterns()
        if pats is None:
            print("school_export: no secrets patterns file here, so the secrets scan was skipped (it proves nothing here).")
        else:
            hits = [(rel, i) for rel, data in want.items() if rel.endswith(".json")
                    for i, line in enumerate(data.decode("utf-8").splitlines(), 1) if any(p.search(line) for p in pats)]
            if hits:
                print("school_export: REFUSED, a secrets pattern matched what would be written (nothing is shown of it):")
                for rel, i in hits[:20]:
                    print("  %s, row %d" % (rel, i))
                return 3
    except Refusal as e:
        print("school_export: refused: %s" % e)
        return 3
    have = {p.relative_to(site).as_posix() for p in (site / "data/school").rglob("*") if p.is_file()} if (site / "data/school").is_dir() else set()
    stale = [rel for rel, data in want.items() if not (site / rel).is_file() or (site / rel).read_bytes() != data]
    extra = sorted(have - set(want))
    if a.write:
        for rel in stale:
            (site / rel).parent.mkdir(parents=True, exist_ok=True)
            (site / rel).write_bytes(want[rel])
        for rel in extra:
            (site / rel).unlink()
        print("school_export: wrote %d, removed %d, of %d files." % (len(stale), len(extra), len(want)))
        return 0
    if stale or extra:
        print("school_export: STALE in %s:" % site)
        for rel in stale:
            print("  %s" % rel)
        for rel in extra:
            print("  %s (not from the source)" % rel)
        return 1 if a.check else 0
    print("school_export: current (%d files)." % len(want))
    return 0


if __name__ == "__main__":
    sys.exit(main())
