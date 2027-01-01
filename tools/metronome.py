#!/usr/bin/env python3
"""metronome.py -- THE METRONOME's decisions, made by a script and no model (T-765, T-766; FRM/README.md).

    python3 tools/metronome.py due --usage-week 50            # who would be woken, who not, and why (changes nothing)
    python3 tools/metronome.py due --usage-week 50 --take     # the same, and takes the first lane's lock: be its session now
    python3 tools/metronome.py tidy [--act]                   # reviews move on (reviews.py); merged PRs close their tickets; rejected ones ask the user
    python3 tools/metronome.py beat LANE                      # a woken session is alive; exits 4 when STOP is on
    python3 tools/metronome.py release LANE [--not-started]   # the session is done (or could not begin)
    python3 tools/metronome.py refined R1C2F                  # refinement's apply has been run for this cycle
    python3 tools/metronome.py planned R2C2F                  # and GAMEPLAN's (T-894)

A lane is DUE for, in this order: an answer to a question it asked (Changes needed on its review is one), a consult
another lane opened with it (T-847), a question or review another lane put to it, its own pull request
no longer merging cleanly (T-896), its own woken ticket left In progress (its session died), a Challenge whose Waysteps
are all finished, to check that they work together (T-897; until then the Challenge itself wakes nobody),
a ticket of this cycle left In progress and untouched for two days (T-876), a ticket Ready for Development in this cycle,
and, with none of those, a ticket it takes for itself (T-895): from this cycle's Cycle Backlog, its own and then its Field's,
then the same from what the user chose for the next cycle. A Field with nothing left to take has its Conductor write to
the user, once a cycle. A ticket another open ticket blocks is none of its work until that one is finished, nor are its
Waysteps, and it leaves the lane free for something else (T-924). One ticket a wake, and one wake a run: a scheduled run
cannot start sessions (T-764), so it becomes the lane's own (tools/metronome_task.md). A wake is tried twice; after that the user is asked.

Everything it keeps is in ~/.daemons/metronome/: <lane>.json (a lock), state.json (its wakes), settings.json (the
user's choices, as EUDAIMONIA's SETTINGS last gave them: {"lanes": "desk" | "every" | "manual", "tickets": ["T-1"]}, E-57). STOP is ~/.daemons/STOP, or
~/.daemons/STOP-<lane>.

No lane is woken outside THE COMPANY's working days and hours (EUDAIMONIA's WORKING HOURS, E-88): every lane is skipped
"outside working hours". FERMATA, above them there, lifts the clock and nothing else: STOP, the usage limits, low space
and the throttle's BUSY (T-830) still hold, and the JSON says "fermata": true while it is on. A channel may have days and
hours of its own, a FERMATA of its own, and a limit of its own below the company's (E-149): a share of the plan's week or of
the credits, or its wakes a day. One whose linked session is still open has no second one woken beside it.

A channel worked by a harness other than Claude (E-152) is woken by the same rules, but Claude's plan holds only Claude's:
`due --take` takes its lock and starts its run in the background (tools/harness.py), beside the one Claude channel the run
that called it becomes. It is not woken until its TEST has passed, and a paid one only while some of its MOST A DAY is
left; without CHANGES CODE it is woken for questions and reviews alone; it signs nothing; and it works one channel at a time.

The first wake of a working day also starts each Field's SyncUp (T-835, tools/syncup.py) in the background, once a day,
and then the week's 1:1s (T-839, tools/oneone.py), which it makes only in a 1:1 week and once each, then the day's
PARALLAX (T-841, tools/parallax.py) and the ideas you took from them into the Backlog, then the day's RESONANCE numbers
(T-852, tools/resonance.py), and once a cycle has ended its LINER NOTES (T-853):
~/.daemons/metronome/syncup-<day> says it was started, and syncup.log what it said.
"""
import argparse
import datetime
import fcntl
import http.client
import json
import os
import re
import secrets
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import refinement  # noqa: E402
import org  # noqa: E402
import tickets as tk  # noqa: E402
import waysteps  # noqa: E402

HOME = Path(os.environ.get("DAEMONS_HOME") or Path.home() / ".daemons")
PRESENCE = Path.home() / ".cache" / "daemons" / "presence"   # tools/presence_beat.py's, for sessions on this machine
BRIEF = Path(__file__).resolve().parent / "metronome_brief.md"
DESK = ("game", "story", "audio", "art", "docs", "ops", "playground", "hub", *tk.BLOG_LANES)
ALONE = tk.BLOG_LANES   # works its own tickets only: it takes no Field-mate's, none takes its, and it reviews and signs nothing
ENGINE_LANES = ("game", "story", "audio", "art")
ENGINE = re.compile(r"\bengine(Gba|Ai)?\b")
# DRAFT, the builder's to tune (FRM/README.md)
AT_ONCE, A_DAY, USE_5H, USE_WEEK, PRS, TRIES = 2, 20, 60, 95, 2, 2
UNTOUCHED = 2 * 86400   # T-876: an In progress ticket of this cycle nobody has touched for this long is picked up again
USE_CREDIT = 95   # USE_WEEK, USE_CREDIT and A_DAY are the user's on EUDAIMONIA (E-88, T-876); these hold when it can't be read
STALE, BUSY = 3600, 600                    # seconds: a lock with no heartbeat; a session started by hand, still working
KINDS = ("answer", "consult", "question", "conflict", "unfinished", "integrate", "stalled", "ready", "pull")
WORK = ("unfinished", "integrate", "stalled", "ready", "pull")   # waits for what blocks it (T-924)
NEW_WORK = ("stalled", "ready", "pull")   # held back while the lane's PRs wait on the user
KEEPS = ("state", "settings", "caps")   # the files beside the locks that are not locks
ASKED = ("consult", "question")   # woken to answer another lane, not to work
REPOS = {"DAEMONS": "DAEMONS", "engineGba": "pokefirered-daemons", "engineAi": "gpt-play-pokemon-firered-daemons",
         "companion": "daemons-companion", "eudaimonia": "daemons-eudaimonia", "embodied": "daemons-embodied",
         "praxis": "daemons-praxis"}
BRANCH = re.compile(r"lane/([a-z0-9-]+)/([TCEB]-\d+[a-z]?)$")


# ---- what it keeps -------------------------------------------------------------------------------------------------
def read(path, default):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return default


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value, indent=1))
    tmp.replace(path)


def kept(name):
    return HOME / "metronome" / f"{name}.json"


def load_state(now):
    # "since": an answer from before the metronome first ran wakes nobody
    s = read(kept("state"), None) or {"since": now, "wakes": [], "handled": [], "gave_up": []}
    s["wakes"] = [w for w in s["wakes"] if now - w["at"] < 60 * 86400]
    s["ends"] = [e for e in s.get("ends", []) if now - e["at"] < 60 * 86400]
    s.setdefault("sick", {})
    if "groomed" in s:   # T-906: the word is refined; a state kept before says it the old way
        s["refined"] = sorted({*s.get("refined", ()), *s.pop("groomed")})
    return s


