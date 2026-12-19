#!/usr/bin/env python3
"""T-851, T-852: RESONANCE, the company's numbers (eudaimonia docs/superpowers/specs/2026-12-13-resonance-design.md; its
plan, Stage 1). Counted from the records, never by a model.

    python3 tools/resonance.py                    # this cycle's numbers, as a short report (writes nothing)
    python3 tools/resonance.py --cycle R1C2F      # another cycle
    python3 tools/resonance.py --write            # write FRM/<cycle>/resonance.json, and the cycle before's final file
                                                  #   once it has ended (THE METRONOME's first wake of a day runs this)
    python3 tools/resonance.py --notes --write    # T-853: once a cycle has ended, the Cadence Conductor writes its
                                                  #   LINER NOTES (liner.json); T-854 checks every line before it is kept
    python3 tools/resonance.py --check-notes FILE # T-854 on a file of lines, as a dry run

The words (all DRAFT; the spec's section 3): TEMPO (tickets finished a week), PHRASE (what a cycle landed), ACCELERANDO
(the change in either, + or -; RITARDANDO when it slows), SUSTAIN (claimed to closed, hours), RING (asked to closed,
days), PITCH (of what was in the cycle when it began, the share closed), CHORD (tickets a lane holds In progress or in
Code Review at once, read against THE DIALS' "at-once"), TIE (carried over into the cycle), OVERTONES (joined the cycle
after it began), ECHO (closed, then opened again), REST (waiting: Awaiting Feedback or Blocked), RESPONSE (Code Review
asked to answered, hours), TIMBRE (the work mix, guessed from each ticket's title), THE SWELL (scope, started and done,
day by day) and CONSONANT / TENSE / DISSONANT (a Field's health, with the rule that chose it).

**No rank of lanes** (the user, 2026-12-13; FRM/COMPANY.md's anti-goal: the Agent Field Load "is never a score for a
lane"). Fields are compared; lanes are listed by name only, and nothing here orders them by a number. A lane that is new,
or closed fewer than QUIET tickets in four weeks, is marked quiet and no line is written about it.

Every count carries the ticket ids behind it, so a LINER NOTES line can cite them and the check can find them.
The tickets are read from the nightly export (docs/tickets/redmine-export.json, T-581), as syncup.py reads them.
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
import org  # noqa: E402
import tickets as tk  # noqa: E402
import waysteps  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
EXPORT = ROOT / "docs" / "tickets" / "redmine-export.json"
DIALS = ROOT / "FRM" / "dials.json"
FIELDS, FIELD_OF = org.FIELDS, org.FIELD_OF     # T-875: as THE COMPANY page keeps them
WORKING = {"In progress", "Code Review"}
WAITING = {"Awaiting Feedback", "Blocked"}
DONE, CLOSED = set(tk.DONE), set(tk.CLOSED)
QUIET = 5                                       # closes in four weeks below which a lane is quiet
WEEKS = 6                                       # TEMPO's weeks
# THE ids of statuses as Redmine numbers them (the export holds only the ones some ticket stands in now)
KNOWN_STATUS = {2: "In progress", 5: "Deferred", 6: "Closed", 7: "Superseded", 8: "Backlog", 9: "Revolution Backlog",
                11: "Ready for Development", 12: "Code Review", 13: "Awaiting Feedback",
                101: "Latent Backlog", 102: "Re-Open", 103: "Done", 104: "Duplicate", 105: "Cancelled"}
# Which way is better, for "did it help?" (T-858): +1 higher is better, -1 lower is better
BETTER = {"tempo": 1, "phrase": 1, "pitch": 1, "sustain": -1, "ring": -1, "chord": -1, "ties": -1, "overtones": -1,
          "echoes": -1, "rests": -1, "response": -1}
TIMBRE = [("bugs", re.compile(r"\b(fix|fixes|fixed|bug|broken|breaks|crash|wrong|regression|fails?)\b", re.I)),
          ("docs", re.compile(r"\b(docs?|wiki|readme|manual|book|guide|documentation)\b", re.I)),
          ("debt", re.compile(r"\b(refactor|tidy|clean ?up|debt|move|rename|retire|remove|split)\b", re.I))]


# ---- reading -------------------------------------------------------------------------------------------------------
def utc(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


def load_export(p=EXPORT):
    """(issues, {version id: name}, {status id: name})"""
    d = json.loads(Path(p).read_text())
    issues, versions, statuses = [], {}, dict(KNOWN_STATUS)
    for proj in d["projects"].values():
        issues += proj["issues"]
        for v in proj.get("versions", []):
            versions[v["id"]] = v["name"]
    for i in issues:
        statuses[i["status"]["id"]] = i["status"]["name"]
    return issues, versions, statuses


class Ticket:
    """One ticket, with its status and cycle at any moment replayed from its journal."""

    def __init__(self, issue, versions, statuses):
        cf = {c["name"]: c.get("value") for c in issue.get("custom_fields", [])}
        self.id = cf.get("Ticket") or f"#{issue['id']}"
        who = (issue.get("assigned_to") or {}).get("name", "")
        self.of, self.estimate, self.counts = cf.get("Waystep of"), cf.get("Estimate"), True
        self.lane = who[5:] if who.startswith("Lane ") else None
        self.field = FIELD_OF.get(self.lane)
        self.title = re.sub(r"^[A-Z]-\d+\s+", "", issue.get("subject", ""))
        self.created = utc(issue["created_on"])
        self.status = issue["status"]["name"]
        self.version = (issue.get("fixed_version") or {}).get("name")
        self.status_ev, self.version_ev = [], []      # (time, old, new)
        for j in sorted(issue.get("journals", []), key=lambda j: j["created_on"]):
            t = utc(j["created_on"])
            for x in j.get("details", []):
                if x.get("name") == "status_id":
                    self.status_ev.append((t, statuses.get(int(x["old_value"] or 0)), statuses.get(int(x["new_value"] or 0))))
                elif x.get("name") == "fixed_version_id":
                    old, new = x.get("old_value"), x.get("new_value")
                    self.version_ev.append((t, versions.get(int(old)) if old else None, versions.get(int(new)) if new else None))
        self.closed = utc(issue.get("closed_on")) if self.status in CLOSED else None
        if self.closed is None and self.status in CLOSED and self.status_ev:
            self.closed = self.status_ev[-1][0]

    def status_at(self, when):
        if when < self.created:
            return None
        v = self.status_ev[0][1] if self.status_ev else self.status
        for t, _old, new in self.status_ev:
            if t > when:
                break
            v = new
        return v

    def version_at(self, when):
        if when < self.created:
            return None
        v = self.version_ev[0][1] if self.version_ev else self.version
        for t, _old, new in self.version_ev:
            if t > when:
                break
            v = new
        return v

    def claimed(self):
        """the first time it went into work"""
        return next((t for t, _o, new in self.status_ev if new in WORKING), None)

    def done_at(self):
        """when it was closed as done (not a duplicate, not cancelled), the last time; None if it is not done now"""
        if self.status not in DONE:
            return None
        ts = [t for t, _o, new in self.status_ev if new in DONE]
        return ts[-1] if ts else self.closed

    def reopened_after(self, t):
        return any(when > t and old in CLOSED and new not in CLOSED for when, old, new in self.status_ev)

    def reviews(self):
        """(asked, answered) for each time in Code Review that has ended"""
        out, start = [], None
        for t, old, new in self.status_ev:
            if new == "Code Review" and start is None:
                start = t
            elif old == "Code Review" and start is not None:
                out.append((start, t))
                start = None
        return out

    def kind(self):
        for k, rx in TIMBRE:
            if rx.search(self.title):
                return k
        return "features"


def once(tix):
    """T-897: the same work is never counted twice: a Challenge counts in TEMPO, or its Waysteps do"""
    said = waysteps.counted([(t.id, t.status, t.of, t.estimate) for t in tix])
    for t in tix:
        t.counts, t.estimate = said[t.id]
    return tix


def at_once_dial(p=DIALS):
    try:
        return next(int(d["start"]) for d in json.loads(Path(p).read_text())["dials"] if d["id"] == "at-once")
    except (OSError, StopIteration, ValueError, KeyError):
        return 2


# ---- counting ------------------------------------------------------------------------------------------------------
def median(xs, nd=1):
    return round(statistics.median(xs), nd) if xs else None


def change(now, before):
    """ACCELERANDO as a share: +0.25 is a quarter faster; None when there is nothing to compare with"""
    if now is None or not before:
        return None
    return round((now - before) / before, 2)


def bounds(cy, now):
    start = datetime.datetime.combine(cy["start"], datetime.time(), datetime.timezone.utc)
    end = datetime.datetime.combine(cy["end"] + datetime.timedelta(days=1), datetime.time(), datetime.timezone.utc)
    return start, min(end, now), end


def week_start(now):
    d = now.date() - datetime.timedelta(days=now.weekday())
    return datetime.datetime.combine(d, datetime.time(), datetime.timezone.utc)


def tempo_weeks(tix, now, weeks=WEEKS):
    """closes a week, the oldest first; the last week is the one now running, so far"""
    first = week_start(now) - datetime.timedelta(weeks=weeks - 1)
    out = []
    for k in range(weeks):
        a, b = first + datetime.timedelta(weeks=k), first + datetime.timedelta(weeks=k + 1)
        ids = [t.id for t in tix if t.counts and t.done_at() and a <= t.done_at() < b]
        out.append({"week": a.date().isoformat(), "count": len(ids), "tickets": ids, "so_far": b > now})
    return out


def measure(tix, cy, now, lanes, dial, prev=None):
    """Every number of one scope (the Unified Field, a Field or a lane) for one cycle."""
    start, until, end = bounds(cy, now)
    closes = [t for t in tix if t.done_at() and start <= t.done_at() < until]
    claim_h = [(t.done_at() - t.claimed()).total_seconds() / 3600 for t in closes if t.claimed() and t.claimed() <= t.done_at()]
    ring_d = [(t.done_at() - t.created).total_seconds() / 86400 for t in closes]
    echoes = [t for t in closes if t.reopened_after(t.done_at()) or any(
        start <= w < until and o in CLOSED and n not in CLOSED for w, o, n in t.status_ev)]
    groomed = [t for t in tix if t.version_at(start) == cy["name"]]
    landed = [t for t in groomed if t.done_at() and t.done_at() < until]
    overtones = [t for t in tix if t.version_at(until) == cy["name"] and t.version_at(start) != cy["name"]]
    prev_name = prev["name"] if prev else None
    ties = [t for t in tix if prev_name and any(o == prev_name and n == cy["name"] for _w, o, n in t.version_ev)]
    open_at_end = ([t for t in tix if t.version_at(end) == cy["name"] and not (t.done_at() and t.done_at() < end)]
                   if now >= end else [])
    held = {lane: [t.id for t in tix if t.lane == lane and t.status_at(now) in WORKING] for lane in lanes}
    rests = [t for t in tix if t.status_at(now) in WAITING]
    review_h = [(b - a).total_seconds() / 3600 for t in tix for a, b in t.reviews() if start <= b < until]
    timbre = {k: 0 for k in ("features", "bugs", "docs", "debt")}
    for t in closes:
        timbre[t.kind()] += 1
    chord_vals = [len(v) for v in held.values() if v]
    chord = round(sum(chord_vals) / len(chord_vals), 1) if chord_vals else 0
    weeks = tempo_weeks(tix, now)
    full = [w["count"] for w in weeks if not w["so_far"]]
    return {
        "tempo": {"weeks": weeks, "this_week": weeks[-1]["count"],
                  "accelerando": change(full[-1], full[-2]) if len(full) >= 2 else None,
                  "mean": round(sum(full[-4:]) / len(full[-4:]), 1) if full else None},
        "phrase": {"count": len(closes), "tickets": [t.id for t in closes]},
        "sustain": {"hours": median(claim_h), "of": len(claim_h)},
        "ring": {"days": median(ring_d), "of": len(ring_d)},
        "pitch": {"share": round(len(landed) / len(groomed), 2) if groomed else None, "landed": [t.id for t in landed],
                  "groomed": [t.id for t in groomed]},
        "chord": {"mean": chord, "most": max(chord_vals) if chord_vals else 0, "dial": dial, "over": chord > dial,
                  "held": {k: v for k, v in sorted(held.items()) if v}},
        "ties": {"in": [t.id for t in ties], "out": [t.id for t in open_at_end]},
        "overtones": {"count": len(overtones), "tickets": [t.id for t in overtones]},
        "echoes": {"count": len(echoes), "share": round(len(echoes) / len(closes), 2) if closes else None,
                   "tickets": [t.id for t in echoes]},
        "rests": {"count": len(rests), "tickets": [t.id for t in rests]},
        "response": {"hours": median(review_h), "of": len(review_h)},
        "timbre": timbre,
    }


def paces(cy):
    """{lane: its Agent Field Load, tickets finished a week} from the cycle's refinement.json; {} when it has none"""
    got = read_json(folder(cy) / "refinement.json") or {}
    return {l["lane"]: float(l.get("pace") or 0) for l in got.get("lanes", []) if l.get("lane") in FIELD_OF}


