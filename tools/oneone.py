#!/usr/bin/env python3
"""T-839: the 1:1s, a report with its manager, every other week (CEREMONIES, eudaimonia
docs/superpowers/specs/2026-12-13-ceremonies-design.md section 7; its plan, step 4.2).

    python3 tools/oneone.py                    # which 1:1s are due this week, and who meets whom (writes nothing)
    python3 tools/oneone.py --write            # write each: FRM/<cycle>/oneones/<manager>-<report>.json
    python3 tools/oneone.py --write --voice    # and voice it: <manager>-<report>.mp3
    python3 tools/oneone.py --request game --with audio --write   # REQUESTED (T-840): one asked for, outside the rhythm

WHEN (the user, 2026-12-13): every other week, in the week without a ShowCase -- the weeks that are not a cycle's last.
A one-week cycle (R1's) has no such week, so its 1:1s fall in every other cycle, early in the week.

WHO: the reporting lines EUDAIMONIA gives (E-95, /api/company/lines): an engineer with its Conductor or the Navigator, a
Conductor with the Navigator. The Navigator is a person (the user) for now.

WHAT (decided, the user, 2026-12-13): between two daemons, the whole talk is made and recorded ahead, new every time,
about what is current: the manager's brief and the report's (tools/brief.py), and the pair's last 1:1 notes. Part
report (the report first: done, next, stuck, what it needs), part rapport, ending in commitments. With a person only
the daemon's opener is made ahead; the rest is live on the site (E-97). The talk is written by the house's model and
kept in the JSON, so a line may be edited by hand and voiced again. Every word DRAFT; every line respelled (daymon)
for the voice only. The notes go back to the company log as the pair's ONEONE, written as the report's lane.

Faces: each line carries a face from its own words (glad, thinking, worried, proud); the one mind's moods (T-831) will
take its place when they are kept.
"""
import argparse
import datetime
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brief as br  # noqa: E402
import syncup as su  # noqa: E402
import tickets as tk  # noqa: E402

LINES_MOST = 24
FACES = [("worried", re.compile(r"\b(blocked|stuck|worr|behind|late|hard|tired|problem|risk)", re.I)),
         ("proud", re.compile(r"\b(finished|shipped|done|closed|merged|proud|landed)\b", re.I)),
         ("thinking", re.compile(r"\?|\b(maybe|wonder|think|perhaps|not sure)\b", re.I)),
         ("glad", re.compile(r"\b(thanks|thank you|glad|great|good|love|enjoy|nice|fun)\b", re.I))]

TALK = """Write a one-to-one meeting between %(manager)s (the manager) and %(report)s (who reports to them), two members of a
small team, spoken aloud. It is new: speak only of what is current, from the briefs below, and never make up a fact.
First %(report)s reports: what it finished, what is next, where it is stuck, and what it needs. Then they talk a while as
two colleagues getting to know each other, each in their own manner. It ends with the commitments each makes.
Between 12 and 20 lines. EVERY line begins with who is speaking, like this:
%(report)s: one or two short spoken sentences.
After the talk write exactly these two lines:
ABOUT: one short sentence saying what the 1:1 was about.
COMMITMENTS: each commitment, separated by " | ", each beginning with who made it. A commitment meant to move one of
the house's numbers ends with [moves WORD], WORD one of TEMPO, PHRASE, PITCH, SUSTAIN, RING, CHORD, TIE, OVERTONES,
ECHO, REST or RESPONSE; most commitments name none."""

# T-858 (RESONANCE 4.4): the house's word for a number, as resonance.json names it
MOVES = {"TEMPO": "tempo", "PHRASE": "phrase", "PITCH": "pitch", "SUSTAIN": "sustain", "RING": "ring",
         "CHORD": "chord", "TIE": "ties", "TIES": "ties", "OVERTONES": "overtones", "ECHO": "echoes",
         "ECHOES": "echoes", "REST": "rests", "RESTS": "rests", "RESPONSE": "response"}
MOVES_RX = re.compile(r"\s*\[\s*moves\s+([A-Za-z]+)\s*\]\s*", re.I)

OPENER = """You are %(report)s and you are about to start your one-to-one meeting with %(manager)s, your manager, a person.
Say one or two short spoken sentences to open it: hello, and the one thing from your brief below you most want to talk
about. Speak only of what is below; never make up a fact. Reply with the words alone."""


def due(day, cy):
    """Is this week a 1:1 week? The weeks that are not the cycle's last; in a one-week cycle, every other cycle."""
    w, _ = su.week_day(day, cy)
    if cy["weeks"] == 1:
        return cy["n"] % 2 == 0
    return w < cy["weeks"]


def person(manager):
    return manager in ("navigator", "ceo")


def face(text):
    return next((name for name, rx in FACES if rx.search(text)), "neutral")


