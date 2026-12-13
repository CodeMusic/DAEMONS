#!/usr/bin/env python3
"""The LINER NOTES (T-853, T-854; eudaimonia docs/superpowers/specs/2026-12-13-resonance-design.md sections 5 and 6; its
plan, stage 3): once a cycle has ended, the Cadence Conductor writes them from that cycle's resonance.json alone, in one
short session in its own persona (decided, the user, 2026-12-13, card 4), and this script checks every line.

    python3 tools/resonance.py --write --notes        # how it runs: after the numbers, at THE METRONOME's first wake
    python3 tools/resonance.py --check-notes FILE     # check a draft by hand: {"cycle": "R1C2F", "lines": [...]}

FOUR PARTS: IN RESONANCE (the Field most in tune; its first line is the page's headline), SOLOS (a daemon named for
something it did that a number shows), TUNING (where to improve: about the work, never the worker), OPEN NOTES (general
input, and "did it help?" for each promise resonance.py watched, written here with no model).

THE CHECK (the script decides, never the model): a line is dropped, and kept beside the notes with why, when it
  - cites nothing in the numbers file (its cites are resonance.facts() keys, `<range>/<scope>/<METRIC>`);
  - is a SOLO citing only a count (TEMPO, PHRASE, CHORD, TIMBRE: what a lane did, never how much);
  - ranks lanes or daemons (RANKING: a list, a sort, a "top" or a "best"; COMPANY.md's anti-goal, card 1);
  - names a lane that is quiet in the numbers, or one that is not a lane;
  - matches docs/private's secret patterns (they are checked before anything is written).

THE ROUTES are the script's too, from each line's own fields (section 6): the Navigator gets every line except a TUNING
line about one daemon, which goes only to that daemon's 1:1 and its Field's Conductor, turned into one question; a
Conductor its Field's lines and those about its engineers; a SOLO also HR (evidence for a review) and SOCIAL (a kudos
post, if SOCIAL's own rules allow); a TUNING line that names a dial Fine-Tuning, as a proposal (never a dial only a person
may turn, THE DIALS' rule 3); a line citing SUSTAIN, PITCH or RESPONSE PARALLAX. It opens no ticket and turns no dial.
Every word DRAFT.
"""
import datetime
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import resonance as rs  # noqa: E402
import syncup as su  # noqa: E402
import tickets as tk  # noqa: E402

PARTS = ["IN RESONANCE", "SOLOS", "TUNING", "OPEN NOTES"]
COUNTS = {"TEMPO", "PHRASE", "CHORD", "TIMBRE"}            # how much, never how well: a SOLO needs more than these
PARALLAX = {"SUSTAIN", "PITCH", "RESPONSE"}
RANKING = re.compile(r"\b(rank(?:ed|ing|s)?|leaderboard|league table|top (?:\d+|three|five|lane|daemon|performer)s?|"
                     r"best (?:lane|daemon|performer|team)s?|worst|first place|second place|number one|#\s?\d|"
                     r"most productive|least productive|outperform\w*|beat (?:every|all|the other)|"
                     r"(?:better|faster|slower|worse) than (?:every|any|all|the)(?: other)? (?:lane|daemon|one)s?|"
                     r"ahead of (?:every|the other|all)|behind (?:every|the other|all) (?:lane|daemon)s?)\b", re.I)
LANES = [l for ls in su.FIELDS.values() for l in ls]
LINES_MOST = 16

HOW = """You are %(name)s, the Cadence Conductor: you keep the company's schedule and its METRONOME. A cycle of work has
ended. Below are its numbers, each with a KEY. Write the cycle's LINER NOTES in your own voice: short, warm, plain, never
a verdict on anyone. Four parts:
IN RESONANCE: one or two lines on the Field most in tune and why. The first is the page's headline.
SOLOS: up to three lines, each naming one daemon (by its lane) for something it did that a number shows: no ECHO in its
  closes, a quick RESPONSE to other Fields' reviews, a short SUSTAIN, a ticket split before it tied over. Never for how
  many it closed. Never compare daemons, never rank them, never say best or top.
TUNING: up to three lines on where to improve: about the work or a Field, never blaming a worker. If one is about one
  daemon, write it so it can be asked as a question. If a dial would help, name it (%(dials)s).
OPEN NOTES: up to two lines of anything else worth saying.
Use only the KEYs below; never make up a number. Write EACH line exactly like this, one to a line:
PART | the sentence | cites: KEY, KEY | tickets: T-1, C-2 | field: a Field or - | daemons: lanes or - | dial: an id or - | ask: for TUNING, one question; else -
Write nothing else."""