def swell(tix, cy, now, a_week=None):
    """THE SWELL: at each day's end, the cycle's scope, how much of it had started, and how much was done; and, when
    refinement said it, where the Agent Field Load would have it (`a_week` tickets): the expected pace, never a lane's."""
    start, until, _end = bounds(cy, now)
    out, d = [], start
    while d < until:
        t_end = min(d + datetime.timedelta(days=1), until)
        scope = [t for t in tix if t.version_at(t_end) == cy["name"]]
        started = [t for t in scope if (t.claimed() and t.claimed() < t_end) or (t.done_at() and t.done_at() < t_end)]
        done = [t for t in scope if t.done_at() and t.done_at() < t_end]
        day = {"day": d.date().isoformat(), "scope": len(scope), "started": len(started), "done": len(done)}
        if a_week:
            day["pace"] = round(a_week / 7 * (len(out) + 1), 1)
        out.append(day)
        d += datetime.timedelta(days=1)
    return out


def health(m, lanes_n):
    """CONSONANT / TENSE / DISSONANT, and the rule that chose it (DRAFT rules, spec section 4)"""
    p, ch = m["pitch"]["share"], m["chord"]
    if p is not None and p < 0.5:
        return "DISSONANT", f"PITCH {round(p * 100)}%: under half of what the cycle began with has landed"
    if m["rests"]["count"] > lanes_n:
        return "DISSONANT", f"{m['rests']['count']} RESTS, more than one a lane"
    if ch["mean"] > ch["dial"] + 1:
        return "DISSONANT", f"CHORD {ch['mean']}, well over the dial of {ch['dial']}"
    if p is not None and p < 0.7:
        return "TENSE", f"PITCH {round(p * 100)}%, under 70%"
    if ch["over"]:
        return "TENSE", f"CHORD {ch['mean']}, over the dial of {ch['dial']}"
    scope = len(m["pitch"]["groomed"]) + m["overtones"]["count"]
    if scope and m["overtones"]["count"] / scope > 0.2:
        return "TENSE", f"{m['overtones']['count']} OVERTONES, over a fifth of the cycle"
    return "CONSONANT", "in tune: PITCH, CHORD, RESTS and OVERTONES all within their lines"