# ---- sick days (HR's time off design, card C, the user 2026-12-13) --------------------------------------------------
# Before T-787's hidden state, a lane is called in sick only from a real cause THE METRONOME sees: its last two woken
# sessions failed (could not begin, or died without releasing). Once called in, only failures after it count again.
def ended(state, lane, ok, now):
    state.setdefault("ends", []).append({"lane": lane, "at": now, "ok": ok})


def failing(state, lane, now):
    """Pure: have this lane's last two sessions since its last sick call both failed, the last within a day?"""
    since = state.get("sick", {}).get(lane, 0)
    ends = [e for e in state.get("ends", []) if e["lane"] == lane and e["at"] > since]
    return len(ends) >= 2 and not ends[-1]["ok"] and not ends[-2]["ok"] and now - ends[-1]["at"] < 86400


def call_in_sick(lane):
    """The lane's own key tells EUDAIMONIA: a sick day today, from sessions failing. False if it cannot be told."""
    try:
        tk.site(tk.Redmine(lane), tk.EUDAIMONIA, "/api/company/log", {"do": "sick", "cause": "sessions-failing"}, timeout=10)
        return True
    except (SystemExit, OSError, http.client.HTTPException) as e:
        print(f"channel {lane}: could not be called in sick: {e}", file=sys.stderr)
        return False


def available(rm):
    """EUDAIMONIA's word on who is on now: each lane's shift and time off (T-780, E-61) and the company's working hours
    (E-88). {} if it cannot be read: hours are kept for the daemons' sake, and are no safety rule."""
    try:
        got = tk.site(rm, tk.EUDAIMONIA, "/api/company/available", timeout=5)
        return got if isinstance(got, dict) else {}
    except (SystemExit, OSError, http.client.HTTPException):
        return {}


def away_lanes(rm, got=None):
    """{lane: why} for each lane off shift or away, from EUDAIMONIA's company log, which never says which of the two; one
    the user retired, or whose own hours are over, says so (E-149). Everyone is on if it cannot be read."""
    try:
        lanes = (available(rm) if got is None else got)["lanes"]
        return {lane: str(v.get("why") or "off shift or away") for lane, v in lanes.items() if v["on"] is False}
    except (KeyError, TypeError, AttributeError):
        return {}


def lane_hours(got):
    """{lane: why it is not working time for it, or None}: a channel's own days, hours and FERMATA, or the company's where
    it has none, as EUDAIMONIA judges them (E-149). {} from a site before it, or none read: the company's hours stand."""
    try:
        return {lane: (str(h.get("why") or "outside working hours") if h["on"] is False else None)
                for lane, v in got["lanes"].items() if isinstance(h := v.get("hours"), dict) and isinstance(h.get("on"), bool)}
    except (KeyError, TypeError, AttributeError):
        return {}


def linked(got):
    """{lane: why} for each lane whose linked Claude session is still open: no second one is woken beside it (E-149)."""
    try:
        return {lane: str(v["busy"]) for lane, v in got["lanes"].items() if v.get("busy")}
    except (KeyError, TypeError, AttributeError):
        return {}


def limits(got, keep=False):
    """{lane: (kind, most)}: each channel's own limit (E-149): "usage" or "credit", the percent of the plan's week or of
    the credits at which it is woken no more, or "wakes", its wakes a day. Kept as caps() are: with the site down, the last
    it said, so a limit the user set is never lifted by that."""
    ok = lambda v: isinstance(v, dict) and v.get("kind") in ("usage", "credit", "wakes") and isinstance(v.get("most"), int) and not isinstance(v["most"], bool) and 0 <= v["most"] <= 99   # noqa: E731
    last = read(kept("caps"), {})
    last = last if isinstance(last, dict) else {}
    lanes = got.get("lanes") if isinstance(got, dict) else None
    if isinstance(lanes, dict) and lanes:
        said = {lane: v["limit"] for lane, v in lanes.items() if isinstance(v, dict) and ok(v.get("limit"))}
        if keep and said != last.get("lanes", {}):
            write(kept("caps"), {**last, "lanes": said})
    else:
        said = last.get("lanes") if isinstance(last.get("lanes"), dict) else {}
    return {lane: (v["kind"], v["most"]) for lane, v in said.items() if ok(v)}


def working_hours(rm, got=None):
    """(why no lane is woken now, or None; FERMATA on): THE COMPANY's working days and hours, as EUDAIMONIA judges them in
    its own machine's time (E-88). FERMATA holds the clock only: the usage limits and the throttle still hold. Nothing
    set, or nothing read, is every hour, as before."""
    try:
        h = (available(rm) if got is None else got)["hours"]
        return ((h.get("why") or "outside working hours") if h["on"] is False else None), h.get("fermata") is True
    except (KeyError, TypeError, AttributeError):
        return None, False


def settings(rm, keep=False):
    """The user's choices, from EUDAIMONIA (E-57); the last ones read when it can't be, and the desk lanes before any were."""
    try:
        s = tk.site(rm, tk.EUDAIMONIA, "/api/metronome", timeout=5)
        if s["lanes"] in ("desk", "every", "manual") and isinstance(s["tickets"], list):
            s = {"lanes": s["lanes"], "tickets": s["tickets"], "after": s.get("after")}
            if keep:
                write(kept("settings"), s)
            return s
    except (SystemExit, OSError, http.client.HTTPException, KeyError, TypeError, AttributeError):
        pass
    return read(kept("settings"), {})


def stopped(lane=None):
    return (HOME / "STOP").exists() or bool(lane and (HOME / f"STOP-{lane}").exists())


def presence(now):
    """{lane: (last beat of any kind, last "working" beat)} from this machine's sessions."""
    out = {}
    for f in PRESENCE.glob("*.json"):
        p = read(f, {})
        if p.get("lane"):
            seen, working = out.get(p["lane"], (0, 0))
            at = p.get("at", 0)
            out[p["lane"]] = (max(seen, at), max(working, at) if p.get("beat") == "working" else working)
    return out


def live_locks(now, beats):
    out = {}
    for f in (HOME / "metronome").glob("*.json"):
        lock = read(f, {})
        if f.stem in KEEPS or "ticket" not in lock:
            continue
        # alive by its own beats, or by presence_beat.py's for any session of the lane on this machine
        if now - max(lock["at"], beats.get(f.stem, (0, 0))[0]) < STALE:
            out[f.stem] = lock
    return out


# ---- what is due ---------------------------------------------------------------------------------------------------
def stamp(iso):
    return datetime.datetime.strptime(iso, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc).timestamp()


def key_of(issue):
    return tk.cf(issue).get("Ticket") or ""


def is_ticket(issue):
    return bool(re.fullmatch(r"[TCEB]-\d+[a-z]?", key_of(issue)))


def question_key(ticket, q):
    return f"question:{ticket}:{q['to']}:{q['at']}"


