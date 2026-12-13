#!/usr/bin/env python3
"""T-841, T-842: PARALLAX, two parts of the company meeting across, with no reporting line between them (CEREMONIES,
eudaimonia docs/superpowers/specs/2026-12-13-ceremonies-design.md section 8; its plan, steps 5.2 and 5.3).

    python3 tools/parallax.py                   # the year's plan, and what is due today (writes nothing)
    python3 tools/parallax.py --write           # keep the plan (FRM/parallax/plan.json) and write what is due:
                                                #   FRM/<cycle>/parallax/<a>-<b>.json
    python3 tools/parallax.py --write --voice   # and voice each: <a>-<b>.mp3
    python3 tools/parallax.py --again --write   # make the plan anew from today (a frequency turned does this itself)
    python3 tools/parallax.py --request game --with hub --write   # REQUESTED: one asked for, outside the plan
    python3 tools/parallax.py --file-ideas      # the carry-home lines you took in WAITING ON YOU, into the Backlog

WHO (decided, the user, 2026-12-13): any two with no reporting line between them, in any direction: across Fields,
Conductor to Conductor, an engineer to another Field's Conductor. Never a report and its own manager: that is a 1:1.
The reporting lines are EUDAIMONIA's (E-95, /api/company/lines), as the 1:1s read them.

WHEN: THE DIALS' "Parallax" (E-99): once a month, once a Revolution (in its Horizon cycle), or once a quarterly harvest
(two Revolutions, in the second's Horizon). The plan covers the year from the period it was made in.

THE ROTATION (no model, no approval each time; the user may swap or drop a pair on the site):
1. every eligible pair;
2. nearest work first: the rare words their tickets' titles share (the score PR 61's `whoknows` will give), and a Field
   in common;
3. dealt into the year's periods, each daemon in one or two a period (DOSE), so that every pair meets within the year
   (where a year has too few periods for that, a quarterly harvest's, the dose grows until it does); each spread over its
   period's working days;
4. a pair whose last Parallax sparked something meets again once every pair has met once (pruning: a quiet one waits
   for next year).

T-856 (RESONANCE): among a period's pairs, one where a Field is strong where the other's is weak (SUSTAIN, PITCH or
RESPONSE, from the newest resonance.json) is preferred, still with no model in the choosing, and its question 2 is
seeded with it: "Platform holds a ticket 0.4 days where Worlds holds it 2.1: what might Worlds borrow?"

WHAT: no status, three questions (the FRM book, World 4); made as a 1:1 is, recorded ahead between two daemons, new each
time from each daemon's brief (tools/brief.py). With a person only the daemon's opener is made; the rest is live on the
site. Each ends with what each carries home, and whether it sparked anything. A carry-home line that sparked is offered
to the user in WAITING ON YOU as an idea for the next ThinkUp (the company log's IDEA, written as the daemon's lane);
one the user takes becomes a ticket in the Backlog (--file-ideas, run by the metronome where Redmine answers). A
Parallax decides nothing. Every word DRAFT; every line respelled (daymon) for the voice only.
"""
import argparse
import collections
import datetime
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brief as br  # noqa: E402
import oneone as oo  # noqa: E402
import syncup as su  # noqa: E402
import tickets as tk  # noqa: E402

DOSE = 2                                            # the book's dose: one or two a daemon a period
FREQS = {"month": "once a month", "revolution": "once a Revolution", "harvest": "once a quarterly harvest"}
PLAN = su.ROOT / "FRM" / "parallax" / "plan.json"
QUESTIONS = ["What are you seeing in your Field right now that surprised you?",
             "What pattern from your world might apply to mine?",
             "What is one thing each of us will carry back home?"]

TALK = """Write a PARALLAX between %(a)s and %(b)s, two members of a small team from different parts of it, spoken aloud. It
is not a status meeting and decides nothing: it is to see each other's world. They take three questions in turn:
1. %(q1)s
2. %(q2)s
3. %(q3)s
Speak only of what is current, from the briefs below, and never make up a fact. If it drifts into status, one of them
brings it back to the questions. Between 10 and 18 lines. EVERY line begins with who is speaking, like this:
%(a)s: one or two short spoken sentences.
After the talk write exactly these lines:
ABOUT: one short sentence saying what they found.
CARRY %(a)s: the one thing %(a)s carries home.
CARRY %(b)s: the one thing %(b)s carries home.
SPARKED: yes if either carry-home line is a new idea worth a ticket, else no."""

