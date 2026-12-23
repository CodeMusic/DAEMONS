#!/usr/bin/env python3
"""gameplan.py -- GAMEPLAN: the next cycle's tickets get an estimate, and what fits becomes Ready (T-894; FRM/README.md).

    python3 tools/gameplan.py vote                       # the cycle that starts within four days: who would vote on what
    python3 tools/gameplan.py vote --write               # each Field's daemons vote (THE METRONOME runs this once a day)
    python3 tools/gameplan.py apply --cycle R2C2F        # what the Monday would do; --write does it, after refinement's apply

VOTE: every daemon of a Field picks a card for each ticket its Field has in the cycle, with the house's own model
(the hub's /api/ai/say). Only the cards leave this tool: they go to EUDAIMONIA's /gameplan, where the user may change any.
The most picked card is the estimate; on a tie, the higher. A vote already there is never asked for again.

APPLY writes the estimates into PRAXIS, then fills each Field up to its TEMPO (what it finishes a week, times the cycle's
weeks). What it carries counts first; then, in order, what waited in the cycle before, the user's own picks, and the
proposal's ranking. What fits becomes Ready for Development, assigned to its channel; the rest stays in the Cycle Backlog.
TEMPO is counted in tickets until a Field has finished a whole cycle of estimated ones, then in points. A Field with nothing
in hand always gets one. The same work is never counted twice (T-897): a Challenge counts, or its Waysteps do, and what is
counted elsewhere becomes Ready with what it is counted in. No votes stop nothing: a ticket without an estimate counts as a usual one.
"""
import argparse
import datetime
import fcntl
import re
import statistics
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import json  # noqa: E402
import org  # noqa: E402
import refinement  # noqa: E402
import resonance  # noqa: E402
import retro  # noqa: E402
import tickets as tk  # noqa: E402
import waysteps  # noqa: E402

FIRST = refinement.PLANNED_FROM
OPENS = datetime.timedelta(days=4)          # the voting, before the cycle's Monday
CARDS = ("1", "2", "3", "5", "8", "13", "21")   # EUDAIMONIA's src/redmine.ts ESTIMATES
AT_ONCE = 6                                 # tickets a daemon is asked about in one go
LATE = 10 * 60                              # seconds apply gives the votes still missing
ASIDE = ("Deferred", "Latent Backlog")      # on the cycle, but no work of it
HOW = ("Your team is about to plan its next cycle of work. Below are tickets. Judge how big each one is, for your team, and pick one card "
       "for it: 1 (a line or two), 2 (small), 3 (a few hours), 5 (a good piece of work, several parts), 8 (big), 13 (very big), "
       "21 (too big: it should be split). Answer with one line for each ticket, its id, a colon and the card, and nothing else. "
       "For example:\nT-1: 3\nC-2: 8")


# ---- counting ------------------------------------------------------------------------------------------------------
def size(t, f, picks):
    if f["by"] != "points":
        return 1
    e = estimate(t, picks)
    return int(e) if e else f["typical"]


def offered(votes):
    """The most picked card; on a tie, the higher. EUDAIMONIA's src/play.ts offered() is the same."""
    return max(set(votes), key=lambda c: (votes.count(c), CARDS.index(c))) if votes else None


def estimate(t, picks):
    return picks.get(t["id"]) or t["own"] or offered(list(t["votes"].values()))


def fits(f, its, picks):
    """The ids that become Ready. EUDAIMONIA's src/gameplan.ts fits() is the same."""
    its = [t for t in its if not t.get("in")]
    left = f["room"] - sum(size(t, f, picks) for t in its if t["held"])
    waits, got = [t for t in its if not t["held"]], []
    for t in waits:
        if size(t, f, picks) <= left:
            got.append(t["id"])
            left -= size(t, f, picks)
    return got or ([waits[0]["id"]] if waits and len(waits) == len(its) else [])


def ready(plan, picks):
    """The ids that become Ready in every Field: what fits, and what goes with it (T-897): a Waystep with the Challenge it is
    counted in, a Challenge with the first of its Waysteps. EUDAIMONIA's src/gameplan.ts ready() is the same."""
    its = plan["tickets"]
    got = {k for f in plan["fields"] for k in fits(f, [t for t in its if t["field"] == f["name"]], picks)}
    by_held, out = {t["id"]: t["held"] for t in its}, set(got)
    for t in its:
        if t.get("in") and not t["held"]:
            kin = [x["id"] for x in its if (x.get("of") == t["id"] if t["in"] == "steps" else x["id"] == t["in"])]
            if not kin or any(by_held[k] or k in got for k in kin):
                out.add(t["id"])
    return out