def parse(text, names):
    """The model's talk: (lines, about, commitments). A line by anyone else, or past LINES_MOST, is dropped."""
    lines, about, commitments = [], "", []
    for raw in text.splitlines():
        line = raw.strip()
        if line.upper().startswith("ABOUT:"):
            about = line[6:].strip()
        elif line.upper().startswith("COMMITMENTS:"):
            commitments = [c.strip() for c in line[12:].split("|") if c.strip()]
        else:
            m = re.match(r"([A-Za-z0-9 .'-]+?):\s*(.+)$", line)
            if m and m.group(1).strip().lower() in names and len(lines) < LINES_MOST:
                lines.append({"speaker": names[m.group(1).strip().lower()], "text": m.group(2).strip(),
                              "face": face(m.group(2))})
    return lines, about, commitments


def watches(commitments, lane):
    """T-858: (commitments without their marks, the numbers they mean to move). A commitment names the number it
    means to move with [moves WORD]; the next cycle's resonance.json says whether it helped. Unknown words are dropped."""
    clean, watch = [], []
    for c in commitments:
        m = MOVES_RX.search(c)
        text = MOVES_RX.sub(" ", c).strip()
        clean.append(text)
        if m and m.group(1).upper() in MOVES:
            watch.append({"commitment": text, "watch": f"lanes.{lane}.{MOVES[m.group(1).upper()]}"})
    return clean, watch


def brief_of(issues, who, now, due_, cy):
    if who in ("navigator", "ceo"):
        return br.words(br.navigator(issues, now, cy))
    if who == "cadence":
        return "The Cadence Conductor keeps the company's schedule and holds no lane's tickets."
    return br.words(br.engineer(issues, who, now, due_))


def conductor_brief(issues, lane, now, due_):
    field = next(f for f, ls in su.FIELDS.items() if lane in ls)
    return br.words(br.conductor(issues, field, now, due_))


def make(line, issues, day, cy, now, due_=None, think=None, last=None, requested=False):
    """One 1:1, as it is written. `think`: the house's model (demoaudio.think); without one, the briefs alone."""
    manager, report = line["manager"], line["report"]
    w, d = su.week_day(day, cy)
    briefs = {"report": brief_of(issues, report, now, due_, cy),
              "manager": (brief_of(issues, manager, now, due_, cy) if person(manager) or manager == "cadence"
                          else brief_of(issues, "navigator", now, due_, cy) if line.get("group") == "NAVIGATORS"   # a daemon who navigates its band (E-147)
                          else conductor_brief(issues, manager, now, due_))}
    out = {"draft": True, "cycle": cy["name"], "long": cy["long"], "week": w, "day": d, "date": day.isoformat(),
           "manager": manager, "report": report, "group": "REQUESTED" if requested else line["group"],
           "live": person(manager), "briefs": briefs, "last": last or "", "lines": [], "about": "", "commitments": []}
    if not think:
        return out
    facts = f"{report}'s brief:\n{briefs['report']}\n\n{manager}'s brief:\n{briefs['manager']}" + \
            (f"\n\nTheir last 1:1's notes:\n{last}" if last else "")
    if person(manager):                                # E-97: the opener ahead, the rest live on the site
        text = think(OPENER % {"report": report, "manager": "the Navigator"}, facts).strip()
        opener = re.sub(r"^[A-Za-z0-9 .'-]+:\s*", "", text.splitlines()[0] if text else "")
        out["lines"] = [{"speaker": report, "text": opener, "face": face(opener)}] if opener else []
        return out
    lines, about, commitments = parse(think(TALK % {"manager": manager, "report": report}, facts),
                                      {manager.lower(): manager, report.lower(): report})
    commitments, watch = watches(commitments, report)
    out.update(lines=lines, about=about, commitments=commitments, watch=watch)
    return out


def folder(cy):
    return su.tk.frm_folder(cy, su.ROOT) / "oneones"


def site_lines():
    """EUDAIMONIA's reporting lines (E-95), read as the ops lane; None if they can't be read."""
    try:
        return tk.site(tk.Redmine("ops"), tk.EUDAIMONIA, "/api/company/lines", timeout=10)["lines"]
    except (SystemExit, OSError, KeyError, TypeError):
        return None


def fallback_lines():
    """Every lane with the Navigator: no Conductor is known."""
    return [{"report": l, "manager": "navigator", "group": "NAVIGATORS"} for ls in su.FIELDS.values() for l in ls]


def last_notes(report):
    """The pair's last 1:1 notes, from the company log as the report's lane sees it; '' if none or unreadable."""
    try:
        log = tk.site(tk.Redmine(report), tk.EUDAIMONIA, "/api/company/log", timeout=10)
        me = next(d for d in log.get("daemons", []) if d.get("lane") == report)
        said = me.get("oneOnOnes") or []
        return said[-1]["words"] if said else ""
    except (SystemExit, OSError, KeyError, TypeError, StopIteration, AttributeError, IndexError):
        return ""