def candidate(kind, lane, issue, key):
    text = " ".join(str(tk.cf(issue).get(n) or "") for n in ("Where", "See"))
    engine = kind not in ASKED and (lane in ENGINE_LANES or bool(ENGINE.search(text)))
    title = refinement.strip_id(issue["subject"])
    return {"kind": kind, "lane": lane, "ticket": key_of(issue), "title": title, "key": key, "engine": engine,
            "issue": issue["id"]}


def candidates(issues, full, waiting, by_user, cycle, state, now=None, in_review=(), conflicts=(), ended=()):
    """Everything each lane could be woken for, and the Ready tickets reserved for the user.
    `full`: {issue id: the issue with its journals}; `waiting`: tk.waiting_questions(); `in_review`: tickets with a PR open;
    `conflicts`: {ticket: the head of its PR that no longer merges cleanly}; `ended`: the closed Waysteps."""
    out, reserved = [], []
    lanes = {l: u for u, l in by_user.items()}
    for i in issues:
        f = full.get(i["id"])
        if not f or i["status"]["name"] != "In progress" or not is_ticket(i):
            continue
        for q in tk.questions(f, by_user, lanes):
            a, lane = q["answer"], q["from"]
            if not a or not lane or stamp(a["at"]) <= state["since"]:
                continue
            if q["choices"] in (tk.REVIEW_CHOICES, tk.SIGN_CHOICES) and not re.match(r"\W*(changes needed|not yet)\b", a["text"], re.I):
                continue   # an approval asks nothing more of the lane
            if any(by_user.get(j["user"]["id"]) == lane and j["created_on"] > a["at"] for j in f.get("journals", [])):
                continue   # the lane has been back since
            out.append(candidate("answer", lane, i, f"answer:{key_of(i)}:{a['at']}"))
    for _, i, q in waiting:
        if q["to"] in lanes and is_ticket(i):   # T-847: a consult (its Consult: line) is woken as its own kind
            kind = "consult" if tk.consults.consult_of(q.get("words")) else "question"
            out.append(candidate(kind, q["to"], i, question_key(key_of(i), q)))
            out[-1]["sign"] = q.get("choices") == tk.SIGN_CHOICES
    going, whole = waysteps.open_steps(issues), whole_now(issues, ended)
    last = {}
    for w in state["wakes"]:
        if w["kind"] not in ASKED:
            last[w["lane"]] = w
    for i in issues:
        lane, name = refinement.lane_of(i), i["status"]["name"]
        if not lane or not is_ticket(i):
            continue
        if key_of(i) in conflicts and name in ("In progress", "Code Review"):
            out.append(candidate("conflict", lane, i, f"conflict:{key_of(i)}:{conflicts[key_of(i)]}"))
        elif key_of(i) in going:
            continue   # T-897: its Waysteps are the work
        elif key_of(i) in whole and key_of(i) not in in_review and (name == "In progress" or (
                name in ("Cycle Backlog", "Ready for Development", "Re-Open") and (i.get("fixed_version") or {}).get("name") == cycle)):
            if "user" in refinement.marks(i):
                reserved.append(key_of(i))
            else:
                out.append(candidate("integrate", lane, i, f"integrate:{key_of(i)}:{whole[key_of(i)]}"))
        elif name == "In progress" and lane in last and last[lane]["ticket"] == key_of(i):
            out.append(candidate("unfinished", lane, i, last[lane]["key"]))
        elif (name == "In progress" and now and (i.get("fixed_version") or {}).get("name") == cycle
              and now - stamp(i["updated_on"]) >= UNTOUCHED and key_of(i) not in in_review):
            if "user" in refinement.marks(i):
                reserved.append(key_of(i))
            else:
                out.append(candidate("stalled", lane, i, f"stalled:{key_of(i)}:{cycle}"))
                out[-1]["rank"] = (refinement.PRIORITY.get((i.get("priority") or {}).get("name"), 2), i["id"])
        elif name in ("Ready for Development", "Re-Open") and (i.get("fixed_version") or {}).get("name") == cycle:
            if "user" in refinement.marks(i):
                reserved.append(key_of(i))
            else:
                out.append(candidate("ready", lane, i, f"ready:{key_of(i)}:{cycle}"))
                out[-1]["rank"] = (refinement.PRIORITY.get((i.get("priority") or {}).get("name"), 2), i["id"])
    return out, reserved


def unblocked(cands, blocked):
    """(the candidates that can go ahead, {lane: what the others wait for}) (T-924). What another lane asked of it, its
    answers and its conflicts never wait."""
    left, waits = [], {}
    for c in cands:
        if c["kind"] in WORK and c["ticket"] in blocked:
            said = f"{c['ticket']} for {' and '.join(blocked[c['ticket']])}"
            if said not in waits.setdefault(c["lane"], []):
                waits[c["lane"]].append(said)
        else:
            left.append(c)
    return left, {lane: "waits: " + ", ".join(w) for lane, w in waits.items()}


def whole_now(issues, ended):
    """{Challenge: when its last Waystep ended}, of those with none open and at least one Done (T-897)"""
    going, out, done = waysteps.open_steps(issues), {}, set()
    for i in ended:
        _, status, of, _ = waysteps.row(i)
        if of and of not in going:
            out[of] = max(out.get(of, ""), i.get("closed_on") or i["updated_on"])
            if status in tk.DONE:
                done.add(of)
    return {of: at for of, at in out.items() if of in done}


# ---- out of work, a lane takes its own (T-895) -----------------------------------------------------------------------
def settled(cycle, state):
    """Is the cycle's plan in? Until the Monday's refinement and GAMEPLAN are, its Cycle Backlog still waits for them."""
    if not cycle:
        return False
    cy = tk.frm_named(cycle)
    if not (refinement.cycle_folder(cy) / "refinement.json").exists():
        return True
    planned = cy["start"] < tk.frm_named(refinement.PLANNED_FROM)["start"] or cycle in state.get("planned", ())
    return cycle in state.get("refined", ()) and planned


def chosen(rm, nxt):
    """The user's own picks for the next cycle, {} before it is proposed; None when they cannot be read, and then nothing
    of the next cycle is taken."""
    if not (refinement.cycle_folder(nxt) / "refinement.json").exists():
        return {}
    try:
        picks = tk.site(rm, tk.EUDAIMONIA, f"/api/refinement?cycle={nxt['name']}", timeout=10)["picks"]
        return picks if isinstance(picks, dict) else None
    except (SystemExit, OSError, http.client.HTTPException, KeyError, TypeError):
        return None


def in_hand(issues, cycle, in_review=(), blocked=()):
    """The lanes with a ticket of this cycle In progress and no PR of it open: not out of work, whoever is at it. A Challenge
    with Waysteps still open is none of it (T-897), nor a blocked ticket (T-924)."""
    going = waysteps.open_steps(issues)
    return {refinement.lane_of(i) for i in issues if i["status"]["name"] == "In progress" and key_of(i) not in in_review and key_of(i) not in going
            and key_of(i) not in blocked and (i.get("fixed_version") or {}).get("name") == cycle and "user" not in refinement.marks(i)}