def over_range(tix, cycles, now, lanes, dial):
    """measure() over several cycles together (a Revolution, or the year). What is dated (PHRASE, SUSTAIN, RING, ECHOES,
    RESPONSE, TIMBRE) is counted over the whole span; what belongs to a cycle (PITCH, TIES, OVERTONES) is each cycle's,
    added up, so a ticket groomed into two cycles counts in both. TEMPO's mean is closes a week over the span."""
    span = {"name": None, "start": cycles[0]["start"], "end": cycles[-1]["end"]}
    m = measure(tix, span, now, lanes, dial)
    each = [measure(tix, c, now, lanes, dial, tk.frm_cycle(c["n"] - 1) if c["n"] > 0 else None) for c in cycles]
    groomed, landed = ([i for e in each for i in e["pitch"][k]] for k in ("groomed", "landed"))
    m["pitch"] = {"share": round(len(landed) / len(groomed), 2) if groomed else None, "landed": landed, "groomed": groomed}
    m["ties"] = {"in": [i for e in each for i in e["ties"]["in"]], "out": each[-1]["ties"]["out"]}
    late = [i for e in each for i in e["overtones"]["tickets"]]
    m["overtones"] = {"count": len(late), "tickets": late}
    start, until, _end = bounds(span, now)
    weeks = max(1, (until - start).total_seconds() / (7 * 86400))
    m["tempo"]["mean"] = round(m["phrase"]["count"] / weeks, 1)
    return m


