#!/usr/bin/env python3
"""refinement.py -- FRM refinement: what goes into the next cycle, and into the Revolution (T-651; FRM/README.md).

The user, 2026-11-25: before each cycle the ops lane proposes, ranked by priority and then age, what goes into the
Cycle Backlog and the Revolution Backlog; the user ticks it on a page; with no answer by the cycle's Monday, the top of
the list goes in. Unfinished tickets of the cycle before carry into the new one.

    python3 tools/refinement.py propose --cycle R1C2F          # the proposal -> FRM/R1C2F Forward/refinement.json
    python3 tools/refinement.py apply --cycle R1C2F [--write]   # the user's picks into PRAXIS; dry run without --write

THE PAGE is FRM REFINEMENT on EUDAIMONIA (/refinement, E-129): it reads the proposal from this checkout once it is on
main, and keeps the user's picks. APPLY reads them there as the ops lane, and stops if it can't: a page that can't be read
is never taken for one left unanswered. After writing it tells the page, which then takes no more. `--picks P.json` gives
them from a file instead: {"done": bool, "picks": {"T-640": {"place": "cycle", "lane": "ops"}, ...}}. A ticket with no
pick keeps the proposal.

EACH BAND HAS ITS OWN REFINEMENT (E-130): the proposal says the bands with a lane in them and their lanes, as EUDAIMONIA has
the org that day, and the page shows one for each. Without them (the org could not be read) it is one whole.

THE PROPOSAL, per lane: its pace is what it closed since the cut-over to Redmine (PACE_FROM), per week. Half of that
pace comes into the cycle as new tickets (at least 1, at most CYCLE_MOST); the other half is left for what the lane
already has in progress. The same number again is proposed for the Revolution, chosen the way its Horizon cycle would
choose; the rest waits. A ticket with no lane gets a suggested one from its words, shown as suggested.

THE RANKING reads the marks a ticket already carries (its State and description), then its age. A FORWARD cycle takes
the user's PRIORITY marks first, then what is DECIDED, then the rest; work that is BUILT and waits for a check is
saved for the HORIZON, which takes it first, with bugs. Last in both: tickets that wait on the user, and BROAD ones
(a short name with no task in it, like "The Pi Zero device": an area, not a job). Within a mark, oldest first:
the date in its From field or the start of its description (most tickets moved from the TODO files on 2026-11-17, so
Redmine's own created date says nothing about them), then its number. Redmine's priority comes before all of it, and
inside a Revolution what the user put in its Revolution Backlog at the last refinement comes before that.

A pick of this cycle becomes Ready for Development; from R2C2F on it waits in the Cycle Backlog, where GAMEPLAN estimates it
and makes Ready what fits its Field's TEMPO (tools/gameplan.py, T-894: run its apply after this one).

APPLY leaves alone any ticket that moved on after the proposal was made (closed, claimed, asked, refined by hand).
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import org  # noqa: E402
import tickets as tk  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PACE_FROM = datetime.date(2026, 11, 18)   # the day after the cut-over's mass closes (T-581)
CYCLE_MOST = 6                            # a lane's new tickets, for each of the cycle's weeks
# FRM/statuses.json (T-757): the backlogs refinement sorts, and the statuses that carry over from the cycle before
OPEN_PLACES = tuple(s["name"] for s in reversed(tk.STATUSES) if s.get("refine") == "place")
CARRIED = tuple(s["name"] for s in tk.STATUSES if s.get("refine") == "carry")
PRIORITY = {"Urgent": 0, "High": 1, "Normal": 2, "Low": 3}
PLANNED_FROM = "R2C2F"                    # T-894: from here a cycle's picks wait in the Cycle Backlog for GAMEPLAN
DATE = re.compile(r"20\d\d-\d\d-\d\d")

# A lane suggested from a ticket's words, for tickets the migration left without one. First match wins, in order;
# the project's own lane when nothing matches. Only a suggestion: the page shows it as one.
SUGGEST = {
    "companion": [
        ("body", r"\bPiDog\b|\bEMBODIED\b"),
        ("esp32", r"T-Watch|\bwatch\b|ESP32|\bBOX-3\b|AMOLED|Kode ?Dot|StickC|\bM5\b|\bCYD\b|\bLVGL\b|firmware/esp32|"
                  r"\bCardputer\b(?! ?Zero)|\bTab5\b|LODESTONE|\bAtom\b|\b[Hh]andhelds?\b|\b[Ff]irmware\b|\b[Bb]oards?\b"),
        ("pi-zero", r"Pi Zero|\bZero\b|Raspberry|\bPi ?5\b|uConsole|Hackberry|Cardputer ?Zero|LLM630|\bKit\b|"
                    r"GamePi|firmware/pi|\bLinux board"),
        ("hub", r"\bhub\b|\bserver\b|THE MESH|\bMESH\b|HOARD|ENGINE ROOM|COMMONS|\bTiiny\b|LiteLLM|\bn8n\b|"
                r"\bVAULT\b|\bbackup|\bseer\b|Cloudflare|tailnet|Tailscale|daemons-hearth|daemons-server"),
        ("docs", r"\bmanual\b|\bwiki\b|README|MICRO-START|QUICK-START|HARDWARE\.md|\bbook audio\b"),
        ("app", r"."),
    ],
    "daemons": [
        ("audio", r"\bmusic\b|\bsong|\bsound|\bcry\b|\bcries\b|\bSE_|\bvoice|\baudio|\bmidi\b|instrument|\bchord"),
        ("art", r"\bsprite|\bdraw|\bredraw|\bart\b|\bpalette|\btiles?\b|\bicon|\bportrait|\bpicture"),
        ("story", r"dialogue|\bstory\b|\bNPC|\bfable|\bparable|\bINDEX entr|\bwriting\b|\bverses?\b"),
        ("ops", r"tools/|\brelease|\bRedmine|\bmacOS|\bbackup|Tailscale|Docker|roverbyteseer|\bdisk\b|\bsync\b|"
                r"\bGitHub|\bCI\b|\bpush routine"),
        ("docs", r"\bmanual\b|\bwiki\b|README|\bPDF\b"),
        ("game", r"."),
    ],
    "eudaimonia": [("playground", r".")],
    "embodied": [("body", r".")],
}


def all_issues(rm, query):
    out, offset = [], 0
    while True:
        page = rm.call("GET", f"/issues.json?{query}&limit=100&offset={offset}")
        out += page["issues"]
        offset += 100
        if offset >= page["total_count"]:
            return out


def lane_of(issue):
    name = (issue.get("assigned_to") or {}).get("name", "")
    return name[5:] if name.startswith("Lane ") else None


def suggest(issue, project):
    c = tk.cf(issue)
    words = " ".join([issue["subject"], c.get("Where") or "", c.get("See") or ""])
    for lane, pattern in SUGGEST[project]:
        if re.search(pattern, words, re.I if lane not in ("esp32", "pi-zero") else 0):
            return lane
    return None


FORWARD = {"priority": 0, "decided": 1, "plain": 2, "built": 3, "bug": 2, "user": 4, "broad": 5}
HORIZON = {"built": 0, "bug": 0, "priority": 1, "decided": 2, "plain": 3, "user": 4, "broad": 5}


HELD = re.compile(r"the user's call|waits? on the user|waiting on the user|for the user to |asks? the user", re.I)


def marks(issue):
    """What the ticket's own words say about it: the user's PRIORITY, DECIDED, BUILT (and waiting for a check), a Bug,
    waiting on the user, or BROAD."""
    c = tk.cf(issue)
    text = " ".join([c.get("State") or "", (issue.get("description") or "")[:1500]])
    title = strip_id(issue["subject"])
    found = set()
    if re.search(r"\bPRIORITY\b", text):
        found.add("priority")
    if re.search(r"\bDECIDED\b|\bdecided\b", text):
        found.add("decided")
    if re.search(r"\bBUILT\b|\bbuilt, to check|FIRST PIECE BUILT", text):
        found.add("built")
    if (issue.get("tracker") or {}).get("name") == "Bug":
        found.add("bug")
    if HELD.search(text):
        found.add("user")
    if tk.held_for_refinement(issue):
        found.add("hermes")
    if ":" not in title and len(title.split()) <= 5:
        found.add("broad")
    return sorted(found)


def mark_rank(found, order):
    if "priority" in found:
        return order["priority"]
    for worst in ("broad", "user"):
        if worst in found:
            return order[worst]
    return min((order[m] for m in found if m in order), default=order["plain"])


def age(issue):
    """The day the ticket was asked for: its From field, else the first date in its description, else Redmine's."""
    c = tk.cf(issue)
    m = DATE.search(c.get("From") or "") or DATE.search((issue.get("description") or "")[:400])
    return m.group(0) if m else issue["created_on"][:10]