def pulls(issues, cycle, nxt, picks, field_of, busy=(), in_review=()):
    """Pure: what each lane could take for itself. rank: this cycle's before the next's, its own before its Field's."""
    out, going = [], waysteps.open_steps(issues)
    for i in issues:
        key, name, at = key_of(i), i["status"]["name"], (i.get("fixed_version") or {}).get("name")
        if not is_ticket(i) or key in in_review or key in going:
            continue
        pick = (picks or {}).get(key) or {}
        owner = refinement.lane_of(i)
        if at == cycle and name == "Cycle Backlog":
            later = 0
        elif picks is None or name not in refinement.OPEN_PLACES + ("Ready for Development", "Re-Open"):
            continue
        elif pick.get("place") == "cycle" or (at == nxt and name != "Backlog" and not pick.get("place")):
            later, owner = 2, pick.get("lane") or owner
        else:
            continue
        if not owner or "user" in refinement.marks(i):
            continue
        field = None if owner in ALONE else field_of.get(owner)
        for lane in [owner] + [l for l, f in field_of.items() if field and f == field and l != owner]:
            if lane in busy or (lane in ALONE and lane != owner):
                continue
            c = candidate("pull", lane, i, f"ready:{key}:{cycle}")   # Ready once taken, so its tries count on
            c.update(of=owner, engine=c["engine"] or owner in ENGINE_LANES, where="next cycle" if later else "Cycle Backlog",
                     rank=(later + (lane != owner), refinement.PRIORITY.get((i.get("priority") or {}).get("name"), 2), i["id"]),
                     was=(name, refinement.lane_of(i)))
            out.append(c)
    return out


def take(c, cycle):
    """Make a pulled ticket the lane's own and Ready in this cycle, with the lane's key. False if it moved since."""
    try:
        rm = tk.Redmine(c["lane"])
        p, i = tk.find(rm, c["ticket"])
        if (i["status"]["name"], refinement.lane_of(i)) != c["was"]:
            raise SystemExit("it moved on since")
        issue = {"status_id": rm.statuses()["Ready for Development"], "assigned_to_id": tk.lane_ids(rm)[c["lane"]],
                 "fixed_version_id": rm.versions(p["identifier"])[cycle]}
        if "Revolution" in p["fields"]:
            issue["custom_fields"] = [{"id": p["fields"]["Revolution"], "value": ""}]
        whose = "" if c["of"] == c["lane"] else f", from channel {c['of']}"
        tk.update(rm, c["ticket"], issue, f"Taken into {cycle} by channel {c['lane']}{whose}: out of work, from the "
                                          + ("next cycle's chosen tickets." if c["where"] == "next cycle" else "Cycle Backlog."))
        return True
    except (SystemExit, KeyError) as e:
        print(f"channel {c['lane']}: could not take {c['ticket']}: {e}", file=sys.stderr)
        return False


def dry(skip, busy, field_of):
    """Pure: {Field: its lanes out of work}, where a lane found nothing, its Field's included. One that works alone is not told of:
    a quiet writer is no Field out of work."""
    out = {}
    for lane, why in skip.items():
        if why == "nothing due" and lane not in busy and lane not in ALONE and field_of.get(lane):
            out.setdefault(field_of[lane], []).append(lane)
    return out


def dry_letter(field, lanes, issues, field_of, cycle):
    """Pure: (subject, body, tickets) of the Conductor's letter."""
    top = [i for i in issues if i["status"]["name"] == "Revolution Backlog" and is_ticket(i)
           and field_of.get(refinement.lane_of(i)) == field]
    top.sort(key=lambda i: (tk.cf(i).get("Revolution") or "", refinement.PRIORITY.get((i.get("priority") or {}).get("name"), 2), i["id"]))
    body = (f"Out of work in {cycle}: {', '.join(sorted(lanes))}. The Cycle Backlog has nothing left for {field}, nor has what you "
            f"chose for the next cycle.\n\n")
    if top:
        body += "The top of our Revolution Backlog:\n" + "\n".join(
            f"- {key_of(i)} {refinement.strip_id(i['subject'])[:100]} ({refinement.lane_of(i)})" for i in top[:5]) + \
            "\n\nIf you want any of them now, move them to the Cycle Backlog from REFINEMENT's backlog buttons. Until then we rest."
    else:
        body += "Our Revolution Backlog is empty too. If you want something from the Backlog now, REFINEMENT's backlog buttons move it. Until then we rest."
    return f"{field} is out of work in {cycle}", body, [key_of(i) for i in top[:5]]


def tell_dry(found, issues, field_of, cycle, state):
    """Each dry Field's Conductor writes to the user, once a cycle."""
    tool = str(Path(__file__).resolve().parent / "tickets.py")
    for field, lanes in found.items():
        mark, lead = f"{cycle}:{field}", org.CONDUCTORS.get(field)
        if not lead or mark in state.get("dry", ()):
            continue
        subject, body, about = dry_letter(field, lanes, issues, field_of, cycle)
        cmd = [sys.executable, tool, "dmail", "--lane", lead, "--kind", "request", "--subject", subject, "--body", body]
        for t in about:
            cmd += ["--ticket", t]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode:
            print(f"{field}: its letter was not sent: {(r.stderr or r.stdout).strip()}", file=sys.stderr)
        else:
            state["dry"] = [*state.get("dry", ()), mark][-50:]


def caps(got, keep=False):
    """(the usage cap, the credit usage cap): THE COMPANY's, as EUDAIMONIA says them now (E-88); when it can't be read,
    the last it said (kept in caps.json), so a cap the user lowered is never lifted by the site being down; the defaults
    only when it never has. Each cap on its own."""
    ok = lambda v: isinstance(v, int) and not isinstance(v, bool) and 0 <= v <= 99   # noqa: E731
    c = got.get("caps") if isinstance(got, dict) else None
    last = read(kept("caps"), {})
    out = tuple(c[k] if isinstance(c, dict) and ok(c.get(k)) else last[k] if isinstance(last, dict) and ok(last.get(k)) else d
                for k, d in (("usage", USE_WEEK), ("credit", USE_CREDIT)))
    if keep and isinstance(c, dict) and all(ok(c.get(k)) for k in ("usage", "credit")):
        write(kept("caps"), {**(last if isinstance(last, dict) else {}), "usage": c["usage"], "credit": c["credit"]})
    return out


def daily(got, keep=False):
    """The wakes a day, every lane together (T-876): THE COMPANY's, else the last it said, else A_DAY. Kept as caps() are."""
    ok = lambda v: isinstance(v, int) and not isinstance(v, bool) and 0 <= v <= 99   # noqa: E731
    c, last = got.get("caps") if isinstance(got, dict) else None, read(kept("caps"), {})
    last = last if isinstance(last, dict) else {}
    if isinstance(c, dict) and ok(c.get("wakes")):
        if keep:
            write(kept("caps"), {**last, "wakes": c["wakes"]})
        return c["wakes"]
    return last["wakes"] if ok(last.get("wakes")) else A_DAY