def ranges(tix, cy, now, dial):
    """{"revolution": ..., "year": ...}: the same numbers over this cycle's Revolution so far, and over a year of cycles
    ending with it (the spec's section 4). The Unified Field and the Fields only: no lane has a range."""
    year_from = cy["end"] - datetime.timedelta(days=364)
    upto = []
    for c in tk.frm_cycles():
        if c["n"] > cy["n"]:
            break
        upto.append(c)
    out = {}
    for name, cycles in (("revolution", [c for c in upto if c["revolution"] == cy["revolution"]]),
                         ("year", [c for c in upto if c["start"] >= year_from])):
        out[name] = {"start": cycles[0]["start"].isoformat(), "end": cycles[-1]["end"].isoformat(), "cycles": len(cycles),
                     "unified": over_range(tix, cycles, now, list(FIELD_OF), dial),
                     "fields": {f: over_range([t for t in tix if t.field == f], cycles, now, lanes, dial) for f, lanes in FIELDS.items()}}
    return out


def resonance(issues, versions, statuses, cy, now, dial=None):
    """The whole file for one cycle."""
    dial = at_once_dial() if dial is None else dial
    tix = once([Ticket(i, versions, statuses) for i in issues])
    tix = [t for t in tix if t.lane]                          # a lane's work only: the sessions' own tickets are not a Field's
    prev = tk.frm_cycle(cy["n"] - 1) if cy["n"] > 0 else None
    four = now - datetime.timedelta(weeks=4)
    out = {"draft": True, "about": "RESONANCE (T-851): the numbers, counted by tools/resonance.py from the records; no rank of lanes",
           "cycle": cy["name"], "long": cy["long"], "start": cy["start"].isoformat(), "end": cy["end"].isoformat(),
           "at": now.isoformat(timespec="minutes"), "final": now.date() > cy["end"], "dial": {"at-once": dial}}
    all_lanes = [lane for lanes in FIELDS.values() for lane in lanes]
    out["unified"] = measure(tix, cy, now, all_lanes, dial, prev)
    pace = paces(cy)
    out["unified"]["swell"] = swell(tix, cy, now, sum(pace.values()))
    if prev:
        before = measure(tix, prev, now, all_lanes, dial)
        out["unified"]["phrase"]["before"] = before["phrase"]["count"]
        out["unified"]["phrase"]["accelerando"] = change(out["unified"]["phrase"]["count"], before["phrase"]["count"])
    out["fields"] = {}
    for f, lanes in FIELDS.items():
        ft = [t for t in tix if t.field == f]
        m = measure(ft, cy, now, lanes, dial, prev)
        m["swell"] = swell(ft, cy, now, sum(pace.get(lane, 0) for lane in lanes))
        if prev:
            b = measure(ft, prev, now, lanes, dial)["phrase"]["count"]
            m["phrase"]["before"], m["phrase"]["accelerando"] = b, change(m["phrase"]["count"], b)
        m["health"], m["why"] = health(m, len(lanes))
        out["fields"][f] = m
    out["lanes"] = {}
    for lane in sorted(all_lanes):                            # by name, never by a number
        lt = [t for t in tix if t.lane == lane]
        m = measure(lt, cy, now, [lane], dial, prev)
        m["field"] = FIELD_OF[lane]
        m["quiet"] = sum(1 for t in lt if t.done_at() and t.done_at() >= four) < QUIET
        out["lanes"][lane] = m
    out["ranges"] = ranges(tix, cy, now, dial)
    return out