def cycle_folder(cy):
    return tk.frm_folder(cy, ROOT)


def propose(cycle_name, out=None, today=None):
    cy = tk.frm_named(cycle_name)
    today = today or datetime.date.today()
    prev = tk.frm_cycle(cy["n"] - 1) if cy["n"] > 0 else None
    rm = tk.Redmine("ops")
    if org.refresh() == "first":
        print("EUDAIMONIA's org could not be read: one proposal, not one a band")
    st = rm.statuses()
    weeks = max((today - PACE_FROM).days, 7) / 7

    closed = all_issues(rm, f"status_id=closed&closed_on=%3E%3D{PACE_FROM.isoformat()}")
    pace = {}
    for i in closed:
        lane = lane_of(i)
        if lane and i["status"]["name"] in tk.DONE:
            pace[lane] = pace.get(lane, 0) + 1

    working = [i for name in CARRIED
               if name in st for i in all_issues(rm, f"status_id={st[name]}")]
    carry = {}
    for i in working:
        if prev and (i.get("fixed_version") or {}).get("name") == prev["name"]:
            carry.setdefault(lane_of(i) or "(none)", []).append(
                {"id": tk.cf(i).get("Ticket"), "title": strip_id(i["subject"]), "status": i["status"]["name"]})

    candidates = [i for name in OPEN_PLACES if name in st for i in all_issues(rm, f"status_id={st[name]}")]
    ticket_list = []
    for i in candidates:
        c = tk.cf(i)
        key = c.get("Ticket")
        if not key or "-clash-" in key:
            continue
        project = tk.PROJECT_OF[key[0]]
        lane = lane_of(i)
        blocked = any((c.get(n) or "") not in ("", tk.EMPTY) for n in ("Blocked on", "Why not yet"))
        ticket_list.append({
            "id": key, "issue": i["id"], "project": project, "title": strip_id(i["subject"]),
            "lane": lane or suggest(i, project), "suggested": lane is None, "from": age(i),
            "status": i["status"]["name"], "priority": i["priority"]["name"], "blocked": blocked or tk.held_for_refinement(i),   # T-719: never in by default, only by the user's pick
            "version": (i.get("fixed_version") or {}).get("name"), "marks": marks(i),
        })
    number = lambda t: int(re.sub(r"\D", "", t["id"]) or 0)
    kind = HORIZON if cy["name"].endswith("H") else FORWARD
    # Inside a Revolution, what the user put in its Revolution Backlog at the last refinement comes first; at a new
    # Revolution's first cycle the old one's leftovers are ranked like everything else.
    mid = cy["place"] > 1
    picked = lambda t: not (mid and t["status"] == "Revolution Backlog")
    by = lambda order: (lambda t: (t["blocked"], picked(t), PRIORITY.get(t["priority"], 2),
                                   mark_rank(t["marks"], order), t["from"], t["project"], number(t)))
    ticket_list.sort(key=by(kind))

    lanes = sorted({t["lane"] for t in ticket_list} | set(pace) | {k for k in carry if k != "(none)"})
    summary = []
    for lane in lanes:
        per_week = pace.get(lane, 0) / weeks
        n_cycle = max(1, min(CYCLE_MOST * cy["weeks"], round(per_week / 2 * cy["weeks"])))
        its = [t for t in ticket_list if t["lane"] == lane]
        ready = [t for t in its if not t["blocked"]]
        for t in its:
            t["place"] = "later"
        for rank, t in enumerate(ready, 1):     # the cycle, by its own kind of ranking
            t["rank"] = rank
            if rank <= n_cycle:
                t["place"] = "cycle"
        # the Revolution: what its next cycle would take, ranked its way (a Forward cycle's next is often the Horizon)
        nxt = tk.frm_cycle(cy["n"] + 1)
        if nxt["revolution"] == cy["revolution"]:
            for t in sorted([t for t in ready if t["place"] == "later"],
                            key=by(HORIZON if nxt["name"].endswith("H") else FORWARD))[:n_cycle]:
                t["place"] = "revolution"
        summary.append({"lane": lane, "pace": round(per_week, 1), "closedSince": pace.get(lane, 0),
                        "cycle": sum(t["place"] == "cycle" for t in its),
                        "revolution": sum(t["place"] == "revolution" for t in its),
                        "backlog": len(its), "carry": carry.get(lane, [])})

    doc = {
        "cycle": cy["name"], "long": cy["long"], "dates": tk.frm_dates(cy), "start": cy["start"].isoformat(),
        "end": cy["end"].isoformat(), "previous": prev["name"] if prev else None,
        "revolution": cy["name"].split("C")[0],
        "made": datetime.datetime.now().astimezone().isoformat(timespec="minutes"),
        "deadline": f"{cy['start'].isoformat()}T08:00",
        "paceFrom": PACE_FROM.isoformat(), "weeks": round(weeks, 2), "cycleMost": CYCLE_MOST * cy["weeks"], "cycleWeeks": cy["weeks"],
        "redmine": rm.url, "bands": [dict(b) for b in org.BANDS], "lanes": summary, "tickets": ticket_list,
        "unlaned": sum(t["suggested"] for t in ticket_list),
    }
    path = Path(out) if out else cycle_folder(cy) / "refinement.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    head = json.dumps({k: v for k, v in doc.items() if k != "tickets"}, ensure_ascii=False, indent=1)
    assert head.endswith("\n}")
    path.write_text(head[:-2] + ',\n "tickets": [\n' + ",\n".join(" " + json.dumps(t, ensure_ascii=False)
                                                                  for t in doc["tickets"]) + "\n ]\n}\n", encoding="utf-8")
    print(f"{cy['name']} ({cy['long']}, {tk.frm_dates(cy)}): {len(ticket_list)} tickets to refine, "
          f"{doc['unlaned']} with a suggested channel; pace since {PACE_FROM} over {weeks:.1f} weeks")
    for b in doc["bands"]:
        its = [t for t in ticket_list if t["lane"] in b["lanes"]]
        print(f"{b['name'].upper()} REFINEMENT: {len(its)} tickets, {sum(t['place'] == 'cycle' for t in its)} proposed for the cycle")
    print(f"{'lane':<12}{'pace/wk':>8}{'cycle':>7}{'revol.':>7}{'backlog':>8}{'carries':>8}")
    for s in summary:
        print(f"{s['lane']:<12}{s['pace']:>8}{s['cycle']:>7}{s['revolution']:>7}{s['backlog']:>8}{len(s['carry']):>8}")
    print(f"  -> {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path}")
    return doc