def decide(cands, lanes, locks, busy, stop, stop_lanes, settings, prs, state, usage, now, away=None, closed=None, cap=None, a_day=A_DAY,
           hours=None, own=None, open_=None, harness=None, waits=None):
    """Pure: (the candidates to wake, {lane: why it is not woken}, candidates that failed twice). closed: why it is not
    working time for anyone (working_hours), after STOP and the usage limits, which FERMATA never lifts. cap: (the usage
    cap, the credit usage cap), caps() above. a_day: the wakes a day, daily() above. hours, own and open_: each lane's own
    working time, limit and linked session, lane_hours(), limits() and linked() above. harness: harnessed() below, each lane
    another harness works; the plan's use and the caps on it are Claude's alone. waits: unblocked()'s, why a lane has nothing."""
    week_cap, credit_cap = cap or (USE_WEEK, USE_CREDIT)
    skip, gave_up, order, others = {}, [], [], {}
    today = [w["lane"] for w in state["wakes"] if datetime.date.fromtimestamp(w["at"]) == datetime.date.fromtimestamp(now)]
    wakes_today = len(today)
    harness, every = harness or {}, None
    if stop:
        pass
    elif usage.get("week") is None:
        every = "the plan's use is not known"
    elif usage["week"] >= week_cap:
        every = f"over usage cap ({usage['week']:g}% \u2265 {week_cap}%)"
    elif usage.get("credit") is not None and usage["credit"] >= credit_cap:
        every = f"over credit usage cap ({usage['credit']:g}% \u2265 {credit_cap}%)"
    elif (usage.get("5h") or 0) > USE_5H:
        every = f"the 5-hour use is {usage['5h']:g}%, over {USE_5H}%"

    def its_limit(lane):
        kind, most = (own or {}).get(lane, (None, 0))
        if kind == "wakes":
            return f"its own {most} wakes a day are used" if today.count(lane) >= most else None
        if lane in harness:
            return None   # the plan's week and its credits are Claude's
        at = usage.get({"usage": "week"}.get(kind, kind)) if kind else None
        return f"over its own {'credit ' if kind == 'credit' else ''}usage limit ({at:g}% \u2265 {most}%)" if at is not None and at >= most else None
    mode = settings.get("lanes", "desk")
    for lane in lanes:
        if stop:
            skip[lane] = "STOP is on"
        elif every and lane not in harness:
            skip[lane] = every
        elif (hours or {}).get(lane, closed):   # its own hours, or the company's
            skip[lane] = hours[lane] if lane in (hours or {}) else closed
        elif lane in stop_lanes:
            skip[lane] = "STOP is on for this lane"
        elif lane in locks:
            skip[lane] = f"running: {locks[lane]['ticket']}"
        elif lane in busy:
            skip[lane] = "a session of this lane is already at work"
        elif lane in (open_ or {}):
            skip[lane] = open_[lane]
        elif lane in (away or {}):
            skip[lane] = away[lane]
        elif mode == "desk" and lane not in DESK:
            skip[lane] = "not a desk lane"
        elif its_limit(lane):
            skip[lane] = its_limit(lane)
        if lane in skip:
            continue
        theirs = [c for c in cands if c["lane"] == lane]
        if mode == "manual":
            theirs = [c for c in theirs if c["ticket"] in settings.get("tickets", ())]
        if mode == "desk":   # a desk lane does not take a hardware lane's ticket
            theirs = [c for c in theirs if c.get("of", lane) in DESK]
        idle = (waits or {}).get(lane, "nothing due")
        if lane in harness:   # E-152: it signs nothing, and changes code only where the user ticked it
            every_one, code = theirs, harness[lane].get("code") is True
            theirs = [c for c in theirs if not c.get("sign") and (code or c["kind"] in ASKED)]
            if not code:
                idle = "its harness only answers: CHANGES CODE is off" if len(theirs) < len(every_one) else "nothing to answer"
            elif len(theirs) < len(every_one):
                idle = "its harness signs nothing"
        tried = [c for c in theirs if sum(w["key"] == c["key"] for w in state["wakes"]) >= TRIES]
        gave_up += tried
        # two PRs waiting hold back new work only: an answer or a review is how those PRs get finished
        held = [c for c in theirs if c["kind"] in NEW_WORK and prs.get(lane, 0) >= PRS]
        theirs = sorted((c for c in theirs if c not in tried and c not in held),
                        key=lambda c: (KINDS.index(c["kind"]), c.get("rank", (0, c["issue"]))))
        if theirs:
            order.append(theirs[0])
            others[lane] = theirs[1:]
        else:
            skip[lane] = (f"{prs[lane]} PRs wait on the user" if held else
                          f"tried twice: {', '.join(c['ticket'] for c in tried)}" if tried else idle)
    last = {w["lane"]: w["at"] for w in state["wakes"]}
    # an idle lane's own ticket is its own before a Field-mate's
    order.sort(key=lambda c: (KINDS.index(c["kind"]), c.get("of", c["lane"]) != c["lane"], last.get(c["lane"], 0), c["lane"]))
    wake, engine = [], any(l.get("engine") for l in locks.values())
    taken = {l["ticket"] for l in locks.values()}
    using = {l["harness"] for l in locks.values() if l.get("harness")}
    for c in order:
        its = harness.get(c["lane"], {}).get("id")
        if its and its in using:
            skip[c["lane"]] = "its harness is at work for another channel"
            continue
        if c["kind"] == "pull":   # two idle lanes of a Field never take the same one
            free = [x for x in [c] + others[c["lane"]] if x["ticket"] not in taken and not (x["engine"] and engine)]
            if not free:
                skip[c["lane"]] = "another lane has the engine, or what it would take"
                continue
            c = free[0]
        if len(locks) + len(wake) >= AT_ONCE:
            skip[c["lane"]] = f"{AT_ONCE} lanes are already running"
        elif wakes_today + len(wake) >= a_day:
            skip[c["lane"]] = f"the company's {a_day} wakes a day are used"
        elif c["engine"] and engine:
            skip[c["lane"]] = "another lane has the engine"
        else:
            wake.append(c)
            taken.add(c["ticket"])
            using |= {its} - {None}
            engine = engine or c["engine"]
    return wake, skip, gave_up


# ---- GitHub --------------------------------------------------------------------------------------------------------
def lane_prs(state):
    """Every lane's PR in every repo: branches lane/<lane>/<ticket>, ours and never a fork's."""
    out = []
    for repo, name in REPOS.items():
        r = subprocess.run(["gh", "pr", "list", "--repo", f"CodeMusic/{name}", "--state", state, "--search",
                            "head:lane/", "--limit", "100", "--json", "number,headRefName,headRefOid,mergeable,mergedAt,state,url,isCrossRepository"],
                           capture_output=True, text=True, timeout=60)
        if r.returncode:
            raise SystemExit(f"gh pr list {name}: {r.stderr.strip()[:200]}")
        for p in json.loads(r.stdout):
            m = BRANCH.match(p["headRefName"])
            if m and not p["isCrossRepository"]:
                out.append({**p, "repo": repo, "lane": m.group(1), "ticket": m.group(2)})
    return out