def once(its, steps):
    """Mark what is counted elsewhere: `in` is "steps" for a Challenge whose Waysteps count, or the Challenge a Waystep is
    counted in. `steps`: every Waystep PRAXIS has, as waysteps.row()s. With no estimate on either side, the Waysteps in this
    cycle are the ones voted on."""
    live, by = {}, {t["id"]: t for t in its}
    for key, status, of, e in steps:
        if of and not waysteps.set_aside(status):
            live.setdefault(of, {})[key] = e
    sizes = {of: [int(e) for e in s.values() if e in CARDS] for of, s in live.items()}
    for of, s in live.items():
        c, here = by.get(of), [by[k] for k in s if k in by]
        split = bool(sizes[of]) or (bool(here) and not (c and c["own"]))
        if c and split:
            c["in"] = "steps"
        for t in here:
            t["of"] = of
            if not split:
                t["in"] = of
            elif sizes[of] and not t["own"]:
                t["own"] = waysteps.nearest(sizes[of])
    return its


def tempo(tix, sizes, weeks, now):
    """One Field's: {by, tempo, room, typical}. `sizes` is {ticket: its estimate}."""
    full = [w["count"] for w in resonance.tempo_weeks(tix, now) if not w["so_far"]][-4:]
    by, pace, typical = "tickets", sum(full) / len(full), 1
    first, end = tk.frm_named(FIRST), resonance.week_start(now)
    if end.date() > first["end"]:
        start = max(end - datetime.timedelta(weeks=4), datetime.datetime.combine(first["start"], datetime.time(), datetime.timezone.utc))
        done = [sizes.get(t.id) for t in tix if t.counts and t.done_at() and start <= t.done_at() < end]
        known = [int(x) for x in done if x in CARDS]
        if known:
            by, typical = "points", statistics.median(known)
            pace = sum(int(x) if x in CARDS else typical for x in done) / ((end - start).days / 7)
    return {"by": by, "tempo": round(pace, 1), "room": round(pace * weeks), "typical": typical}