def parse(text):
    """The model's lines: [{part, text, cites, tickets, field, daemons, dial, ask}], as written; nothing checked yet."""
    out = []
    for raw in text.splitlines():
        cells = [c.strip() for c in raw.strip().strip("*-• ").split("|")]
        part = cells[0].upper().replace("SOLO", "SOLOS").replace("SOLOSS", "SOLOS").replace("OPEN NOTE", "OPEN NOTES").replace("NOTESS", "NOTES")
        if part not in PARTS or len(cells) < 2:
            continue
        line = {"part": part, "text": cells[1], "cites": [], "tickets": [], "field": None, "daemons": [], "dial": None, "ask": None}
        for c in cells[2:]:
            m = re.match(r"(cites|tickets|field|daemons|dial|ask)\s*:\s*(.*)$", c, re.I)
            if not m:
                continue
            k, v = m.group(1).lower(), m.group(2).strip()
            if v in ("", "-", "none"):
                continue
            if k in ("cites", "tickets", "daemons"):
                line[k] = [x.strip() for x in re.split(r"[,;]\s*", v) if x.strip()]
            else:
                line[k] = v
        out.append(line)
    return out[:LINES_MOST]


def dials():
    """{id: dial} from FRM/dials.json."""
    return {d["id"]: d for d in json.loads((rs.ROOT / "FRM" / "dials.json").read_text())["dials"]}


def routes(line, conductor_of=None):
    """Where a line goes next (section 6), from its own fields."""
    fields = {line["field"]} if line.get("field") in su.FIELDS else set()
    fields |= {rs.field_of(d) for d in line["daemons"]}
    out = []
    one_daemon = line["part"] == "TUNING" and len(line["daemons"]) == 1
    if not one_daemon:
        out.append("navigator")
    out += [f"conductor:{f}" for f in sorted(fields)]
    if line["part"] in ("SOLOS", "TUNING"):
        out += [f"oneone:{d}" for d in line["daemons"]]
    if line["part"] == "SOLOS":
        out += [f"hr:{d}" for d in line["daemons"]] + [f"social:{d}" for d in line["daemons"]]
    if line["part"] == "TUNING" and line.get("dial") and not one_daemon:
        out.append("finetuning")
    if not one_daemon and any(c.split("/")[-1].split(".")[0] in PARALLAX for c in line["cites"]):
        out.append("parallax")
    return out


def check(lines, res, secret=()):
    """(kept, dropped): each kept line with its routes and the facts it cites; each dropped one with why."""
    facts, ds = rs.facts(res), dials()
    quiet = {l for l, n in res["ranges"]["cycle"]["lanes"].items() if n.get("quiet")}
    every = {t for v in facts.values() for t in v[1]}
    kept, dropped = [], []
    for line in lines:
        line = {**line, "daemons": [d.lower() for d in line.get("daemons", [])]}
        why = None
        cited = [c for c in line.get("cites", []) if c in facts]
        if not cited:
            why = "it cites nothing in the numbers"
        elif line["part"] == "SOLOS" and all(facts[c][2] in COUNTS for c in cited):
            why = "a SOLO that cites only a count"
        elif line["part"] == "SOLOS" and len(line["daemons"]) != 1:
            why = "a SOLO names one daemon"
        elif RANKING.search(line["text"]):
            why = "it ranks lanes or daemons"
        elif [d for d in line["daemons"] if d not in LANES]:
            why = f"{', '.join(d for d in line['daemons'] if d not in LANES)} is not a lane"
        elif [d for d in line["daemons"] if d in quiet] or [l for l in quiet if re.search(rf"\b{re.escape(l)}\b", line["text"], re.I)]:
            why = "it names a lane that is quiet in these numbers"
        elif any(p.search(line["text"]) or p.search(line.get("ask") or "") for p in secret):
            why = "it matches a secret pattern"
        if why:
            dropped.append({**line, "why": why})
            continue
        line["cites"] = cited
        line["tickets"] = [t for t in line.get("tickets", []) if t in every]
        if line.get("dial") and (line["dial"] not in ds or ds[line["dial"]].get("person") or line["part"] != "TUNING"):
            line["dial"] = None                       # rule 3: a person's dial is never proposed
        if line["part"] == "TUNING" and not line.get("ask"):
            line["ask"] = f"What do you make of this: {line['text'].rstrip('.')}?"
        if line["part"] != "TUNING":
            line["ask"] = None
        line["numbers"] = {c: facts[c][0] for c in cited}
        line["routes"] = routes(line)
        kept.append(line)
    return kept, dropped


def helped_lines(res):
    """OPEN NOTES for each promise resonance.py watched: did it help? Written here, with no model."""
    out = []
    for k, w in enumerate(res.get("watch", [])):
        unit = {"SUSTAIN": " days", "RING": " days", "RESPONSE": " hours", "TEMPO": " a week"}.get(w["metric"], "")
        text = (f"{w['what']}: {w['metric']} went from {w['before']}{unit} in {w['before cycle']} to {w['after']}{unit}: "
                f"{w['verdict']}.")
        lane = w["scope"] if w["scope"] in LANES else None
        line = {"part": "OPEN NOTES", "text": text, "cites": [f"watch/{k}"], "tickets": [], "field": None if lane else None,
                "daemons": [lane] if lane else [], "dial": None, "ask": None, "numbers": {f"watch/{k}": w["after"]},
                "watch": w["verdict"], "from": w["from"]}
        line["routes"] = routes(line) + ([f"oneone:{lane}"] if lane else []) + (["finetuning"] if w["from"] == "dial" else [])
        out.append(line)
    return out