# ---- the LINER NOTES (T-853, T-854) --------------------------------------------------------------------------------
PARTS = ("IN RESONANCE", "SOLOS", "TUNING", "OPEN NOTES")
COUNTS = {"tempo", "phrase"}                    # a SOLO citing only these is a count, not evidence (the user, 2026-12-13)
RANKING = re.compile(r"\b(top|best|worst|ranks?|ranked|ranking|leaderboard|first place|number one|#1|most productive|"
                     r"least productive|outperform\w*|beat (?:the|every)|ahead of (?:the )?other lanes)\b", re.I)
TICKET = re.compile(r"\b[TCEB]-\d+\b")
WRITER = """You are the Cadence Conductor of an engineering company of daemons: you keep the Band's schedule and you hold
no lane, so you grade no team of your own. Once a cycle you write its LINER NOTES from the numbers you are given, and from
nothing else.

Write JSON only: a list of lines, each {"part": one of "IN RESONANCE", "SOLOS", "TUNING", "OPEN NOTES", "text": one or
two plain sentences, "cites": [the paths of the numbers it rests on, like "fields.Worlds.pitch" or "lanes.hub.response",
and any ticket ids, like "T-851"], "field": a Field's name or null, "daemons": [lane names it is about], "dial": a dial
id from THE DIALS it proposes to turn, or null, "watch": the path of the one number it hopes to move, or null}.

- IN RESONANCE: one line, the Field most in tune, and why.
- SOLOS: up to three lines, each a lane that did something the numbers show: no ECHO in its closes, a quick RESPONSE to
  others' reviews, a ticket split before it tied over. Never a count alone, and never a comparison or a ranking of lanes.
- TUNING: up to three lines, each about the work, not the worker: a pattern, a Field, a dial. A line about one lane is a
  question for its 1:1, never a verdict.
- OPEN NOTES: anything else worth saying, and, for each item in "followups", whether it helped.
- The first line you write is the headline: the finding, in under fourteen words.
Plain words. No dashes between clauses. Never rank lanes. Never name a quiet lane."""


def summary(res):
    """What the writer is handed: the numbers without the ticket lists, which it cites by path."""
    def thin(m):
        out = {}
        for k, v in m.items():
            if k in ("swell",):
                continue
            if isinstance(v, dict):
                out[k] = {kk: vv for kk, vv in v.items() if kk not in ("tickets", "weeks", "groomed", "landed", "held")}
            else:
                out[k] = v
        return out
    return {"cycle": res["long"], "unified": thin(res["unified"]), "fields": {f: thin(m) for f, m in res["fields"].items()},
            "lanes": {k: thin(m) for k, m in res["lanes"].items() if not m["quiet"]},
            "quiet": [k for k, m in res["lanes"].items() if m["quiet"]], "followups": res.get("followups", [])}