def pr_commits(pr):
    r = subprocess.run(["gh", "pr", "view", pr["url"], "--json", "commits"], capture_output=True, text=True, timeout=60)
    if r.returncode:
        raise SystemExit(f"gh pr view {pr['url']}: {r.stderr.strip()[:200]}")
    return [f"{pr['repo']}@{c['oid'][:9]}" for c in json.loads(r.stdout)["commits"]]


# ---- commands ------------------------------------------------------------------------------------------------------
WHY = {"answer": "a question you asked in it has been answered, or its review or its Conductor asked for changes",
       "consult": "another lane is consulting you about this area, where you have worked before",
       "question": "another lane's question, review or sign-off in it waits on you",
       "conflict": "its pull request no longer merges cleanly: bring the branch it goes into (main, or context-content) into yours, "
                   "run the tests, push, and ask for review again",
       "unfinished": "you were woken for it before and it is still In progress",
       "integrate": "its Waysteps are all finished. Check that they work together as the whole it asks for, fix what does not, "
                    "then finish it (step 6)",
       "stalled": "it is In progress in this cycle and nobody has touched it for two days. Its branch and its notes say how "
                  "far it got: carry on from there, or ask the user if nothing is left that a session can do",
       "ready": "it is Ready for Development, or opened again, in this cycle",
       "pull": "you were out of work, so you took it: the next ticket waiting for you or for your Field. It is Ready for "
               "Development in this cycle and yours"}


def brief(c):
    own = BRIEF.with_name(f"metronome_{c['lane']}.md")   # what this channel's work asks for besides
    return "\n\n".join(p.read_text(encoding="utf-8").split("\n---\n", 1)[1].strip() for p in (BRIEF, own) if p.exists()).format(
        lane=c["lane"], ticket=c["ticket"], title=c["title"], kind=c["kind"], branch=f"lane/{c['lane']}/{c['ticket']}", why=WHY[c["kind"]])


def with_charter(prompt, lane):
    """d-Suite 6.3: a spoken dial is put in every brief when it wakes (FRM/DIALS.md): the lane's Field's CHARTER follows the
    brief, when it holds anything and the site can be read"""
    import commons
    words = commons.field_charter(lane, commons.lane_field(lane))
    return prompt + ("\n\nHow your Field works now, by its own decisions (a culture's charter, never wider than the steps above):\n" + words if words else "")


def ask_user(lane, key, question):
    tool = str(Path(__file__).resolve().parent / "tickets.py")
    r = subprocess.run([sys.executable, tool, "ask", key, "--lane", lane, "--question", question],
                       capture_output=True, text=True)
    if r.returncode:
        print((r.stderr or r.stdout).strip(), file=sys.stderr)
    return r.returncode == 0


GRACE = datetime.timedelta(hours=2)   # past the picks' deadline, so a session sent to apply them goes first


def to_refine(cycle, state, at=None):
    """The cycle whose refinement waits to be applied, if any: it was proposed, and its picks' deadline is GRACE past."""
    if not cycle or cycle in state.get("refined", ()):
        return None
    page = refinement.cycle_folder(tk.frm_named(cycle)) / "refinement.json"
    if not page.exists():
        return None
    deadline = json.loads(page.read_text(encoding="utf-8")).get("deadline")
    if deadline and (at or datetime.datetime.now()) < datetime.datetime.fromisoformat(deadline) + GRACE:
        return None
    return cycle


def to_plan(cycle, state):
    """T-894: the cycle whose GAMEPLAN waits to be applied, if any: its refinement is in."""
    if not cycle or cycle not in state.get("refined", ()) or cycle in state.get("planned", ()):
        return None
    return cycle if tk.frm_named(cycle)["start"] >= tk.frm_named(refinement.PLANNED_FROM)["start"] else None


def votes(day=None):
    """T-894: once a day, the daemons' votes for a cycle about to start, in the background. gameplan.py knows if one is."""
    mark = HOME / "metronome" / "gameplan-votes"
    today = (day or datetime.date.today()).isoformat()
    if read(mark, None) == today:
        return False
    write(mark, today)
    with open(HOME / "metronome" / "gameplan.log", "a") as log:
        subprocess.Popen([sys.executable, "tools/gameplan.py", "vote", "--write"], cwd=str(Path(__file__).resolve().parent.parent),
                         stdout=log, stderr=log, start_new_session=True)
    return True


def editorial():
    """Every round: what the user asked for at THE DESK becomes a ticket, and the cycle's post is opened, in the background
    (tools/editorial.py). Only where the blog's keys are."""
    if not (Path.home() / ".blog.env").exists():
        return False
    with open(HOME / "metronome" / "editorial.log", "a") as log:
        subprocess.Popen([sys.executable, "tools/editorial.py", "round", "--write"], cwd=str(Path(__file__).resolve().parent.parent),
                         stdout=log, stderr=log, start_new_session=True)
    return True


def syncups(day=None):
    """T-835: the first wake of a working day makes each Field's SyncUp (tools/syncup.py), in the background so no lane
    waits on its voices. Started once a day: the marker says it was, whatever became of it (its log beside it)."""
    day = day or datetime.date.today()
    mark = HOME / "metronome" / f"syncup-{day.isoformat()}"
    if mark.exists() or tk.frm_cycle_on(day) is None:
        return False
    mark.parent.mkdir(parents=True, exist_ok=True)
    mark.write_text("")
    for old in mark.parent.glob("syncup-*"):
        if old != mark and old.suffix != ".log":
            old.unlink(missing_ok=True)
    with open(mark.parent / "syncup.log", "a") as log:   # T-839: then the week's 1:1s, which oneone.py makes only in a 1:1 week; T-841: then the day's PARALLAX; T-852: RESONANCE; d-Suite 3.6: each also as a DOC; T-930: before them, whether a ShowCase is owed
        subprocess.Popen(["/bin/sh", "-c", '"$0" tools/tickets.py latent --write; "$0" tools/showcase.py due --act; "$0" tools/syncup.py --write --voice --park --doc; "$0" tools/oneone.py --write --voice --doc; '
                          '"$0" tools/parallax.py --write --voice; "$0" tools/parallax.py --file-ideas; '
                          '"$0" tools/resonance.py --write --notes --doc', sys.executable],
                         cwd=str(Path(__file__).resolve().parent.parent), stdout=log, stderr=log, start_new_session=True)
    return True


def harnessed():
    """{lane: the harness that works it}, of the lanes on THE COMPANY worked by one that is not Claude (E-121, E-152)."""
    return {lane: org.HARNESSES[who] for lane, who in org.WORKERS.items() if who in org.HARNESSES}