def write_back(o):
    """The notes, into the company log as the pair's ONEONE, written as the report's lane (FRM/COMPANY.md)."""
    words = (o["about"] + (" Commitments: " + "; ".join(o["commitments"]) if o["commitments"] else "")).strip()
    if not words or o["live"]:
        return False
    try:
        tk.site(tk.Redmine(o["report"]), tk.EUDAIMONIA, "/api/company/log",
                {"do": "oneone", "words": words[:900], "with": "user" if person(o["manager"]) else o["manager"]})
        return True
    except (SystemExit, OSError):
        return False


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--day", type=datetime.date.fromisoformat)
    ap.add_argument("--write", action="store_true", help="write each (one already there is kept)")
    ap.add_argument("--again", action="store_true", help="with --write: write over one already there")
    ap.add_argument("--voice", action="store_true", help="with --write: voice each daemon-to-daemon 1:1")
    ap.add_argument("--doc", action="store_true", help="with --write: and each as a DOC in the MANIFOLD WORKSPACE (d-Suite 3.6)")
    ap.add_argument("--request", metavar="REPORT", help="T-840: one asked for by hand, outside the rhythm")
    ap.add_argument("--with", dest="with_", metavar="MANAGER", help="with --request: its manager (it must be its reporting line)")
    ap.add_argument("--offline", action="store_true", help="no model, no site: the briefs alone, every channel with the Navigator")
    ap.add_argument("--export", type=Path, default=su.EXPORT, help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    if not a.offline:
        su.org.refresh()
    day = a.day or datetime.date.today()
    now = datetime.datetime.combine(day, datetime.time(12), datetime.timezone.utc)
    cy = tk.frm_cycle_on(day)
    if cy is None:
        raise SystemExit(f"no cycle on {day}")
    lines = (None if a.offline else site_lines()) or fallback_lines()
    if a.request:
        pick = [l for l in lines if l["report"] == a.request and l["manager"] == (a.with_ or l["manager"])]
        if not pick:
            raise SystemExit(f"--request {a.request}: no reporting line {a.request} -> {a.with_ or '?'} (a requested 1:1 needs one)")
        lines = pick[:1]
    elif not due(day, cy):
        print(f"{cy['name']} week {su.week_day(day, cy)[0]}: no 1:1s this week (the ShowCase's week, or the cycle between)")
        return 0
    data = json.loads(Path(a.export).read_text())
    issues = [i for p in data["projects"].values() for i in p["issues"]]
    due_ = br.cycle_ends([v for p in data["projects"].values() for v in p.get("versions", [])])
    think = None
    if a.write and not a.offline:
        import demoaudio as da
        think = da.think
    out_dir = folder(cy)
    for line in lines:
        p = out_dir / f"{line['manager']}-{line['report']}.json"
        print(f"{line['group']:<11} {line['manager']} <- {line['report']}" + ("  (with a person: the opener ahead, the rest live)" if person(line["manager"]) else ""))
        if not a.write:
            continue
        if p.exists() and not a.again:
            print(f"  kept: {p.relative_to(su.ROOT)}")
            continue
        o = make(line, issues, day, cy, now, due_, think, "" if a.offline else last_notes(line["report"]), requested=bool(a.request))
        p.parent.mkdir(parents=True, exist_ok=True)
        if a.voice and o["lines"]:
            got = su.recipes(sorted({l["speaker"] for l in o["lines"]}))
            if all(l["speaker"] in got for l in o["lines"]):
                o["daemons"] = {l: n for l, (n, _) in got.items()}
                o["audio"], o["duration"] = su.record(o["lines"], {l: r for l, (_, r) in got.items()}, p.parent, p.stem,
                                                      f"1:1, {line['manager']} and {line['report']}")
        tmp = p.with_suffix(".json.new")
        tmp.write_text(json.dumps(o, indent=1, ensure_ascii=False) + "\n")
        os.replace(tmp, p)
        print(f"  wrote {p.relative_to(su.ROOT)}" + ("; its notes are in the company log" if not a.offline and write_back(o) else ""))
        if a.doc and not a.offline and o.get("lines") and not person(line["report"]):
            # d-Suite 3.6: the 1:1 as a doc too, the report's, shared with its manager's daemon; admins open it, nobody else
            import workspace as ws
            share = {"actors": [] if person(line["manager"]) else [f"agent:{line['manager']}"]}
            h = ws.write_doc(line["report"], f"1:1, {line['manager']} and {line['report']}, {cy['name']}", ws.lines_md(o["lines"]), folder="1:1s", share=share)
            if h:
                print(f"  and as {h}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