def resolve(res, path):
    cur = res
    for part in path.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return None
        cur = cur[part]
    return cur


def ticket_ids(res):
    found = set()
    def walk(v):
        if isinstance(v, dict):
            for x in v.values():
                walk(x)
        elif isinstance(v, list):
            for x in v:
                walk(x)
        elif isinstance(v, str) and TICKET.fullmatch(v):
            found.add(v)
    walk(res)
    return found


def routes(line, res):
    """Where a line goes (spec section 6), chosen here and never by the model"""
    part, field, lanes = line["part"], line.get("field"), line.get("daemons") or []
    if part == "IN RESONANCE":
        return ["navigator"] + ([f"conductor:{field}", "showcase"] if field else [])
    if part == "SOLOS":
        return [r for lane in lanes for r in (f"oneone:{lane}", f"conductor:{FIELD_OF.get(lane)}", f"hr:{lane}", f"social:{lane}")]
    if part == "TUNING":
        if lanes:                                    # about one daemon: its own 1:1 and its Conductor only, as a question
            return [r for lane in lanes for r in (f"oneone:{lane}", f"conductor:{FIELD_OF.get(lane)}")]
        out = ["navigator"] + ([f"conductor:{field}", f"parallax:{field}"] if field else [])
        return out + (["finetuning"] if line.get("dial") else [])
    return ["navigator"] + (["finetuning"] if line.get("dial") or line.get("watch") else [])


def check_notes(lines, res, secret=()):
    """(kept, dropped): T-854. A line is dropped if it cites nothing the numbers hold, if a SOLO cites only a count, if it
    ranks lanes, names a quiet lane, or matches a secret pattern. Routes are set here."""
    have, quiet = ticket_ids(res), {k for k, m in res["lanes"].items() if m["quiet"]}
    dials = {d["id"] for d in json.loads(DIALS.read_text())["dials"]} if DIALS.exists() else set()
    kept, dropped = [], []
    for raw in lines if isinstance(lines, list) else []:
        line = {k: raw.get(k) for k in ("part", "text", "cites", "field", "daemons", "dial", "watch")} if isinstance(raw, dict) else {}
        text = re.sub(r"\s*[–—]\s*", ", ", str(line.get("text") or "")).strip()
        line["text"] = text
        cites = [c for c in (line.get("cites") or []) if isinstance(c, str)]
        good = [c for c in cites if c in have or (not TICKET.fullmatch(c) and resolve(res, c) is not None)]
        lanes = [x for x in (line.get("daemons") or []) if x in FIELD_OF]
        line.update(cites=good, daemons=lanes)
        if line.get("field") not in FIELDS:
            line["field"] = None
        if line.get("dial") not in dials:
            line["dial"] = None
        if line.get("watch") and (resolve(res, line["watch"]) is None or line["watch"].split(".")[-1] not in BETTER):
            line["watch"] = None
        why = None
        if line.get("part") not in PARTS:
            why = "not one of the four parts"
        elif not text:
            why = "no words"
        elif not good:
            why = "cites nothing the numbers hold"
        elif line["part"] == "SOLOS" and all(c.split(".")[-1] in COUNTS or TICKET.fullmatch(c) for c in good):
            why = "a SOLO resting on a count alone"
        elif line["part"] == "SOLOS" and not lanes:
            why = "a SOLO about no lane"
        elif RANKING.search(text):
            why = "ranks lanes"
        elif set(lanes) & quiet or any(re.search(rf"\b{re.escape(q)}\b", text, re.I) for q in quiet):
            why = "names a quiet lane"
        elif any(p.search(text) for p in secret):
            why = "matches a secret pattern"
        if why:
            dropped.append({**line, "why": why})
            continue
        line["routes"] = routes(line, res)
        kept.append(line)
    return kept, dropped


def followups(res, before_res, before_notes):
    """T-858, "did it help?": each line of the cycle before that watched a number, with that number then and now"""
    out = []
    for line in (before_notes or {}).get("lines", []):
        w = line.get("watch")
        if not w:
            continue
        a, b = scalar(resolve(before_res, w)), scalar(resolve(res, w))
        if a is None or b is None:
            verdict = "not known"
        else:
            sign = BETTER.get(next((p for p in w.split(".") if p in BETTER), ""), 1)
            verdict = "no change" if abs(b - a) < 1e-9 else ("helped" if (b - a) * sign > 0 else "worse")
        out.append({"line": line["text"], "watch": w, "before": a, "after": b, "verdict": verdict,
                    "dial": line.get("dial")})
    return out