def unrun():
    """{lane: why} for each lane whose harness can't be woken now: its TEST has not passed, its day's money is spent, or
    nothing runs that kind (E-152)."""
    org.refresh()
    its = harnessed()
    return {lane: f"worked by {its[lane]['name']}: {its[lane].get('why') or 'it is not ready'}" if lane in its else f"worked by {who}, which has no runner"
            for lane, who in org.WORKERS.items() if who != "claude" and not (lane in its and its[lane].get("runs") is True)}


def due(args):
    if args.take:   # two runs at the same moment never take the same lane; let go when the process ends
        (HOME / "metronome").mkdir(parents=True, exist_ok=True)
        args.held = open(HOME / "metronome" / "taking", "w")
        fcntl.flock(args.held, fcntl.LOCK_EX)
    now = time.time()
    state, beats = load_state(now), presence(now)
    locks = live_locks(now, beats)
    cycle = (tk.frm_cycle_on() or {}).get("name")
    if stopped():
        print(json.dumps({"wake": [], "skipped": {"every lane": "STOP is on"}}, indent=1))
        return
    if (HOME / "LOW-SPACE").exists():   # tools/caretaker.py's: nobody new is woken; running sessions are left to finish
        print(json.dumps({"wake": [], "skipped": {"every lane": "this Mac is low on disk space"}}, indent=1))
        return
    if (HOME / "BUSY").exists():        # tools/throttle.py's: the sessions running already have the Mac's CPU or memory
        print(json.dumps({"wake": [], "skipped": {"every lane": "this Mac is busy"}}, indent=1))
        return
    rm = tk.Redmine("ops")
    lanes = tk.lane_ids(rm)
    by_user = {u: l for l, u in lanes.items()}
    issues = refinement.all_issues(rm, "status_id=open&sort=id")
    full = {i["id"]: rm.call("GET", f"/issues/{i['id']}.json?include=journals")["issue"] for i in issues
            if i["status"]["name"] == "In progress" and stamp(i["updated_on"]) > state["since"]}
    opened, prs = lane_prs("open"), {}
    cands, reserved = candidates(issues, full, tk.waiting_questions(rm), by_user, cycle, state, now, {p["ticket"] for p in opened},
                                 {p["ticket"]: p["headRefOid"] for p in opened if p["mergeable"] == "CONFLICTING"},
                                 waysteps.ended(rm, refinement))
    blocked = waysteps.blocked(issues, waysteps.relations(rm, issues))
    for p in opened:
        prs[p["lane"]] = prs.get(p["lane"], 0) + 1
    on = available(rm)
    closed, fermata = working_hours(rm, on)
    away = {**away_lanes(rm, on), **unrun()}
    for lane in sorted(lanes):
        if failing(state, lane, now):
            if args.take and call_in_sick(lane):
                state["sick"][lane] = now
                away[lane] = "called in sick: its last two sessions failed"
            elif not args.take:
                away[lane] = "its last two sessions failed: would be called in sick"
    mode, field_of, full_hands, picks = settings(rm, args.take), dict(org.FIELD_OF), set(), None
    if settled(cycle, state):
        reviewed = {p["ticket"] for p in opened}
        nxt, full_hands = tk.frm_cycle(tk.frm_named(cycle)["n"] + 1), in_hand(issues, cycle, reviewed, blocked)
        picks = chosen(rm, nxt)
        cands += pulls(issues, cycle, nxt["name"], picks, field_of, full_hands, reviewed)
    cands, waits = unblocked(cands, blocked)
    wake, skip, gave_up = decide(
        cands, sorted(lanes), locks, {l for l, (_, w) in beats.items() if now - w < BUSY}, False,
        {l for l in lanes if stopped(l)}, mode, prs, state,
        {"week": args.usage_week, "5h": args.usage_5h, "credit": args.usage_credit}, now, away, closed, caps(on, args.take), daily(on, args.take),
        lane_hours(on), limits(on, args.take), linked(on), harnessed(), waits)
    others, started = harnessed(), []
    if args.take:
        votes()
        editorial()
    if args.take and not closed and wake:
        syncups()
    if args.take:
        took = []   # this run becomes one Claude channel's session; another harness's is started, and goes on by itself
        for c in wake:
            if c["lane"] not in others and any(x["lane"] not in others for x in took):
                continue
            if c["kind"] == "pull" and not take(c, cycle):
                skip[c["lane"]] = f"could not take {c['ticket']}"
                continue
            took.append(c)
        wake = took
        if picks is not None and mode.get("lanes") != "manual":
            tell_dry(dry(skip, full_hands, field_of), issues, field_of, cycle, state)
        for c in wake:
            # a Claude channel's lock names the session it became, so `tickets.py answer --user` knows it woken (T-902)
            session = os.environ.get("CLAUDE_CODE_SESSION_ID", "").strip()
            its = ({"harness": others[c["lane"]]["id"], "run": secrets.token_hex(8)} if c["lane"] in others
                   else {"session": session} if session else {})
            c.update(its)
            write(kept(c["lane"]), {"at": now, **{k: c[k] for k in ("lane", "ticket", "kind", "key", "engine")}, **its})
            state["wakes"].append({"at": now, **{k: c[k] for k in ("lane", "ticket", "kind", "key")}})
        for c in gave_up:
            if c["kind"] not in ASKED and c["key"] not in state["gave_up"] and ask_user(
                    c["lane"], c["ticket"], "I was woken for this twice and did not finish it. What should I do?"):
                state["gave_up"].append(c["key"])
        write(kept("state"), state)
        import harness   # after the state is written: a run that ends soon lets its lock go, and writes there too
        for c in [c for c in wake if c["lane"] in others]:
            wake.remove(c)
            wrong = harness.start(c, others[c["lane"]])
            if wrong:
                skip[c["lane"]] = f"its harness could not be started: {wrong}"
                let_go(c["lane"], False)
            else:
                started.append({**{k: c[k] for k in ("lane", "ticket", "kind")}, "harness": others[c["lane"]]["name"]})
    print(json.dumps({"cycle": cycle, **({"refine": cycle} if to_refine(cycle, state) else {}), **({"gameplan": cycle} if to_plan(cycle, state) else {}), **({"fermata": True} if fermata else {}), **({"started": started} if started else {}),
                      "wake": [{**{k: c[k] for k in ("lane", "ticket", "kind")},
                                **({"harness": others[c["lane"]]["name"]} if c["lane"] in others else   # never with --take
                                   {"session_title": f"Lane {c['lane']}: {c['ticket']} {c['title']}"[:90], "prompt": with_charter(brief(c), c["lane"])})}
                               for c in wake], "skipped": skip, "reserved for the user": reserved}, indent=1, ensure_ascii=False))