def fields_now(cy, now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    issues, versions, statuses = resonance.load_export()
    tix = resonance.once([resonance.Ticket(i, versions, statuses) for i in issues])
    sizes = {t.id: t.estimate for t in tix}
    return [{"name": f, **tempo([t for t in tix if t.field == f], sizes, cy["weeks"], now)} for f in org.FIELDS]


# ---- what is in the cycle ------------------------------------------------------------------------------------------
def in_cycle(issues, cy, prev, proposal, given):
    """The cycle's tickets in the order they are taken: as PRAXIS has them, and before refinement is applied as it will."""
    ranked = {t["id"]: (n, t) for n, t in enumerate((proposal or {}).get("tickets", []))}
    picks, refined, out = given.get("picks") or {}, bool(given.get("applied")) or not proposal, []
    for i in issues:
        key, status, on = tk.cf(i).get("Ticket"), i["status"]["name"], (i.get("fixed_version") or {}).get("name")
        if not key or "-clash-" in key or status in ASIDE:
            continue
        rank, t = ranked.get(key, (len(ranked), {}))
        pick, lane = picks.get(key) or {}, refinement.lane_of(i)
        carried = bool(prev) and (on == prev["name"] or t.get("version") == prev["name"])
        waits = status in refinement.OPEN_PLACES
        if refined or not waits or not t or on == (prev or {}).get("name"):
            here = on == cy["name"] or (not refined and carried)
        else:
            here = (pick.get("place") or t["place"]) == "cycle"
            if refinement.placed_elsewhere(i, cy) and pick.get("place") in (None, "later"):
                here = False
            lane = pick.get("lane") or t["lane"]
        if here:
            out.append({"id": key, "issue": i["id"], "project": tk.PROJECT_OF[key[0]], "title": refinement.strip_id(i["subject"]), "about": i.get("description") or "",
                        "lane": lane, "field": org.FIELD_OF.get(lane), "held": not waits, "own": tk.cf(i).get("Estimate") or None, "votes": {},
                        "order": (not carried, pick.get("place") != "cycle", rank, key)})
    return sorted(out, key=lambda t: t["order"])


def gather(cy, rm):
    """(the plan now, with the votes there are; the user's numbers; whether it went in already)"""
    prev = tk.frm_cycle(cy["n"] - 1)
    page = refinement.cycle_folder(cy) / "refinement.json"
    proposal = json.loads(page.read_text(encoding="utf-8")) if page.exists() else None
    given = tk.site(rm, tk.EUDAIMONIA, f"/api/refinement?cycle={cy['name']}") if proposal else {}
    kept = tk.site(rm, tk.EUDAIMONIA, f"/api/gameplan?cycle={cy['name']}")
    votes = {t["id"]: t["votes"] for t in (kept.get("plan") or {}).get("tickets", [])}
    issues = [i for p in tk.PROJECT_OF.values() for i in refinement.all_issues(rm, f"project_id={p}&status_id=open")]
    steps = [waysteps.row(i) for i in issues + waysteps.ended(rm, refinement)]
    its = once(in_cycle(issues, cy, prev, proposal, given), steps)
    for t in its:
        t["votes"] = dict(votes.get(t["id"], {}))
    lost = [t["id"] for t in its if not t["field"]]
    if lost:
        print(f"  no channel, so left as they are: {', '.join(lost)}")
    plan = {"cycle": cy["name"], "long": cy["long"], "dates": tk.frm_dates(cy), "start": cy["start"].isoformat(), "deadline": f"{cy['start'].isoformat()}T08:00",
            "refined": bool(given.get("applied")) or not proposal, "fields": fields_now(cy), "tickets": [t for t in its if t["field"]]}
    return plan, kept.get("picks") or {}, kept.get("applied")


def tell(plan, rm):
    keep = ("id", "title", "field", "lane", "held", "own", "votes", "in", "of")
    tk.site(rm, tk.EUDAIMONIA, "/api/gameplan", {**{k: v for k, v in plan.items() if k != "tickets"}, "tickets": [{k: t[k] for k in keep if k in t} for t in plan["tickets"]]})


# ---- the votes -----------------------------------------------------------------------------------------------------
def cards_said(text, ids):
    out = {}
    for line in text.splitlines():
        m = re.match(r"[\s*_\-•]*([TCEB]-\d+[a-z]?)[\s*_]*[:=–-][\s*_]*(\d+)\b(?!\s*[./,-]\s*\d)", line)
        if m and m.group(1) in ids and m.group(2) in CARDS:
            out.setdefault(m.group(1), m.group(2))
    return out


def batches(plan):
    """(lane, its tickets) still to ask, what waits first and every daemon of a Field on the same tickets in turn"""
    for held in (False, True):
        for field, lanes in org.FIELDS.items():
            its = [t for t in plan["tickets"] if t["field"] == field and t["held"] == held and not t["own"] and not t.get("in")]
            for n in range(0, len(its), AT_ONCE):
                for lane in lanes:
                    left = [t for t in its[n:n + AT_ONCE] if lane not in t["votes"]]
                    if left:
                        yield lane, left


def ask(plan, rm, until=None):
    """How many cards were picked. A daemon whose answer does not come is not asked again in this run."""
    daemons, silent, n = retro.Site().daemons(), set(), 0
    for lane, its in batches(plan):
        if until and time.time() > until:
            print("  no more time for votes")
            break
        if lane not in daemons or lane in silent:
            continue
        retro.go_on()
        about = "\n\n".join(f"{t['id']}: {t['title']}\n{' '.join(t['about'].split())[:900]}" for t in its)
        got = cards_said(retro.say(daemons[lane], HOW, about, tokens=160, side="work", dialect=False, ask="Pick your cards now."), {t["id"] for t in its})
        if not got:
            silent.add(lane)
        for t in its:
            if t["id"] in got:
                t["votes"][lane] = got[t["id"]]
        n += len(got)
        if got:
            tell(plan, rm)
    return n


def show(plan, picks):
    goes = ready(plan, picks)
    for f in plan["fields"]:
        its = [t for t in plan["tickets"] if t["field"] == f["name"]]
        held, n = sum(size(t, f, picks) for t in its if t["held"] and not t.get("in")), sum(t["id"] in goes for t in its)
        print(f"{f['name']:<12} TEMPO {f['tempo']} {f['by']} a week, room for {f['room']}: {held} in hand, {n} Ready, "
              f"{sum(not t['held'] for t in its) - n} stay in the Cycle Backlog; {sum(not estimate(t, picks) and not t.get('in') for t in its)} without an estimate")


def vote(cycle_name, write, today=None):
    today = today or datetime.date.today()
    cy = tk.frm_named(cycle_name) if cycle_name else next((c for c in tk.frm_cycles() if today < c["start"] <= today + OPENS), None)
    if not cy or cy["start"] < tk.frm_named(FIRST)["start"]:
        print(f"no cycle is planned now: the voting opens {OPENS.days} days before one, from {FIRST} on")
        return
    rm = tk.Redmine("ops")
    org.refresh()
    plan, picks, applied = gather(cy, rm)
    if applied:
        print(f"{cy['name']}'s estimates went into PRAXIS already ({applied})")
        return
    if write:
        tell(plan, rm)
        print(f"{cy['name']}: {ask(plan, rm)} cards picked")
    else:
        print(f"DRY RUN: {cy['name']}, {sum(1 for _ in batches(plan))} questions to ask")
    show(plan, picks)


# ---- the Monday ----------------------------------------------------------------------------------------------------
def changes(plan, picks):
    """(ticket, its estimate if that is new, whether it becomes Ready, the note) for each ticket something changes on"""
    all_ready = ready(plan, picks)
    for f in plan["fields"]:
        its = [t for t in plan["tickets"] if t["field"] == f["name"]]
        for t in its:
            e = None if t.get("in") else estimate(t, picks)
            new, goes = e if e and e != t["own"] else None, t["id"] in all_ready
            if not new and not goes:
                continue
            whose = "the user's" if t["id"] in picks else ", ".join(f"{l} {c}" for l, c in t["votes"].items())
            yield t, new, goes, (f"GAMEPLAN for {plan['cycle']}: " + (f"estimate {new} ({whose}). " if new else "")
                                 + (f"Ready for Development, for channel {t['lane']}." if goes else "In hand already." if t["held"]
                                    else f"Stays in the Cycle Backlog: {f['name']}'s TEMPO is full."))


def apply(cycle_name, write, today=None):
    cy = tk.frm_named(cycle_name)
    if cy["start"] < tk.frm_named(FIRST)["start"]:
        raise SystemExit(f"GAMEPLAN begins with {FIRST}: {cy['name']}'s picks are Ready as refinement left them")
    if write and (today or datetime.date.today()) < cy["start"]:
        raise SystemExit(f"{cy['name']} starts {cy['start']}: wait for the Monday")
    rm = tk.Redmine("ops")
    org.refresh()
    plan, picks, applied = gather(cy, rm)
    if write and applied:
        raise SystemExit(f"{cy['name']}'s estimates went into PRAXIS already ({applied}): nothing written")
    if write and not plan["refined"]:
        raise SystemExit(f"{cy['name']}'s refinement is not applied yet: refinement.py apply --cycle {cy['name']} --write first")
    if write and next(batches(plan), None):
        tell(plan, rm)
        ask(plan, rm, time.time() + LATE)
        plan, picks, applied = gather(cy, rm)   # the voting took a while
    st, lanes, projects = rm.statuses(), tk.lane_ids(rm), {p: rm.project(p) for p in tk.PROJECT_OF.values()}
    if write and any("Estimate" not in p["fields"] for p in projects.values()):
        raise SystemExit("PRAXIS's tickets have no Estimate field yet: its replica needs EUDAIMONIA's T-894 version")
    print(f"{'WRITING' if write else 'DRY RUN'}: GAMEPLAN, {cy['name']} ({cy['long']}, {tk.frm_dates(cy)})")
    show(plan, picks)
    todo = list(changes(plan, picks))
    if not write:
        for t, _, _, note in todo[:12]:
            print(f"    {t['id']}: {note}")
        if len(todo) > 12:
            print(f"    ... and {len(todo) - 12} more")
        return
    tell(plan, rm)
    for t, new, goes, note in todo:
        issue = {"notes": note}
        if new:
            issue["custom_fields"] = [{"id": projects[t["project"]]["fields"]["Estimate"], "value": new}]
        if goes:
            issue |= {"status_id": st["Ready for Development"], "assigned_to_id": lanes[t["lane"]]}
        rm.call("PUT", f"/issues/{t['issue']}.json", {"issue": issue})
    tk.site(rm, tk.EUDAIMONIA, "/api/gameplan", {"cycle": cy["name"], "applied": True})
    print(f"written: {len(todo)} ticket(s)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("vote", "apply"):
        x = sub.add_parser(name)
        x.add_argument("--cycle", required=name == "apply")
        x.add_argument("--write", action="store_true")
    if sys.argv[1:] in ([], ["--write"]):   # check_generators.py runs every tool so
        print(__doc__)
        return
    a = ap.parse_args()
    held = None
    if a.write:
        retro.KEPT.parent.mkdir(parents=True, exist_ok=True)
        held = open(retro.KEPT.parent / "gameplan.lock", "w")
        try:
            fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            raise SystemExit("GAMEPLAN is being held by another run")
    try:
        (vote if a.cmd == "vote" else apply)(a.cycle, a.write)
    except retro.Trouble as e:
        raise SystemExit(str(e))


if __name__ == "__main__":
    main()