def commitment_followups(res, before_res, oneones):
    """T-858: each 1:1 commitment of the cycle before that named a number (oneone.py's `watch`), then and now."""
    out = []
    for path in sorted(Path(oneones).glob("*.json")) if oneones and Path(oneones).is_dir() else []:
        o = read_json(path) or {}
        for w in o.get("watch", []):
            line = {"text": f"{o.get('report', '?')} to {o.get('manager', '?')}: {w.get('commitment', '')}",
                    "watch": w.get("watch")}
            for f in followups(res, before_res, {"lines": [line]}):
                f["oneone"] = path.stem
                out.append(f)
    return out


def whose(name):
    return f"{name}'" if name.endswith("s") else f"{name}'s"


def said(path):
    """a number's path as words: fields.Companions.chord is Companions' CHORD"""
    parts = path.split(".")
    metric = next((p for p in parts if p in BETTER), parts[-1])
    who = parts[1] if len(parts) > 2 and parts[0] in ("fields", "lanes") else "the Band"
    return f"{whose(who)} {metric.upper()}"


def scalar(v):
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return v
    if isinstance(v, dict):
        for k in ("share", "hours", "days", "mean", "count", "this_week"):
            if isinstance(v.get(k), (int, float)):
                return v[k]
    if isinstance(v, list):
        return len(v)
    return None


def write_notes(res, think, secret=()):
    """The Cadence Conductor's pass (T-853), then the check (T-854)."""
    text = think(WRITER, json.dumps(summary(res), ensure_ascii=False))
    m = re.search(r"\[.*\]", text, re.S)
    try:
        lines = json.loads(m.group(0)) if m else []
    except json.JSONDecodeError:
        lines = []
    kept, dropped = check_notes(lines, res, secret)
    head = next((l["text"] for l in kept), None)
    return {"draft": True, "cycle": res["cycle"], "by": "cadence", "written": datetime.datetime.now(
        datetime.timezone.utc).isoformat(timespec="minutes"), "headline": head, "lines": kept, "dropped": dropped}


# ---- files ---------------------------------------------------------------------------------------------------------
def folder(cy):
    return ROOT / "FRM" / f"{cy['name']} {'Horizon' if cy['name'].endswith('H') else 'Forward'}"