def tidy(args):
    now = time.time()
    if stopped():
        print("STOP is on: nothing tidied")
        return
    state, beats = load_state(now), presence(now)
    live = live_locks(now, beats)
    for f in (HOME / "metronome").glob("*.json"):
        if f.stem not in KEEPS and f.stem not in live:
            print(f"channel {f.stem}: its lock is stale" + (", cleared" if args.act else ""))
            if args.act:
                f.unlink()
                ended(state, f.stem, False, now)   # it died without releasing: a failed session
    import reviews
    try:   # T-896: reviews handed on, sign-offs asked, what is ready told, and merged where the user lets it be
        reviews.turn(args.act, state, live)
    except reviews.AWAY as e:
        print(f"reviews: left for the next run: {e}", file=sys.stderr)
    by_ticket = {}
    for p in lane_prs("all"):
        by_ticket.setdefault(p["ticket"], []).append(p)
    rm = None
    for key, prs in sorted(by_ticket.items()):
        new = [p for p in prs if p["state"] != "OPEN" and p["url"] not in state["handled"]]
        if not new or any(p["state"] == "OPEN" for p in prs):
            continue   # nothing to do, or another of its PRs is still open
        lane = new[0]["lane"]
        rm = rm or tk.Redmine("ops")
        _, issue = tk.find(rm, key)
        rejected = [p for p in new if p["state"] == "CLOSED"]
        ok = True
        if issue["status"].get("is_closed") or issue["status"]["name"] in tk.CLOSED:
            pass
        elif rejected:
            print(f"{key}: {rejected[0]['url']} was closed without merging: the user is asked what should change")
            ok = args.act and ask_user(lane, key, f"You closed {rejected[0]['url']} without merging it. What should change?")
        else:
            lanes = tk.lane_ids(rm)
            asked = tk.questions(issue, {u: l for l, u in lanes.items()}, lanes)
            unanswered = [q["to"] for q in asked
                          if not q["answer"] and q["choices"] != tk.SIGN_CHOICES]   # merged without the sign-off: the user's to do
            if unanswered:
                print(f"{key}: merged, and still waits on {', '.join(unanswered)}")
                continue
            # T-902: an answer that came after the work merged is not in it -- C-441 was closed on its first part's merge
            # the moment the user's answers to what came next were counted -- so its channel reads it before it closes
            first = min((p["mergedAt"] for p in new if p["state"] == "MERGED" and p.get("mergedAt")), default=None)
            later = [q for q in asked if first and q["answer"] and q["answer"]["at"] > first
                     and q["choices"] not in (tk.REVIEW_CHOICES, tk.SIGN_CHOICES)]
            if later:
                who = sorted({"the user" if q["to"] == "user" else f"channel {q['to']}" for q in later})
                print(f"{key}: merged, but {' and '.join(who)} answered since: back to In progress for channel {lane}, not closed")
                if args.act:
                    if issue["status"]["name"] != "In progress":
                        tk.update(rm, key, {"status_id": rm.statuses()["In progress"]},
                                  f"Its pull requests are merged ({', '.join(p['url'] for p in new if p['state'] == 'MERGED')}), "
                                  f"but {' and '.join(who)} answered after the first of them ({later[-1]['answer']['at'][:10]}), "
                                  f"so it is not closed: channel {lane} reads the answer, then carries on or closes it.")
                    state["handled"] += [p["url"] for p in new]
                continue
            commits = [c for p in prs if p["state"] == "MERGED" for c in pr_commits(p)]
            left = waysteps.open_steps(refinement.all_issues(rm, "status_id=open")).get(key)
            if left:   # T-897: a Challenge is finished after its Waysteps
                print(f"{key}: merged, and its Waysteps {', '.join(left)} are still open, so not closed")
                if args.act:
                    tk.update(rm, key, {"status_id": rm.statuses()["In progress"]},
                              f"Merged ({', '.join(commits)}). It stays open until its Waysteps are finished: {', '.join(left)}.")
                    state["handled"] += [p["url"] for p in new]
                continue
            print(f"{key}: merged, so closed with {', '.join(commits)}")
            if args.act:
                tool = str(Path(__file__).resolve().parent / "tickets.py")
                cmd = [sys.executable, tool, "close", key, "--lane", lane]
                for c in commits:
                    cmd += ["--commit", c]
                ok = subprocess.run(cmd).returncode == 0
        if args.act and ok:
            state["handled"] += [p["url"] for p in new]
    if args.act:
        write(kept("state"), state)


def beat(args):
    if stopped(args.lane):
        print("STOP is on: finish the step you are on, commit nothing more, release the lock and end")
        sys.exit(4)
    lock = read(kept(args.lane), None)
    if not lock:
        print(f"channel {args.lane} holds no lock: it went an hour without a beat and was cleared, or was never taken. "
              f"Another session may have this ticket: stop here")
        sys.exit(5)
    write(kept(args.lane), {**lock, "at": time.time()})
    print(f"channel {args.lane}: {lock['ticket']}, alive")


def let_go(lane, began=True):
    """Take a lane's lock away. One that could not begin is not a try, and not one of the day's; but a failed session."""
    lock = read(kept(lane), None)
    if lock:
        kept(lane).unlink()
        state = load_state(time.time())
        if not began:
            mine = [w for w in state["wakes"] if w["lane"] == lane and w["key"] == lock["key"]]
            if mine:
                state["wakes"].remove(mine[-1])
        ended(state, lane, began, time.time())
        write(kept("state"), state)
    return bool(lock)


def release(args):
    # E-152: a harness's run lets go only of its own lock, never of one taken since
    if args.run and (read(kept(args.lane), None) or {}).get("run") != args.run:
        return print(f"channel {args.lane}: its lock is not this run's any more, and is left alone")
    print(f"channel {args.lane}: released" if let_go(args.lane, not args.not_started) else f"channel {args.lane} held no lock")


def refined(args):
    kind = "refined" if args.cmd == "refined" else "planned"
    state = load_state(time.time())
    state[kind] = sorted({*state.get(kind, ()), tk.frm_named(args.cycle)["name"]})
    write(kept("state"), state)
    print(f"{args.cycle}: {args.cmd}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("due")
    d.add_argument("--usage-week", type=float, help="percent of the plan's week used; not given, nobody is woken")
    d.add_argument("--usage-5h", type=float, help="percent of the 5-hour window used, where the plan has one")
    d.add_argument("--usage-credit", type=float, help="percent of the usage credits spent, where they are on (E-88)")
    d.add_argument("--take", action="store_true", help="take the lock of each channel to wake")
    t = sub.add_parser("tidy")
    t.add_argument("--act", action="store_true")
    for name in ("beat", "release"):
        x = sub.add_parser(name)
        x.add_argument("lane", type=lambda l: l if re.fullmatch(r"[a-z0-9-]+", l) and l not in KEEPS
                       else ap.error(f"not a lane: {l!r}"))
        if name == "release":
            x.add_argument("--not-started", action="store_true")
            x.add_argument("--run", default="", help="E-152: only the lock of this run")
    sub.add_parser("refined").add_argument("cycle")
    sub.add_parser("planned").add_argument("cycle")
    a = ap.parse_args()
    {"due": due, "tidy": tidy, "beat": beat, "release": release, "refined": refined, "planned": refined}[a.cmd](a)


if __name__ == "__main__":
    main()