def strip_id(subject):
    return re.sub(r"^[TCEB]-\d+[a-z]?\s+", "", subject)


def is_cycle(version):
    return bool(re.fullmatch(r"R\d+(C\d+[FH]|L)", version or ""))


def placed_elsewhere(issue, cy):
    """True where the user put a ticket on another cycle to come, or in another Revolution's backlog (THE ALMANAC, E-134)."""
    rev = lambda name: (re.match(r"R\d+", name or "") or [""])[0]
    try:
        later = tk.frm_named((issue.get("fixed_version") or {}).get("name"))
    except SystemExit:   # no version, or one that is no cycle
        later = None
    said = tk.cf(issue).get("Revolution") or ""
    return bool(later and later["start"] > cy["start"]) or bool(said and said != rev(cy["name"]))


def apply(cycle_name, picks_path, write, early=False):
    """The user's picks (a ticket with no pick keeps the proposal) into Redmine, and the cycle before carried over.

    The proposal is a week old by the Monday: a ticket that moved on since (closed, claimed, asked, refined by hand)
    is left as it is, so refinement never reopens a closed ticket or takes one back from the lane working on it."""
    cy = tk.frm_named(cycle_name)
    if write and datetime.date.today() < cy["start"] and not early:
        raise SystemExit(f"{cy['name']} starts {cy['start']}: applying now would carry {cycle_name}'s predecessor while it "
                         f"is still running. Wait for the Monday, or pass --early if the user asked for it.")
    prev = tk.frm_cycle(cy["n"] - 1) if cy["n"] > 0 else None
    proposal = json.loads((cycle_folder(cy) / "refinement.json").read_text(encoding="utf-8"))
    rm = tk.Redmine("ops")
    given = json.loads(Path(picks_path).read_text(encoding="utf-8")) if picks_path else \
        tk.site(rm, tk.EUDAIMONIA, f"/api/refinement?cycle={cy['name']}")
    if write and given.get("applied"):
        raise SystemExit(f"{cy['name']}'s picks went into PRAXIS already ({given['applied']}): nothing written.")
    picks = given["picks"]
    st, lanes = rm.statuses(), tk.lane_ids(rm)
    for want in ("Ready for Development",) + OPEN_PLACES:
        if want not in st:
            raise SystemExit(f"PRAXIS has no status {want!r} (FRM/statuses.json)")
    versions = {p: rm.versions(p) for p in tk.PROJECT_OF.values()}
    missing = [p for p, v in versions.items() if cy["name"] not in v]
    if missing:
        raise SystemExit(f"no version {cy['name']} in {', '.join(missing)}: tickets.py cycle --lane ops --make")
    stamp = f"{cy['name']} ({cy['long']}, {tk.frm_dates(cy)})"
    planned = cy["start"] >= tk.frm_named(PLANNED_FROM)["start"]
    plan, counts, carried, moved = [], {}, set(), []

    if prev:   # the cycle before: what is unfinished carries into this one
        for project in tk.PROJECT_OF.values():
            vid = versions[project].get(prev["name"])
            if not vid:
                continue
            for i in all_issues(rm, f"project_id={project}&fixed_version_id={vid}&status_id=open"):
                key = tk.cf(i).get("Ticket")
                plan.append((key, i["id"], {"fixed_version_id": versions[project][cy["name"]]},
                             f"Carried from {prev['name']} into {stamp}: unfinished at the cycle's end."))
                counts["carried"] = counts.get("carried", 0) + 1
                carried.add(i["id"])

    at, elsewhere = {}, set()
    fields = {p: rm.project(p)["fields"] for p in tk.PROJECT_OF.values()}
    now = {}   # each open ticket's status today; a proposed ticket missing from it was closed since
    for project in sorted({t["project"] for t in proposal["tickets"]}):
        for i in all_issues(rm, f"project_id={project}&status_id=open"):
            now[i["id"]] = i["status"]["name"]
            at[i["id"]] = (i.get("fixed_version") or {}).get("name") or ""
            if placed_elsewhere(i, cy):
                elsewhere.add(i["id"])

    for t in proposal["tickets"]:
        if t["issue"] in carried:
            continue   # the cycle before's own unfinished work: carried above, and that wins
        status = now.get(t["issue"])
        pick = picks.get(t["id"]) or {}
        # a pick of this cycle or Revolution is the user's own; "later" and no pick leave what they placed further on
        if status not in OPEN_PLACES or (t["issue"] in elsewhere and pick.get("place") in (None, "later")):
            counts["moved on"] = counts.get("moved on", 0) + 1
            moved.append(f"{t['id']} ({status or 'closed'})")
            continue
        place, lane = pick.get("place") or t["place"], pick.get("lane") or t["lane"]
        whose = "the user's pick" if pick.get("place") else "the proposal, unanswered"
        lane_id = lanes.get(lane)
        if place == "cycle":
            issue = {"status_id": st["Ready for Development" if lane_id and not planned else "Cycle Backlog"],
                     "fixed_version_id": versions[t["project"]][cy["name"]]}
            note = f"Refined into {stamp} ({whose})" + (f", for lane {lane}." if lane_id else ".")
        elif place == "revolution":
            issue = {"status_id": st["Revolution Backlog"]}
            if is_cycle(at.get(t["issue"])):
                issue["fixed_version_id"] = ""
            note = f"Refined into the Revolution Backlog of {proposal['revolution']} ({whose})" + \
                   (f", for lane {lane}." if lane_id else ".")
        else:
            if status == "Backlog" and not pick.get("lane") and not is_cycle(at.get(t["issue"])):
                counts["later"] = counts.get("later", 0) + 1
                continue   # stays where it is
            issue = {"status_id": st["Backlog"]}
            if is_cycle(at.get(t["issue"])):
                issue["fixed_version_id"] = ""
            note = f"Back to the Backlog at refinement for {cy['name']} ({whose})."
        field = fields[t["project"]].get("Revolution")   # E-134; none before PRAXIS has it
        if field:
            issue["custom_fields"] = [{"id": field, "value": proposal["revolution"] if place == "revolution" else ""}]
        if lane_id:
            issue["assigned_to_id"] = lane_id
        plan.append((t["id"], t["issue"], issue, note))
        counts[place] = counts.get(place, 0) + 1

    print(f"{'WRITING' if write else 'DRY RUN'}: {stamp}; picks given for {len(picks)} ticket(s)"
          f"{', marked done' if given.get('done') else ''}")
    for k in ("carried", "cycle", "revolution", "later", "moved on"):
        print(f"  {k:<11}{counts.get(k, 0):>5}")
    if moved:
        print(f"  moved on since the proposal, left as they are: {', '.join(moved[:20])}"
              + (f" and {len(moved) - 20} more" if len(moved) > 20 else ""))
    if not write:
        for key, _, issue, note in plan[:12]:
            print(f"    {key}: {note}")
        if len(plan) > 12:
            print(f"    ... and {len(plan) - 12} more")
        return
    for key, issue_id, issue, note in plan:
        rm.call("PUT", f"/issues/{issue_id}.json", {"issue": {**issue, "notes": note}})
    print(f"written: {len(plan)} ticket(s)")
    if not picks_path:
        tk.site(rm, tk.EUDAIMONIA, "/api/refinement", {"cycle": cy["name"], "applied": True})


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("propose", help="rank the backlog and propose the next cycle and the Revolution")
    p.add_argument("--cycle", required=True, help="the cycle being refined: R1C2F, R1C3H, R2C1F ...")
    p.add_argument("--out", help="where to write the proposal (default FRM/<cycle folder>/refinement.json)")
    a = sub.add_parser("apply", help="the user's picks into PRAXIS (dry run without --write)")
    a.add_argument("--cycle", required=True)
    a.add_argument("--picks", help='from a file, not from EUDAIMONIA: {"done": bool, "picks": {"T-640": {"place": "cycle", "lane": "ops"}}}')
    a.add_argument("--write", action="store_true")
    a.add_argument("--early", action="store_true", help="apply before the cycle's Monday (only if the user asked)")
    # check_generators.py runs every tool bare and with --write: both only print what this tool does.
    argv = sys.argv[1:]
    if argv in ([], ["--write"]):
        print(__doc__)
        return
    args = ap.parse_args(argv)
    if args.cmd == "propose":
        propose(args.cycle, args.out)
    elif args.cmd == "apply":
        apply(args.cycle, args.picks, args.write, args.early)


if __name__ == "__main__":
    main()