def read_json(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def latest(name, day=None, back=3):
    """the newest FRM/<cycle>/<name> (resonance.json or liner.json), from today's cycle or up to `back` before it"""
    cy = tk.frm_cycle_on(day or datetime.date.today())
    for n in range(cy["n"], max(-1, cy["n"] - back - 1), -1) if cy else ():
        got = read_json(folder(tk.frm_cycle(n)) / name)
        if got:
            return got
    return None


CONTRAST = [("pitch", "share", 1, "PITCH"), ("sustain", "hours", -1, "SUSTAIN"), ("response", "hours", -1, "RESPONSE")]


def contrasts(res):
    """T-856: {(Field a, Field b) sorted: a sentence} where one Field does well what the other does not, for PARALLAX
    to pair them and seed its second question. Fields only: never a lane against a lane."""
    out = {}
    fields = (res or {}).get("fields", {})
    for i, a in enumerate(sorted(fields)):
        for b in sorted(fields)[i + 1:]:
            for metric, key, better, word in CONTRAST:
                x, y = (fields[a].get(metric) or {}).get(key), (fields[b].get(metric) or {}).get(key)
                if x is None or y is None:
                    continue
                if better > 0:
                    strong = abs(x - y) >= 0.2
                    good, poor = (a, b) if x > y else (b, a)
                else:
                    strong = min(x, y) > 0 and max(x, y) / min(x, y) >= 1.5
                    good, poor = (a, b) if x < y else (b, a)
                if strong:
                    gv, pv = fields[good][metric][key], fields[poor][metric][key]
                    unit = (lambda v: f"{round(v * 100)}%") if key == "share" else (lambda v: f"{v} hours")
                    out[(a, b)] = (f"{whose(good)} {word} is {unit(gv)} where {whose(poor)} is {unit(pv)}: "
                                   f"a pattern from {whose(good)} world that might apply to {whose(poor)}.")
                    break
    return out


def put(p, data):
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(".json.new")
    tmp.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    os.replace(tmp, p)


def build(cy, now, export):
    issues, versions, statuses = load_export(export)
    res = resonance(issues, versions, statuses, cy, now)
    if cy["n"] > 0:
        before = tk.frm_cycle(cy["n"] - 1)
        before_res = read_json(folder(before) / "resonance.json")
        res["followups"] = (followups(res, before_res, read_json(folder(before) / "liner.json"))
                            + commitment_followups(res, before_res, folder(before) / "oneones"))
    return res


def report(res):
    u = res["unified"]
    pct = lambda v: "-" if v is None else f"{round(v * 100)}%"  # noqa: E731
    print(f"{res['long']}  ({res['start']} to {res['end']}{', final' if res['final'] else ''})  at {res['at']}")
    print(f"  TEMPO {u['tempo']['this_week']} this week, mean {u['tempo']['mean']}, ACCELERANDO {pct(u['tempo']['accelerando'])}")
    print(f"  PHRASE {u['phrase']['count']}  PITCH {pct(u['pitch']['share'])}  SUSTAIN {u['sustain']['hours']}h  "
          f"RING {u['ring']['days']}d  CHORD {u['chord']['mean']} (dial {u['chord']['dial']})")
    print(f"  TIES {len(u['ties']['in'])}  OVERTONES {u['overtones']['count']}  ECHOES {u['echoes']['count']}  "
          f"RESTS {u['rests']['count']}  RESPONSE {u['response']['hours']}h  TIMBRE {u['timbre']}")
    for f, m in res["fields"].items():
        print(f"  {f:<11} {m['health']:<10} TEMPO {[w['count'] for w in m['tempo']['weeks']]}  {m['why']}")
    print("  quiet: " + (", ".join(k for k, m in res["lanes"].items() if m["quiet"]) or "none"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cycle", help="a cycle by name (default: the one running today)")
    ap.add_argument("--write", action="store_true", help="write resonance.json (and the cycle before's, final, once)")
    ap.add_argument("--notes", action="store_true", help="with --write: the LINER NOTES of a cycle that has ended")
    ap.add_argument("--doc", action="store_true", help="with --notes: and the LINER NOTES as a DOC in the MANIFOLD WORKSPACE (d-Suite 3.6)")
    ap.add_argument("--check-notes", type=Path, metavar="FILE", help="check a file of lines against the cycle's numbers")
    ap.add_argument("--export", type=Path, default=EXPORT, help=argparse.SUPPRESS)
    ap.add_argument("--now", type=datetime.datetime.fromisoformat, help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    org.refresh()
    now = (a.now or datetime.datetime.now(datetime.timezone.utc))
    now = now if now.tzinfo else now.replace(tzinfo=datetime.timezone.utc)
    cy = tk.frm_named(a.cycle) if a.cycle else tk.frm_cycle_on(now.date())
    if cy is None:
        raise SystemExit(f"no cycle on {now.date()}: the FRM starts {tk.FRM_START}")
    res = build(cy, now, a.export)
    report(res)
    if a.check_notes:
        kept, dropped = check_notes(json.loads(a.check_notes.read_text()), res)
        print(json.dumps({"kept": kept, "dropped": dropped}, indent=1, ensure_ascii=False))
        return 0
    if not a.write:
        return 0
    put(folder(cy) / "resonance.json", res)
    print(f"  wrote {(folder(cy) / 'resonance.json').relative_to(ROOT)}")
    ended = [cy] if res["final"] else []
    if not a.cycle and cy["n"] > 0:
        before = tk.frm_cycle(cy["n"] - 1)
        if not (read_json(folder(before) / "resonance.json") or {}).get("final"):
            put(folder(before) / "resonance.json", build(before, now, a.export))
            print(f"  wrote {(folder(before) / 'resonance.json').relative_to(ROOT)} (final)")
        ended.append(before)
    if a.notes:
        import demoaudio as da                               # the house's model, as syncup.py's hands use it
        import retro
        try:
            secret = retro.secret_patterns()
        except retro.Trouble as e:
            print(f"  no LINER NOTES: {e}")
            return 0
        for c in ended:
            p = folder(c) / "liner.json"
            if p.exists():
                continue
            notes = write_notes(read_json(folder(c) / "resonance.json"), da.think, secret)
            put(p, notes)
            print(f"  wrote {p.relative_to(ROOT)}")
            if a.doc and notes.get("lines"):   # d-Suite 3.6: and as a doc, for everyone signed in; the JSON stays
                import workspace as ws
                h = ws.write_doc("ops", f"LINER NOTES, {c['name']}", ws.liner_md(notes), folder="RESONANCE")
                if h:
                    print(f"  and as {h}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