OPENER = """You are %(a)s and you are about to start a PARALLAX with %(b)s, a person from another part of the company: not a
status meeting, but to see each other's world. Its first question is: %(q1)s Say one or two short spoken sentences: hello,
and your own answer to it, from your brief below. Speak only of what is below; never make up a fact. Reply with the
words alone."""


# ---- who pairs, and how near -------------------------------------------------------------------------------------------
def field_of(lane):
    return next((f for f, ls in su.FIELDS.items() if lane in ls), None)


def lanes():
    return [l for ls in su.FIELDS.values() for l in ls]


def linked(lines):
    """Every reporting line, either way, as a set of frozensets."""
    return {frozenset((l["report"], l["manager"])) for l in lines}


def eligible(ls, lines):
    """Every pair with no reporting line between them, each as a sorted tuple."""
    no = linked(lines)
    return [(a, b) for i, a in enumerate(sorted(ls)) for b in sorted(ls)[i + 1:] if frozenset((a, b)) not in no]


def nearness(issues, ls):
    """{(a, b): how near their work sits}: the rare words their tickets' titles share, each weighed by how few lanes use
    it, and a half for a Field in common."""
    mine = {l: set().union(*[su.words(t["title"]) for t in su.own(issues, l)] or [set()]) for l in ls}
    df = collections.Counter(w for l in ls for w in mine[l])
    out = {}
    for i, a in enumerate(sorted(ls)):
        for b in sorted(ls)[i + 1:]:
            shared = sum(1 / df[w] for w in mine[a] & mine[b] if df[w] <= max(2, len(ls) // 3))
            out[(a, b)] = round(shared + (0.5 if field_of(a) == field_of(b) else 0), 3)
    return out


def group(a, b, conductors=()):
    """The two parts of the company a pair joins: CONDUCTORS <-> CONDUCTORS, else Field <-> Field (a person's part is
    NAVIGATORS)."""
    def part(x):
        if oo.person(x):
            return "NAVIGATORS"
        return "CONDUCTORS" if x in conductors else (field_of(x) or x).upper()
    return " <-> ".join(sorted((part(a), part(b))))


# ---- T-856: strong where the other is weak ----------------------------------------------------------------------------
CONTRAST = {"SUSTAIN": ("holds a ticket", "days", -1), "RESPONSE": ("answers a review in", "hours", -1),
            "PITCH": ("lands", "of what it grooms", 1)}


def resonance_now():
    """The newest resonance.json's Revolution numbers per Field, or {} (none written yet)."""
    import resonance as rs
    best = None
    for p in (su.ROOT / "FRM").glob("*/resonance.json"):
        try:
            o = json.loads(p.read_text())
            n = tk.frm_named(o["cycle"])["n"]
        except (OSError, ValueError, KeyError, SystemExit):
            continue
        if best is None or n > best[0]:
            best = (n, o)
    return {} if best is None else {f: v for f, v in best[1]["ranges"]["revolution"]["fields"].items() if f in rs.su.FIELDS}


def contrast(fa, fb, fields):
    """{metric, strong, weak, values} for the two Fields' widest gap, or None: a lower SUSTAIN or RESPONSE at most two
    thirds of the other's, or a PITCH twenty points higher."""
    if not fa or not fb or fa == fb or fa not in fields or fb not in fields:
        return None
    best = None
    for m, (_, _, better) in CONTRAST.items():
        x, y = fields[fa][m]["value"], fields[fb][m]["value"]
        if x is None or y is None:
            continue
        strong, weak = (fa, fb) if (x - y) * better > 0 else (fb, fa)
        sv, wv = (x, y) if strong == fa else (y, x)
        gap = (wv / sv if sv else 0) if better < 0 else (sv - wv) * 5
        if (gap >= 1.5 if better < 0 else gap >= 1) and (best is None or gap > best[0]):
            best = (gap, {"metric": m, "strong": strong, "weak": weak, "values": {strong: sv, weak: wv}})
    return best and best[1]


def seed(c):
    """Question 2, seeded with a contrast."""
    if not c:
        return QUESTIONS[1]
    say, unit, _ = CONTRAST[c["metric"]]
    s, w = c["strong"], c["weak"]
    v = c["values"]
    if c["metric"] == "PITCH":
        told = f"{s} {say} {round(100 * v[s])}% {unit} where {w} {say} {round(100 * v[w])}%"
    elif c["metric"] == "SUSTAIN":
        told = f"{s} {say} {v[s]} {unit} where {w} holds one {v[w]}"
    else:
        told = f"{s} {say} {v[s]} {unit} where {w} takes {v[w]}"
    return f"{QUESTIONS[1]} ({c['metric']}: {told}. What might {w} borrow?)"


# ---- the year ----------------------------------------------------------------------------------------------------------
def month_end(d):
    return (d.replace(day=28) + datetime.timedelta(days=4)).replace(day=1) - datetime.timedelta(days=1)


def periods(freq, day):
    """The plan's year from the period `day` is in: [{name, start, end, from, to}], from..to being when it may meet."""
    until = day.replace(year=day.year + 1)
    out = []
    if freq == "month":
        d = day.replace(day=1)
        while d < until.replace(day=1) and len(out) < 12:
            out.append({"name": f"{d:%B %Y}", "start": d, "end": month_end(d), "from": d, "to": month_end(d)})
            d = month_end(d) + datetime.timedelta(days=1)
        return out
    rev = tk.frm_cycle_on(day)["revolution"]
    step = 2 if freq == "harvest" else 1
    if freq == "harvest" and rev % 2 == 0:
        rev -= 1                                       # a harvest is two Revolutions, R1 and R2, R3 and R4 ...
    while True:
        cys = [c for r in range(rev, rev + step) for c in tk.frm_revolution(r)]
        if cys[0]["start"] >= until:
            return out
        h = cys[-1]                                    # in the (last) Horizon cycle
        out.append({"name": f"R{rev}" if step == 1 else f"R{rev} and R{rev + 1}", "start": cys[0]["start"], "end": h["end"],
                    "from": h["start"], "to": h["end"]})
        rev += step


def working(start, end, days=None):
    """The working days from start to end: `days` the seven from Sunday (EUDAIMONIA's WORKING HOURS), else Monday to Friday."""
    out, d = [], start
    while d <= end:
        w = d.isoweekday() % 7
        if (days[w] if days else 1 <= w <= 5):
            out.append(d)
        d += datetime.timedelta(days=1)
    return out or [start]


def deal(pairs, near, ps, dose=DOSE, days=None, sparked=(), not_before=None):
    """(slots, uncovered): pairs dealt into the periods nearest first, each daemon in at most `dose` a period; once all
    have met, the pairs that `sparked` fill what room is left, once each. Each slot's day spread over its period."""
    order = sorted(pairs, key=lambda p: (-near.get(p, 0), p))
    left, again, slots = list(order), [p for p in order if p in set(map(tuple, sparked))], []
    for per in ps:
        count, chosen, repeats = collections.Counter(), [], not left    # repeats only once every pair has met
        for p in (again if repeats else left):
            if all(count[x] < dose for x in p) and p not in chosen:
                chosen.append(p)
                count.update(p)
        if repeats:
            again = [p for p in again if p not in chosen]
        left = [p for p in left if p not in chosen]
        lo = max(per["from"], not_before) if not_before else per["from"]
        wd = working(lo, per["to"], days) if lo <= per["to"] else working(per["to"], per["to"], days)
        for k, (a, b) in enumerate(chosen):
            slots.append({"a": a, "b": b, "period": per["name"], "date": wd[k * len(wd) // len(chosen)].isoformat(),
                          "near": near.get((a, b), 0)})
    return slots, left


def apply(slots, changes):
    """The user's changes, on the site (E-100): a dropped pair is gone; two swapped pairs trade their days."""
    out = [dict(s) for s in slots if [s["a"], s["b"]] not in [sorted(x) for x in changes.get("dropped", [])]]
    for sw in changes.get("swapped", []):
        x, y = sorted(sw[0]), sorted(sw[1])
        i = next((s for s in out if [s["a"], s["b"]] == x), None)
        j = next((s for s in out if [s["a"], s["b"]] == y), None)
        if i and j:
            i["date"], j["date"], i["period"], j["period"] = j["date"], i["date"], j["period"], i["period"]
    return sorted(out, key=lambda s: (s["date"], s["a"], s["b"]))


def plan(freq, day, ls, lines, issues, days=None, sparked=()):
    ps = periods(freq, day)
    pairs, near = eligible(ls, lines), nearness(issues, ls)
    fields = resonance_now()                           # T-856: a pair strong where the other is weak comes first
    for p in pairs:
        if contrast(field_of(p[0]), field_of(p[1]), fields):
            near[p] = near.get(p, 0) + 1
    for dose in range(DOSE, DOSE + 3):                # full coverage in a year comes first: a few periods need a bigger dose
        slots, uncovered = deal(pairs, near, ps, dose=dose, days=days, sparked=sparked, not_before=day)
        if not uncovered:
            break
    return {"draft": True, "frequency": freq, "dose": dose, "made": day.isoformat(), "from": ps[0]["start"].isoformat(),
            "until": ps[-1]["end"].isoformat(), "periods": [{"name": p["name"], "from": p["from"].isoformat(),
                                                             "to": p["to"].isoformat()} for p in ps],
            "pairs": len(pairs), "slots": slots, "uncovered": [list(p) for p in uncovered]}


# ---- one Parallax ------------------------------------------------------------------------------------------------------
def parse(text, names):
    """(lines, about, carry, sparked) from the model's talk."""
    lines, about, carry, sparked = [], "", [], False
    for raw in text.splitlines():
        line = raw.strip()
        m = re.match(r"CARRY\s+([A-Za-z0-9 .'-]+?):\s*(.+)$", line, re.I)
        if line.upper().startswith("ABOUT:"):
            about = line[6:].strip()
        elif m:
            if m.group(1).strip().lower() in names:
                carry.append({"who": names[m.group(1).strip().lower()], "text": m.group(2).strip()})
        elif line.upper().startswith("SPARKED:"):
            sparked = line[8:].strip().lower().startswith("y")
        else:
            m = re.match(r"([A-Za-z0-9 .'-]+?):\s*(.+)$", line)
            if m and m.group(1).strip().lower() in names and len(lines) < oo.LINES_MOST:
                lines.append({"speaker": names[m.group(1).strip().lower()], "text": m.group(2).strip(), "face": oo.face(m.group(2))})
    return lines, about, carry, sparked


def brief_of(issues, who, now, due_, cy, conductors):
    if who in conductors.values():
        f = next(f for f, l in conductors.items() if l == who)
        return br.words(br.engineer(issues, who, now, due_)) + "\n" + br.words(br.conductor(issues, f, now, due_))
    return oo.brief_of(issues, who, now, due_, cy)


def make(a, b, issues, day, cy, now, due_=None, think=None, conductors=None, requested=False):
    """One Parallax, as it is written. `think`: the house's model (demoaudio.think); without one, the briefs alone. A
    person is always `b`."""
    conductors = conductors or {}
    w, d = su.week_day(day, cy)
    briefs = {a: brief_of(issues, a, now, due_, cy, conductors), b: brief_of(issues, b, now, due_, cy, conductors)}
    out = {"draft": True, "cycle": cy["name"], "long": cy["long"], "week": w, "day": d, "date": day.isoformat(),
           "a": a, "b": b, "group": "REQUESTED" if requested else group(a, b, set(conductors.values())),
           "live": oo.person(b), "questions": QUESTIONS, "briefs": briefs, "lines": [], "about": "", "carry": [],
           "sparked": None}
    if not think:
        return out
    facts = f"{a}'s brief:\n{briefs[a]}\n\n{b}'s brief:\n{briefs[b]}"
    if oo.person(b):                                   # the opener ahead, the rest live on the site (E-100)
        text = think(OPENER % {"a": a, "b": "the Navigator", "q1": QUESTIONS[0]}, facts).strip()
        opener = re.sub(r"^[A-Za-z0-9 .'-]+:\s*", "", text.splitlines()[0] if text else "")
        out["lines"] = [{"speaker": a, "text": opener, "face": oo.face(opener)}] if opener else []
        return out
    c = contrast(field_of(a), field_of(b), resonance_now())     # T-856
    out["questions"] = [QUESTIONS[0], seed(c), QUESTIONS[2]]
    if c:
        out["contrast"] = c
    q = dict(zip(("q1", "q2", "q3"), out["questions"]))
    lines, about, carry, sparked = parse(think(TALK % {"a": a, "b": b, **q}, facts), {a.lower(): a, b.lower(): b})
    out.update(lines=lines, about=about, carry=carry, sparked=sparked)
    return out


def folder(cy):
    return oo.folder(cy).parent / "parallax"


def path_of(a, b, day):
    return folder(tk.frm_cycle_on(day)) / f"{a}-{b}.json"


def made():
    """{(a, b): [their Parallaxes, oldest first]}, every one written so far."""
    out = collections.defaultdict(list)
    for p in sorted((su.ROOT / "FRM").glob("*/parallax/*.json")):
        try:
            o = json.loads(p.read_text())
            out[tuple(sorted((o["a"], o["b"])))].append(o)
        except (OSError, ValueError, KeyError):
            continue
    return out


def sparked_pairs(seen):
    return sorted(p for p, os_ in seen.items() if os_ and os_[-1].get("sparked"))


# ---- the site ----------------------------------------------------------------------------------------------------------
def frequency():
    """THE DIALS' parallax (E-99), read as the ops lane; else where the dial starts in FRM/dials.json."""
    try:
        got = tk.site(tk.Redmine("ops"), tk.EUDAIMONIA, "/api/dials", timeout=10)
        return next(d["value"] for d in got["dials"] if d["id"] == "parallax")
    except (SystemExit, OSError, KeyError, TypeError, StopIteration):
        dials = json.loads((su.ROOT / "FRM" / "dials.json").read_text())["dials"]
        return next(d["start"] for d in dials if d["id"] == "parallax")


def changes():
    """The user's swaps and drops (E-100); none if they can't be read."""
    try:
        return tk.site(tk.Redmine("ops"), tk.EUDAIMONIA, "/api/parallax/changes", timeout=10)
    except (SystemExit, OSError, KeyError, TypeError):
        return {}


def offer_ideas(o):
    """Each carry-home line of one that sparked, offered to the user as an IDEA, written as its own lane."""
    if not o.get("sparked"):
        return 0
    n = 0
    for c in o["carry"]:
        if oo.person(c["who"]):
            continue
        other = o["b"] if c["who"] == o["a"] else o["a"]
        try:
            tk.site(tk.Redmine(c["who"]), tk.EUDAIMONIA, "/api/company/log",
                    {"do": "idea", "title": c["text"][:200], "words": f"From a Parallax with {other}, {o['date']}: {o['about']}"[:900]})
            n += 1
        except (SystemExit, OSError):
            pass
    return n


def file_ideas():
    """Each IDEA the user took, into the Backlog as a ticket of its lane's project; then marked filed on the log."""
    rm = tk.Redmine("ops")
    log = tk.site(rm, tk.EUDAIMONIA, "/api/company/log", timeout=10)
    for e in log.get("entries", []):
        if e.get("kind") != "IDEA" or e.get("state") != "taken":
            continue
        lane = e["fields"]["lane"]
        project = "eudaimonia" if lane == "playground" else "embodied" if lane == "body" else \
            "companion" if lane in ("app", "esp32", "pi-zero", "hub") else "daemons"
        ran = subprocess.run([sys.executable, str(su.ROOT / "tools" / "tickets.py"), "new", "--lane", lane, "--project", project,
                              "--title", e["title"], "--from", f"the user, taking a Parallax's idea ({e['fields'].get('words', '')[:120]})"],
                             capture_output=True, text=True)
        m = re.search(r"\b([TCEB]-\d+): opened", ran.stdout)
        if not m:
            print(f"  {lane}: {e['title'][:60]}: not filed ({(ran.stderr or ran.stdout).strip()[-200:]})")
            continue
        key = m.group(1)
        tk.site(tk.Redmine(lane), tk.EUDAIMONIA, "/api/company/log", {"do": "filed-idea", "id": e["id"], "ticket": key})
        print(f"  {lane}: {e['title'][:60]} -> the Backlog {key}")


# ---- the run -----------------------------------------------------------------------------------------------------------
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--day", type=datetime.date.fromisoformat)
    ap.add_argument("--write", action="store_true", help="keep the plan and write what is due (one already there is kept)")
    ap.add_argument("--again", action="store_true", help="make the plan anew from today; with --request, write over")
    ap.add_argument("--voice", action="store_true", help="with --write: voice each daemon-to-daemon Parallax")
    ap.add_argument("--request", metavar="A", help="REQUESTED: one asked for by hand, outside the plan")
    ap.add_argument("--with", dest="with_", metavar="B", help="with --request: who with (a lane, or navigator for you)")
    ap.add_argument("--frequency", choices=sorted(FREQS), help="instead of THE DIALS'")
    ap.add_argument("--file-ideas", action="store_true", help="the ideas you took, into the Backlog (needs Redmine)")
    ap.add_argument("--offline", action="store_true", help="no model, no site: the briefs alone, every lane with the Navigator")
    ap.add_argument("--export", type=Path, default=su.EXPORT, help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    if a.file_ideas:
        file_ideas()
        return 0
    day = a.day or datetime.date.today()
    now = datetime.datetime.combine(day, datetime.time(12), datetime.timezone.utc)
    cy = tk.frm_cycle_on(day)
    if cy is None:
        raise SystemExit(f"no cycle on {day}")
    lines = (None if a.offline else oo.site_lines()) or oo.fallback_lines()
    conductors, days = ({}, None) if a.offline else su.company()
    data = json.loads(Path(a.export).read_text())
    issues = [i for p in data["projects"].values() for i in p["issues"]]
    due_ = br.cycle_ends([v for p in data["projects"].values() for v in p.get("versions", [])])
    think = None
    if a.write and not a.offline:
        import demoaudio as da
        think = da.think

    if a.request:
        b = a.with_ or "navigator"
        if b == a.request or (not oo.person(b) and b not in lanes()) or a.request not in lanes():
            raise SystemExit("--request A --with B: two lanes, or a lane and navigator")
        if frozenset((a.request, b)) in linked(lines):
            raise SystemExit(f"{a.request} and {b} have a reporting line: that is a 1:1 (tools/oneone.py)")
        x, y = (a.request, b) if oo.person(b) else tuple(sorted((a.request, b)))
        todo = [(x, y, day)]
    else:
        freq = a.frequency or ("month" if a.offline else frequency())
        kept = json.loads(PLAN.read_text()) if PLAN.exists() else None
        if a.again or not kept or kept.get("frequency") != freq or kept.get("until", "") < day.isoformat():
            seen = made()
            kept = plan(freq, day, lanes(), lines, issues, days, sparked_pairs(seen))
            print(f"PARALLAX, {FREQS[freq]}: a new plan for {kept['from']} to {kept['until']}, {kept['pairs']} pairs, "
                  f"up to {kept['dose']} a daemon a period"
                  + (f"; {len(kept['uncovered'])} will not meet this year: {kept['uncovered']}" if kept["uncovered"] else ", every pair within the year"))
            if a.write:
                PLAN.parent.mkdir(parents=True, exist_ok=True)
                PLAN.write_text(json.dumps(kept, indent=1) + "\n")
        slots = apply(kept["slots"], {} if a.offline else changes())
        per = next((p for p in kept["periods"] if p["from"] <= day.isoformat() <= p["to"]), None)
        todo = [(s["a"], s["b"], datetime.date.fromisoformat(s["date"])) for s in slots
                if per and s["period"] == per["name"] and s["date"] <= day.isoformat()]
        nxt = [s for s in slots if s["date"] > day.isoformat()][:3]
        print(f"{per['name'] if per else 'between periods'}: {len(todo)} due"
              + ("; next " + ", ".join(f"{s['a']} <-> {s['b']} {s['date']}" for s in nxt) if nxt else ""))
    for x, y, when in todo:
        p = path_of(x, y, when)
        print(f"{group(x, y, set(conductors.values())):<26} {x} <-> {y}" + ("  (with a person: the opener ahead, the rest live)" if oo.person(y) else ""))
        if not a.write:
            continue
        if p.exists() and not (a.request and a.again):     # --again remakes the plan, never one already held
            print(f"  kept: {p.relative_to(su.ROOT)}")
            continue
        o = make(x, y, issues, when, tk.frm_cycle_on(when), now, due_, think, conductors, requested=bool(a.request))
        p.parent.mkdir(parents=True, exist_ok=True)
        if a.voice and o["lines"]:
            got = su.recipes(sorted({l["speaker"] for l in o["lines"]}))
            if all(l["speaker"] in got for l in o["lines"]):
                o["daemons"] = {l: n for l, (n, _) in got.items()}
                o["audio"], o["duration"] = su.record(o["lines"], {l: r for l, (_, r) in got.items()}, p.parent, p.stem,
                                                      f"PARALLAX, {x} and {y}")
        tmp = p.with_suffix(".json.new")
        tmp.write_text(json.dumps(o, indent=1, ensure_ascii=False) + "\n")
        os.replace(tmp, p)
        n = 0 if a.offline else offer_ideas(o)
        print(f"  wrote {p.relative_to(su.ROOT)}" + (f"; {n} idea(s) offered in WAITING ON YOU" if n else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
