#!/usr/bin/env python3
"""RESONANCE: the company's numbers, counted with no model (T-851, T-852; eudaimonia docs/superpowers/specs/
2026-12-13-resonance-design.md; its plan, stage 1), and the LINER NOTES' check (T-853, T-854; stage 3).

    python3 tools/resonance.py                      # this cycle's numbers, said (writes nothing)
    python3 tools/resonance.py --write              # write FRM/<cycle>/resonance.json, and the cycle before's, final,
                                                    #   once it has ended
    python3 tools/resonance.py --cycle R1C2F        # one cycle's, as of its end (or today, if it has not ended)
    python3 tools/resonance.py --write --notes      # and, for a cycle that has ended with no LINER NOTES yet, the
                                                    #   Cadence Conductor's session writes FRM/<cycle>/liner.json
    python3 tools/resonance.py --check-notes FILE   # check a draft of LINER NOTES against its cycle's numbers

THE NUMBERS (no model; all DRAFT words, FRM/README.md's *Words*): for this cycle, its Revolution and the year of THE
SCORE, per Field (and the Unified Field) and per lane --
  TEMPO        tickets closed a week; ACCELERANDO (or RITARDANDO) the last seven days against the seven before
  PHRASE       what a cycle landed: its own tickets closed by its end; ACCELERANDO against the cycle before
  SUSTAIN      claimed (first In progress) to closed, the median, in days
  RING         opened to closed, the median, in days
  PITCH        of what grooming put in a cycle, the share that landed
  CHORD        tickets a lane holds at once (In progress, Code Review), against THE DIALS' "at-once"
  TIES         a cycle's tickets still open at its end
  OVERTONES    tickets put into a cycle after its grooming
  ECHOES       closed, then opened again
  RESTS        a ticket that went to wait on someone (Awaiting Feedback, Blocked)
  RESPONSE     Code Review asked to answered, the median, in hours; for a lane also what it GAVE to other Fields
  TIMBRE       the mix of what closed: feature, bug, docs, debt (read from the title by the words in KINDS)
  THE SWELL    each day of the cycle: scope, started, done, and the AFL pace (grooming.json's) as a line
  HEALTH       CONSONANT, TENSE or DISSONANT for each Field, with the rule that chose it (HEALTH_RULES)

Every number carries the tickets behind it. A lane that is new, away (HR's time off) or with fewer than five closes in a
range is `quiet` there, and the LINER NOTES write nothing about it. **No field orders lanes**: lanes are kept in
FRM/COMPANY.md's order, never sorted by a number, here, in the API or on the page (COMPANY.md's anti-goal).

It also reports "did it help?" (stage 4.4): a 1:1 commitment (FRM/*/oneones/*.json `moves`) or a turned dial (THE
DIALS' `why`) that names a number gets that number before and after, and a verdict: helped, no change or worse.

The tickets are the nightly export (docs/tickets/redmine-export.json); --live reads Redmine itself. HR's time off and
THE DIALS come from EUDAIMONIA as the ops lane, unless --offline (then no lane is away and each dial is where it starts).
"""
import argparse
import datetime
import json
import os
import re
import statistics
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import syncup as su  # noqa: E402  (FIELDS, the export, a ticket's lane and title)
import tickets as tk  # noqa: E402

ROOT = su.ROOT
UTC = datetime.timezone.utc
QUIET_CLOSES = 5                               # fewer closes than this in a range: quiet
NEW_DAYS = 14                                  # a lane whose first ticket is younger than this: new
WORKING = {"In progress", "Code Review"}       # FRM/statuses.json's group "working": what CHORD counts
REST = {"Awaiting Feedback", "Blocked", "Needs decision"}     # Needs decision: retired, its name for a question
RETIRED_IDS = {"1": "Ready", "4": "Needs decision", "10": "Cycle Backlog"}   # ids no ticket holds now (T-650's old names)
GONE = {"Closed", "Superseded"}
KINDS = [("bug", re.compile(r"\b(fix|fixes|fixed|bug|broken|breaks|crash\w*|wrong|fails?|failing|regression|stale|missing)\b", re.I)),
         ("debt", re.compile(r"\b(refactor\w*|tidy|tidied|clean\s?up|cleanup|remove|rename\w*|migrat\w*|retire\w*|split|move)\b", re.I)),
         ("docs", re.compile(r"\b(docs?|manual|wiki|readme|book|guide|words?|changelog|handbook)\b", re.I))]