def notes(res, lines, secret=(), by=None):
    """The whole of liner.json."""
    kept, dropped = check(lines, res, secret)
    kept += helped_lines(res)
    head = next((l["text"] for l in kept if l["part"] == "IN RESONANCE"), None)
    return {"draft": True, "cycle": res["cycle"], "long": res["long"], "dates": res["dates"], "by": by,
            "made": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="minutes"),
            "headline": head, "parts": PARTS, "lines": kept, "dropped": dropped}


def about(res):
    """What the Cadence Conductor reads: the KEYs and their numbers, nothing else."""
    f = rs.facts(res)
    keep = [k for k in f if k.startswith(("cycle/", "revolution/Unified", "watch/")) or k.endswith("/HEALTH")]
    return "\n".join(f"{k} = {f[k][0]}" + (f" ({', '.join(f[k][1][:6])}{'...' if len(f[k][1]) > 6 else ''})" if f[k][1] else "")
                     for k in keep if f[k][0] not in (None, []))[:7800]


# ---- the session ------------------------------------------------------------------------------------------------------
def cadence():
    """(lane, its daemon {species, name}) of the Cadence Conductor, from EUDAIMONIA's company log; None if none is known."""
    import retro
    try:
        log = tk.site(tk.Redmine("ops"), tk.EUDAIMONIA, "/api/company/log", timeout=10)
        lane = next(d["lane"] for d in log.get("daemons", []) if d.get("role") == "cadence-conductor")
        return lane, retro.Site().daemons().get(lane)
    except (SystemExit, OSError, StopIteration, KeyError, TypeError, AttributeError, retro.Trouble):
        return None


def waiting():
    """The cycles that have ended with final numbers and no LINER NOTES, oldest first."""
    out = []
    for p in sorted((rs.ROOT / "FRM").glob("*/resonance.json")):
        try:
            res = json.loads(p.read_text())
        except (OSError, ValueError):
            continue
        if res.get("final") and not (p.parent / "liner.json").exists():
            out.append((tk.frm_named(res["cycle"])["n"], p, res))
    return [(p, r) for _, p, r in sorted(out, key=lambda x: x[0])]


def due(offline=False):
    """Write the LINER NOTES of the latest cycle that waits for them; say why not, when not."""
    import retro
    todo = waiting()
    if not todo:
        return print("LINER NOTES: none waiting")
    p, res = todo[-1]
    if offline:
        return print(f"LINER NOTES for {res['cycle']}: wait (offline)")
    try:
        retro.go_on()
        secret = retro.secret_patterns()
    except retro.Trouble as e:
        return print(f"LINER NOTES for {res['cycle']}: wait ({e})")
    who = cadence()
    if not who or not who[1]:
        return print(f"LINER NOTES for {res['cycle']}: wait (no Cadence Conductor is known on the site)")
    lane, daemon = who
    names = ", ".join(i for i, d in dials().items() if not d.get("person"))
    said = retro.say(daemon, HOW % {"name": daemon["name"], "dials": names}, about(res), tokens=900)
    if not said.strip():
        return print(f"LINER NOTES for {res['cycle']}: wait (the hub gave no answer)")
    out = notes(res, parse(said), secret, by={"lane": lane, **daemon})
    rs.write(p.parent / "liner.json", out)
    print(f"wrote {(p.parent / 'liner.json').relative_to(rs.ROOT)}: {len(out['lines'])} lines kept, {len(out['dropped'])} dropped")


def check_file(path):
    draft = json.loads(Path(path).read_text())
    res = json.loads((rs.folder(tk.frm_named(draft["cycle"])) / "resonance.json").read_text())
    kept, dropped = check(draft["lines"], res)
    for l in kept:
        print(f"KEPT     {l['part']:<12} {l['text']}\n         -> {', '.join(l['routes'])}")
    for l in dropped:
        print(f"DROPPED  {l['part']:<12} {l['text']}\n         ({l['why']})")
    return 0


def latest(before=None):
    """The newest liner.json kept (of a cycle before `before`, a cycle's n, if given), or None."""
    got = []
    for p in (rs.ROOT / "FRM").glob("*/liner.json"):
        try:
            o = json.loads(p.read_text())
            n = tk.frm_named(o["cycle"])["n"]
        except (OSError, ValueError, KeyError, SystemExit):
            continue
        if before is None or n < before:
            got.append((n, o))
    return max(got, key=lambda x: x[0])[1] if got else None


def routed(liner, route):
    """The lines of a liner.json that go to `route` (navigator, conductor:<Field>, oneone:<lane>, finetuning, ...)."""
    return [l for l in (liner or {}).get("lines", []) if route in l.get("routes", [])]