# Better when the number goes up (+1) or down (-1): "did it help?" and the health rules read this
DIRECTION = {"TEMPO": 1, "PHRASE": 1, "PITCH": 1, "SUSTAIN": -1, "RING": -1, "CHORD": -1, "TIES": -1, "OVERTONES": -1,
             "ECHOES": -1, "RESTS": -1, "RESPONSE": -1}
METRICS = list(DIRECTION) + ["TIMBRE"]
SAME = 0.10                                    # within ten per cent is "no change"
HEALTH_RULES = [
    "DISSONANT: done is more than 35 points behind the cycle's elapsed share, or three or more ECHOES, or more than half "
    "the Field's open cycle tickets RESTING",
    "TENSE: done is more than 15 points behind, or a lane's CHORD is past the dial, or a ticket has RESTED over three days",
    "CONSONANT: otherwise"]


# ---- reading ----------------------------------------------------------------------------------------------------------
def utc(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


def at_end(day):
    """The last moment of a day, UTC (a cycle ends on its Sunday)."""
    return datetime.datetime.combine(day + datetime.timedelta(days=1), datetime.time(), UTC)


def at_start(day):
    return datetime.datetime.combine(day, datetime.time(), UTC)


def status_names(issues):
    out = dict(RETIRED_IDS)
    for i in issues:
        out[str(i["status"]["id"])] = i["status"]["name"]
    for s in json.loads((ROOT / "FRM" / "statuses.json").read_text())["statuses"]:
        out.setdefault(s["name"], s["name"])
    return out


def version_names(data):
    return {str(v["id"]): v["name"] for p in data["projects"].values() for v in p.get("versions", [])}


class Ticket:
    """One ticket's life, read off its journals: when it was opened, each status and cycle it passed through, and when."""

    def __init__(self, i, snames, vnames):
        self.key, self.title = su.title_of(i)
        self.lane = su.lane_of(i)
        self.opened = utc(i["created_on"])
        self.status = i["status"]["name"]
        self.closed = utc(i.get("closed_on")) if self.status == "Closed" else None
        st, ve = [], []
        for j in sorted(i.get("journals", []), key=lambda j: j["created_on"]):
            t = utc(j["created_on"])
            for d in j.get("details", []):
                if d.get("property") != "attr":
                    continue
                if d["name"] == "status_id":
                    st.append((t, snames.get(str(d.get("old_value")), f"#{d.get('old_value')}"),
                               snames.get(str(d.get("new_value")), f"#{d.get('new_value')}")))
                elif d["name"] == "fixed_version_id":
                    ve.append((t, vnames.get(str(d.get("old_value"))), vnames.get(str(d.get("new_value")))))
        self.statuses, self.versions = st, ve
        self.first_status = st[0][1] if st else self.status
        self.version = (i.get("fixed_version") or {}).get("name")
        self.first_version = ve[0][1] if ve else self.version
        self.started = next((t for t, _, n in st if n in WORKING), None)
        self.reopens = [t for t, o, n in st if o == "Closed" and n != "Closed"]
        self.reviews = [t for t, _, n in st if n == "Code Review"]
        self.rests = [(t, n) for t, _, n in st if n in REST]
        self.kind = "docs" if self.lane == "docs" else next((k for k, rx in KINDS if rx.search(self.title)), "feature")

    def status_at(self, t):
        if t < self.opened:
            return None
        s = self.first_status
        for when, _, new in self.statuses:
            if when > t:
                break
            s = new
        return s

    def version_at(self, t):
        if t < self.opened:
            return None
        v = self.first_version
        for when, _, new in self.versions:
            if when > t:
                break
            v = new
        return v

    def leaves_review(self, since):
        """The first moment after `since` that it left Code Review, or None."""
        return next((t for t, o, n in self.statuses if t > since and o == "Code Review" and n != "Code Review"), None)

    def rest_spans(self, until):
        """[(from, to)] it spent resting, up to `until`."""
        out, start = [], None
        for t, o, n in self.statuses:
            if t > until:
                break
            if n in REST and start is None:
                start = t
            elif n not in REST and start is not None:
                out.append((start, t))
                start = None
        if start is not None:
            out.append((start, until))
        return out


def review_answers(issues):
    """[(ticket key, the answering lane, when)]: T-652's **Approve** / **Changes needed** notes."""
    out = []
    for i in issues:
        key = su.title_of(i)[0]
        for j in i.get("journals", []):
            m = re.match(r"Lane (\S+)$", (j.get("user") or {}).get("name", ""))
            if m and re.match(r"\*\*(Approve|Changes needed)\*\*", (j.get("notes") or "").strip()):
                out.append((key, m.group(1), utc(j["created_on"])))
    return out


# ---- the ranges -------------------------------------------------------------------------------------------------------
def _cycles_until(end):
    out = []
    for cy in tk.frm_cycles():
        if cy["start"] > end:
            return out
        out.append(cy)


def ranges(cy, day):
    """{name: (from, to)} for the cycle, its Revolution, and the year of THE SCORE (from FRM's start, a year at most)."""
    rev = tk.frm_revolution(cy["revolution"])
    year_from = max(tk.FRM_START, day - datetime.timedelta(days=364))
    return {"cycle": (cy["start"], cy["end"]), "revolution": (rev[0]["start"], rev[-1]["end"]), "year": (year_from, day)}


def grooming_cut(cy, ts=()):
    """When grooming had placed a cycle's tickets: the last of the moves into it that came together around its grooming
    deadline (grooming.json's; else noon on its first day), so that a ticket moved in later is an OVERTONE."""
    try:
        g = json.loads((folder(cy) / "grooming.json").read_text())
        deadline = datetime.datetime.fromisoformat(g["deadline"]).replace(tzinfo=datetime.timezone(datetime.timedelta(hours=-5)))
    except (OSError, ValueError, KeyError):
        deadline = at_start(cy["start"]) + datetime.timedelta(hours=12)
    moves = sorted(when for t in ts for when, _, new in t.versions
                   if new == cy["name"] and deadline - datetime.timedelta(days=3) <= when <= deadline + datetime.timedelta(hours=24))
    if not moves:
        return deadline
    batches = [[moves[0]]]                      # moves no more than an hour apart; grooming's is the largest
    for when in moves[1:]:
        if when - batches[-1][-1] > datetime.timedelta(hours=1):
            batches.append([])
        batches[-1].append(when)
    return max(deadline, max(batches, key=len)[-1]) + datetime.timedelta(minutes=1)


def pace(cy):
    """{lane: AFL, closes a week} from the cycle's grooming.json; {} if it has none."""
    try:
        return {l["lane"]: float(l.get("pace") or 0) for l in json.loads((folder(cy) / "grooming.json").read_text())["lanes"]}
    except (OSError, ValueError, KeyError):
        return {}


# ---- counting ---------------------------------------------------------------------------------------------------------
def ids(ts):
    return sorted({t.key for t in ts}, key=lambda k: (k[0], int(re.sub(r"\D", "", k) or 0)))


def median_days(values):
    return round(statistics.median(values) / 86400, 2) if values else None


def change(now, before):
    """(percent, word): ACCELERANDO up, RITARDANDO down, steady within SAME."""
    if not before:
        return None, None
    p = round(100 * (now - before) / before)
    return p, "ACCELERANDO" if p > 100 * SAME else "RITARDANDO" if p < -100 * SAME else "steady"


def count_scope(ts, lanes, frm, to, now, answers, dial_at_once, field_of):
    """Every number for one scope (a set of lanes) over [frm, to], counted up to `now`."""
    lo, hi = at_start(frm), min(at_end(to), now)
    mine = [t for t in ts if t.lane in lanes]
    closed = [t for t in mine if t.closed and lo <= t.closed < hi]
    days = max(1.0, (hi - lo).total_seconds() / 86400)
    weeks = []
    w = lo
    while w < hi:
        e = min(w + datetime.timedelta(days=7), hi)
        got = [t for t in closed if w <= t.closed < e]
        weeks.append({"from": w.date().isoformat(), "count": len(got), "tickets": ids(got)})
        w = e
    last7 = [t for t in closed if t.closed >= hi - datetime.timedelta(days=7)]
    prev7 = [t for t in mine if t.closed and hi - datetime.timedelta(days=14) <= t.closed < hi - datetime.timedelta(days=7)]
    pct, word = change(len(last7), len(prev7))
    tempo = {"value": round(len(closed) / (days / 7), 1), "closed": len(closed), "weeks": weeks, "tickets": ids(closed),
             "change": pct, "word": word, "last7": ids(last7), "prev7": ids(prev7)}

    cys = [c for c in _cycles_until(to) if c["end"] >= frm and at_start(c["start"]) < hi]
    phrases = []
    for c in cys:
        end = min(at_end(c["end"]), now)
        landed = [t for t in mine if t.closed and at_start(c["start"]) <= t.closed < end and t.version_at(t.closed) == c["name"]]
        phrases.append({"cycle": c["name"], "count": len(landed), "tickets": ids(landed)})
    ppct, pword = change(phrases[-1]["count"], phrases[-2]["count"]) if len(phrases) > 1 else (None, None)
    phrase = {"value": phrases[-1]["count"] if phrases else 0, "cycles": phrases, "change": ppct, "word": pword,
              "tickets": phrases[-1]["tickets"] if phrases else []}

    held = [t for t in closed if t.started and t.started <= t.closed]
    sustain = {"value": median_days([(t.closed - t.started).total_seconds() for t in held]), "count": len(held), "tickets": ids(held)}
    ring = {"value": median_days([(t.closed - t.opened).total_seconds() for t in closed]), "count": len(closed), "tickets": ids(closed)}

    groomed, landed, ties, over = [], [], [], []
    for c in cys:
        cut, end = grooming_cut(c, ts), at_end(c["end"])
        g = [t for t in mine if t.version_at(cut) == c["name"] and t.status_at(cut) not in GONE]
        groomed += g
        landed += [t for t in g if t.closed and t.closed < min(end, now)]
        if end <= now:
            ties += [t for t in mine if t.version_at(end) == c["name"] and t.status_at(end) not in GONE]
        over += [t for t in mine if any(cut < when < min(end, now) and new == c["name"] and t.version_at(cut) != c["name"]
                                        for when, _, new in t.versions)]
    pitch = {"value": round(len(landed) / len(groomed), 2) if groomed else None, "groomed": ids(groomed), "landed": ids(landed),
             "tickets": ids(groomed)}

    holding = {l: [t for t in mine if t.lane == l and t.status_at(hi - datetime.timedelta(seconds=1)) in WORKING] for l in lanes}
    past = [l for l, h in holding.items() if dial_at_once and len(h) > dial_at_once]
    chord = {"value": sum(len(h) for h in holding.values()), "dial": dial_at_once, "per lane": {l: len(h) for l, h in holding.items()},
             "past the dial": past, "tickets": ids([t for h in holding.values() for t in h])}

    echoes = [t for t in mine if any(lo <= r < hi for r in t.reopens)]
    rested = [t for t in mine if any(lo <= r < hi for r, _ in t.rests)]
    resting_now = [t for t in mine if t.status_at(hi - datetime.timedelta(seconds=1)) in REST]
    long_rest = [t for t in mine for a, b in t.rest_spans(hi) if b - a > datetime.timedelta(days=3) and b > lo]
    rests = {"value": len(rested), "tickets": ids(rested), "now": ids(resting_now), "over three days": ids(long_rest)}

    by_key = {}
    for key, lane, when in answers:
        by_key.setdefault(key, []).append((when, lane))
    waits, waited = [], []
    for t in mine:
        for asked in t.reviews:
            if not lo <= asked < hi:
                continue
            ans = [w for w, l in by_key.get(t.key, []) if w > asked and l != t.lane]
            left = t.leaves_review(asked)
            first = min([x for x in ans + [left] if x], default=None)
            if first and first <= hi:
                waits.append((first - asked).total_seconds() / 3600)
                waited.append(t)
    response = {"value": round(statistics.median(waits), 1) if waits else None, "count": len(waits), "tickets": ids(waited)}
    gave, given = [], []
    if len(lanes) == 1:
        lane = next(iter(lanes))
        others = {t.key: t for t in ts if t.lane and t.lane != lane and field_of(t.lane) != field_of(lane)}
        for key, l, when in answers:
            if l != lane or key not in others or not lo <= when < hi:
                continue
            t = others[key]
            asked = max([a for a in t.reviews if a < when], default=None)
            if asked:
                gave.append((when - asked).total_seconds() / 3600)
                given.append(t)
        response["given to other Fields"] = {"value": round(statistics.median(gave), 1) if gave else None, "count": len(gave),
                                             "tickets": ids(given)}

    timbre = {k: {"value": n, "tickets": ids([t for t in closed if t.kind == k])}
              for k in ("feature", "bug", "docs", "debt") for n in [sum(1 for t in closed if t.kind == k)]}
    return {"TEMPO": tempo, "PHRASE": phrase, "SUSTAIN": sustain, "RING": ring, "PITCH": pitch, "CHORD": chord,
            "TIES": {"value": len(ties), "tickets": ids(ties)}, "OVERTONES": {"value": len(over), "tickets": ids(over)},
            "ECHOES": {"value": len(echoes), "tickets": ids(echoes)}, "RESTS": rests, "RESPONSE": response, "TIMBRE": timbre}


def swell(ts, lanes, cy, now, paces):
    """Each day of the cycle so far: scope (in the cycle by that day's end), started, done; and AFL's pace as a line."""
    mine = [t for t in ts if t.lane in lanes]
    out, d = [], cy["start"]
    a_day = sum(paces.get(l, 0) for l in lanes) / 7
    k = 0
    while d <= cy["end"] and at_start(d) < now:
        e = min(at_end(d), now)
        scope = [t for t in mine if t.version_at(e) == cy["name"] or (t.closed and t.closed < e and t.version_at(t.closed) == cy["name"]
                                                                       and t.closed >= at_start(cy["start"]))]
        started = [t for t in scope if t.started and t.started < e]
        done = [t for t in scope if t.closed and t.closed < e]
        k += 1
        out.append({"day": d.isoformat(), "scope": len(scope), "started": len(started), "done": len(done),
                    "pace": round(a_day * k, 1), "done tickets": ids(done)})
        d += datetime.timedelta(days=1)
    if out:
        out[-1]["scope tickets"] = ids(scope)
    return out


def health(scope_numbers, days, cy, now):
    """(state, reason, rule): HEALTH_RULES, in order."""
    if not days:
        return "CONSONANT", "The cycle has not begun.", HEALTH_RULES[2]
    last = days[-1]
    total = (at_end(cy["end"]) - at_start(cy["start"])).total_seconds()
    elapsed = min(1.0, (now - at_start(cy["start"])).total_seconds() / total)
    done = last["done"] / last["scope"] if last["scope"] else 1.0
    behind = round(100 * (elapsed - done))
    n = scope_numbers
    open_cycle = max(1, last["scope"] - last["done"])
    resting = sorted(set(n["RESTS"]["now"]) & set(last.get("scope tickets", [])))
    if behind > 35:
        return "DISSONANT", f"{last['done']} of {last['scope']} done with {round(100 * elapsed)}% of the cycle gone.", HEALTH_RULES[0]
    if n["ECHOES"]["value"] >= 3:
        return "DISSONANT", f"{n['ECHOES']['value']} ECHOES: tickets closed and opened again.", HEALTH_RULES[0]
    if len(resting) > open_cycle / 2 and len(resting) >= 2:
        return "DISSONANT", f"{len(resting)} of the cycle's open tickets RESTING, waiting on someone.", HEALTH_RULES[0]
    if behind > 15:
        return "TENSE", f"{last['done']} of {last['scope']} done with {round(100 * elapsed)}% of the cycle gone.", HEALTH_RULES[1]
    if n["CHORD"]["past the dial"]:
        return "TENSE", f"{', '.join(n['CHORD']['past the dial'])} holding more at once than the dial's {n['CHORD']['dial']}.", HEALTH_RULES[1]
    if n["RESTS"]["over three days"]:
        return "TENSE", f"{len(n['RESTS']['over three days'])} tickets RESTED over three days.", HEALTH_RULES[1]
    return "CONSONANT", f"{last['done']} of {last['scope']} done with {round(100 * elapsed)}% of the cycle gone.", HEALTH_RULES[2]


# ---- did it help? (stage 4.4) -----------------------------------------------------------------------------------------
METRIC_WORD = re.compile(r"\b(" + "|".join(DIRECTION) + r")\b")


def verdict(metric, before, after):
    if before is None or after is None:
        return "not yet known"
    if before == after or (before and abs(after - before) / abs(before) <= SAME):
        return "no change"
    better = (after - before) * DIRECTION[metric] > 0
    return "helped" if better else "worse"


def promises(dial_turns=()):
    """Each 1:1 commitment and dial turn that names a number: {what, by, made (date), metric, scope}."""
    out = []
    for p in sorted((ROOT / "FRM").glob("*/oneones/*.json")):
        try:
            o = json.loads(p.read_text())
        except (OSError, ValueError):
            continue
        for m in o.get("moves", []):
            if m.get("metric") in DIRECTION:
                out.append({"what": m.get("text", ""), "by": m.get("who") or o.get("report"), "made": o.get("date"),
                            "metric": m["metric"], "scope": m.get("who") or o.get("report"), "from": "1:1"})
    for t in dial_turns:
        m = METRIC_WORD.search(t.get("why") or "")
        if m:
            out.append({"what": f"{t['dial']}: {t.get('from')} to {t.get('to')} ({t['why']})", "by": t.get("by", ""),
                        "made": (t.get("at") or "")[:10], "metric": m.group(1), "scope": "Unified", "from": "dial"})
    return out


def watch(items, ts, cy, now, answers, dial, field_of):
    """Each promise made before this cycle began: its number in the cycle it was made in, and in this one."""
    out = []
    for it in items:
        try:
            made = datetime.date.fromisoformat(it["made"])
        except (TypeError, ValueError):
            continue
        was = tk.frm_cycle_on(made)
        if not was or was["n"] >= cy["n"]:
            continue
        lanes = scope_lanes(it["scope"])
        if not lanes:
            continue
        get = lambda c, upto: count_scope(ts, lanes, c["start"], c["end"], upto, answers, dial, field_of)[it["metric"]]["value"]  # noqa: E731
        before, after = get(was, at_end(was["end"])), get(cy, now)
        out.append({**it, "before cycle": was["name"], "before": before, "after": after,
                    "verdict": verdict(it["metric"], before, after)})
    return out


def scope_lanes(scope):
    if scope == "Unified":
        return {l for ls in su.FIELDS.values() for l in ls}
    if scope in su.FIELDS:
        return set(su.FIELDS[scope])
    return {scope} if any(scope in ls for ls in su.FIELDS.values()) else set()


# ---- the whole --------------------------------------------------------------------------------------------------------
def folder(cy):
    kind = {"F": "Forward", "H": "Horizon", "L": "Latent"}[cy["name"][-1]]
    return ROOT / "FRM" / f"{cy['name']} {kind}"


def field_of(lane):
    return next((f for f, ls in su.FIELDS.items() if lane in ls), None)


def quiet(lane, numbers, ts, frm, to, away):
    first = min((t.opened for t in ts if t.lane == lane), default=None)
    if lane in away:
        return f"away: {away[lane]}"
    if first is None or first > at_end(to) - datetime.timedelta(days=NEW_DAYS):
        return "new"
    if numbers["TEMPO"]["closed"] < QUIET_CLOSES:
        return f"fewer than {QUIET_CLOSES} closes"
    return None


def make(issues, data, cy, now, dial_at_once=2, away=None, dial_turns=()):
    """The whole of FRM/<cycle>/resonance.json, as of `now`."""
    snames, vnames = status_names(issues), version_names(data)
    ts = [Ticket(i, snames, vnames) for i in issues if su.lane_of(i)]
    answers = review_answers(issues)
    day = min(now.date(), cy["end"]) if now >= at_start(cy["start"]) else cy["start"]
    away = away or {}
    out = {"draft": True, "cycle": cy["name"], "long": cy["long"], "dates": tk.frm_dates(cy), "made": now.isoformat(timespec="minutes"),
           "final": now >= at_end(cy["end"]), "dial": {"at-once": dial_at_once}, "health rules": HEALTH_RULES,
           "kinds": {k: rx.pattern for k, rx in KINDS}, "fields": {f: list(ls) for f, ls in su.FIELDS.items()}, "ranges": {}}
    for name, (frm, to) in ranges(cy, day).items():
        r = {"from": frm.isoformat(), "to": to.isoformat(),
             "unified": count_scope(ts, scope_lanes("Unified"), frm, to, now, answers, dial_at_once, field_of),
             "fields": {f: count_scope(ts, set(ls), frm, to, now, answers, dial_at_once, field_of) for f, ls in su.FIELDS.items()},
             "lanes": {}}
        for f, ls in su.FIELDS.items():           # FRM/COMPANY.md's order: never sorted by a number
            for l in ls:
                n = count_scope(ts, {l}, frm, to, now, answers, dial_at_once, field_of)
                n["field"], n["quiet"] = f, quiet(l, n, ts, frm, to, away)
                r["lanes"][l] = n
        out["ranges"][name] = r
    paces = pace(cy)
    c = out["ranges"]["cycle"]
    c["swell"] = {"unified": swell(ts, scope_lanes("Unified"), cy, now, paces),
                  "fields": {f: swell(ts, set(ls), cy, now, paces) for f, ls in su.FIELDS.items()}}
    c["health"] = {}
    for f in su.FIELDS:
        state, why, rule = health(c["fields"][f], c["swell"]["fields"][f], cy, now)
        c["health"][f] = {"state": state, "why": why, "rule": rule}
    state, why, rule = health(c["unified"], c["swell"]["unified"], cy, now)
    c["health"]["Unified"] = {"state": state, "why": why, "rule": rule}
    out["watch"] = watch(promises(dial_turns), ts, cy, now, answers, dial_at_once, field_of)
    return out


def facts(res):
    """{key: (value, tickets, metric)}: what a LINER NOTES line may cite, `<range>/<scope>/<METRIC>`; a quiet lane's
    numbers are left out, so nothing can be said about it."""
    out = {}
    for rname, r in res["ranges"].items():
        scopes = [("Unified", r["unified"])] + list(r["fields"].items()) + [(l, n) for l, n in r["lanes"].items() if not n.get("quiet")]
        for scope, n in scopes:
            for m in METRICS:
                if m == "TIMBRE":
                    for k, v in n["TIMBRE"].items():
                        out[f"{rname}/{scope}/TIMBRE.{k}"] = (v["value"], v["tickets"], "TIMBRE")
                    continue
                v = n[m]
                out[f"{rname}/{scope}/{m}"] = (v["value"], v.get("tickets", []), m)
                if m == "RESPONSE" and "given to other Fields" in v:
                    g = v["given to other Fields"]
                    out[f"{rname}/{scope}/RESPONSE.given"] = (g["value"], g["tickets"], m)
                if m in ("TEMPO", "PHRASE") and v.get("change") is not None:
                    out[f"{rname}/{scope}/{m}.change"] = (v["change"], v.get("tickets", []), m)
        if "health" in r:
            for f, h in r["health"].items():
                out[f"{rname}/{f}/HEALTH"] = (h["state"], [], "HEALTH")
    for k, w in enumerate(res.get("watch", [])):
        out[f"watch/{k}"] = (w["after"], [], w["metric"])
    return out


def words(res):
    """The numbers, said briefly (no --write)."""
    c, out = res["ranges"]["cycle"], [f"{res['long']}, {res['dates']}" + (" (final)" if res["final"] else f", as of {res['made']}")]
    for scope, n in [("Unified", c["unified"])] + list(c["fields"].items()):
        h = c["health"].get(scope, {})
        out.append(f"  {scope:<10} {h.get('state', ''):<10} TEMPO {n['TEMPO']['value']}/wk ({n['TEMPO']['word'] or '-'})  "
                   f"PHRASE {n['PHRASE']['value']}  SUSTAIN {n['SUSTAIN']['value']}d  RING {n['RING']['value']}d  "
                   f"PITCH {n['PITCH']['value']}  CHORD {n['CHORD']['value']}  TIES {n['TIES']['value']}  "
                   f"ECHOES {n['ECHOES']['value']}  RESTS {n['RESTS']['value']}  RESPONSE {n['RESPONSE']['value']}h")
        if h:
            out.append(f"             {h['why']}")
    quiet_ = [f"{l} ({n['quiet']})" for l, n in c["lanes"].items() if n["quiet"]]
    out.append("  quiet: " + (", ".join(quiet_) or "none"))
    for w in res["watch"]:
        out.append(f"  did it help? {w['what']} ({w['by']}): {w['metric']} {w['before']} -> {w['after']}: {w['verdict']}")
    return "\n".join(out)


# ---- the site, as the ops lane -----------------------------------------------------------------------------------------
def from_site():
    """(at-once, away {lane: why}, dial turns), or the dials' starts and nobody away if EUDAIMONIA can't be read."""
    dials = json.loads((ROOT / "FRM" / "dials.json").read_text())["dials"]
    at_once = int(next(d["start"] for d in dials if d["id"] == "at-once"))
    away, turns = {}, []
    try:
        rm = tk.Redmine("ops")
        got = tk.site(rm, tk.EUDAIMONIA, "/api/dials", timeout=10)
        for d in got.get("dials", []):
            if d.get("id") == "at-once":
                at_once = int(d.get("value", at_once))
            turns += [{"dial": d["id"], **t} for t in d.get("turns", [])]
        on = tk.site(rm, tk.EUDAIMONIA, "/api/company/available", timeout=10).get("lanes", {})
        away = {l: v["why"] for l, v in on.items() if v.get("on") is False and v.get("why") in ("time off", "sick")}
    except (SystemExit, OSError, KeyError, TypeError, ValueError, AttributeError):
        pass
    return at_once, away, turns


def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".json.new")
    tmp.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n")
    os.replace(tmp, path)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true", help="write FRM/<cycle>/resonance.json (and the cycle before's, final)")
    ap.add_argument("--cycle", help="a named cycle, as of its end (or now)")
    ap.add_argument("--day", type=datetime.date.fromisoformat, help="count as of the end of this day")
    ap.add_argument("--notes", action="store_true", help="with --write: the LINER NOTES of a cycle that has ended")
    ap.add_argument("--check-notes", metavar="FILE", type=Path, help="check a draft of LINER NOTES against its numbers")
    ap.add_argument("--live", action="store_true", help="read Redmine, not the nightly export")
    ap.add_argument("--offline", action="store_true", help="ask EUDAIMONIA nothing")
    ap.add_argument("--export", type=Path, default=su.EXPORT, help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    if a.check_notes:
        import liner
        return liner.check_file(a.check_notes)
    now = at_end(a.day) if a.day else datetime.datetime.now(UTC)
    today = a.day or now.date()
    data = json.loads(Path(a.export).read_text())
    issues = su.load_live() if a.live else [i for p in data["projects"].values() for i in p["issues"]]
    at_once, away, turns = (int(next(d["start"] for d in json.loads((ROOT / "FRM" / "dials.json").read_text())["dials"]
                                     if d["id"] == "at-once")), {}, []) if a.offline else from_site()
    cy = tk.frm_named(a.cycle) if a.cycle else tk.frm_cycle_on(today)
    if cy is None:
        raise SystemExit(f"no cycle on {today}: the FRM starts {tk.FRM_START}")
    todo = [cy]
    if not a.cycle and cy["n"] > 0:
        before = next(c for c in tk.frm_cycles() if c["n"] == cy["n"] - 1)
        kept = folder(before) / "resonance.json"
        try:
            final = json.loads(kept.read_text()).get("final")
        except (OSError, ValueError):
            final = False
        if not final:
            todo.insert(0, before)
    for c in todo:
        upto = min(now, at_end(c["end"]))
        res = make(issues, data, c, upto, at_once, away, turns)
        if c["end"] < today and not (folder(c) / "liner.json").exists():
            res["notes"] = "The LINER NOTES wait for the Cadence Conductor's session (it runs once the cycle has ended, under the usage caps)."
        if a.write:
            write(folder(c) / "resonance.json", res)
            print(f"wrote {(folder(c) / 'resonance.json').relative_to(ROOT)}")
        else:
            print(words(res))
    if a.write and a.notes:
        import liner
        liner.due(offline=a.offline)
    return 0


if __name__ == "__main__":
    sys.exit(main())
