#!/usr/bin/env python3
"""T-838: the role briefs a daemon brings to a 1:1 or a PARALLAX (CEREMONIES, eudaimonia
docs/superpowers/specs/2026-12-13-ceremonies-design.md section 7, "What each brings"; its plan, step 3.1).

    python3 tools/brief.py engineer game           # the game lane's own work, as it brings it
    python3 tools/brief.py conductor Worlds        # a Field, as its Resolution Conductor brings it
    python3 tools/brief.py navigator               # every Field and the cycle, as the Navigator brings it
    python3 tools/brief.py engineer game --json    # the same, as data (tools/oneone.py and tools/parallax.py read this)

Read from the records only, never guessed and never a model's: the tickets (the nightly export, docs/tickets/
redmine-export.json, or --live), the commits each closed ticket names, the lanes' pull requests (gh, unless --offline),
the reviews each lane gave (T-652's **Approve** / **Changes needed** notes), and who is on shift (EUDAIMONIA's company
log, unless --offline). What a record does not hold is said to be missing, never filled in: THE SCORE's Quests and the
Initiatives are not kept anywhere yet, so the Navigator's brief says so.

  Engineer    its projects (tickets by project), in progress with when each is expected done (its cycle's end), what it
              finished lately, its load and whether it is on shift, its commits and PRs, the reviews it gave, and its notes
              on others' tickets about architecture or alignment.
  Conductor   its Field: who is on what, each lane's load and shift, the Field's blockers and its Cycle Backlog, and the
              current Initiative (none recorded yet).
  Both of these also carry their Field's CHARTER from THE COMMONS (d-Suite 6.3): the dials it holds, its spoken norms,
              rituals and words, read from EUDAIMONIA (unless --offline).
  Navigator   the cycle and Revolution and how far each Field is through the cycle's tickets, who is on what across the
              Fields, and THE SCORE (not kept yet).
"""
import argparse
import datetime
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import syncup as su  # noqa: E402  (FIELDS, the export, a ticket's lane and title)
import tickets as tk  # noqa: E402

RECENT = 14                                               # days of "lately"
SHOWN = 8                                                 # tickets listed of each kind; the rest are counted
ARCHITECTURE = re.compile(r"\b(architecture|architectural|design|layout|alignment|aligned|boundar(?:y|ies)|coupling|"
                          r"interface|contract|refactor|structure)\b", re.I)
OPEN = {"In progress", "Code Review", "Awaiting Feedback", "Ready for Development", "Re-Open", "Cycle Backlog"}


def utc(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


def row(i, due=None):
    key, title = su.title_of(i)
    out = {"id": key, "title": title, "status": i["status"]["name"], "project": i.get("project", {}).get("name", "")}
    v = (i.get("fixed_version") or {}).get("name")
    if v:
        out["cycle"] = v
        if due and v in due:
            out["expected"] = due[v]
    return out


def cycle_ends(versions):
    return {v["name"]: v["due_date"] for v in versions if v.get("due_date")}


def latest_liner(day=None, back=3):
    """T-855: the newest LINER NOTES (tools/resonance.py's liner.json), from this cycle or up to `back` before it"""
    import resonance as rs
    cy = tk.frm_cycle_on(day or datetime.date.today())
    for n in range(cy["n"], max(-1, cy["n"] - back - 1), -1) if cy else ():
        c = tk.frm_cycle(n)
        try:
            return json.loads((rs.folder(c) / "liner.json").read_text())
        except (OSError, ValueError):
            continue
    return None


def liner(route, notes=None):
    """T-855: the LINER NOTES lines routed to this brief ({part, text}); notes None reads the newest"""
    notes = latest_liner() if notes is None else notes
    return {"cycle": (notes or {}).get("cycle"),
            "lines": [{"part": l["part"], "text": l["text"]} for l in (notes or {}).get("lines", []) if route in l.get("routes", [])]}


def capped(rows):
    return {"shown": rows[:SHOWN], "more": max(0, len(rows) - SHOWN), "count": len(rows)}


def engineer(issues, lane, now, due=None, prs=None, on=None, notes=None):
    mine = [i for i in issues if su.lane_of(i) == lane]
    since = now - datetime.timedelta(days=RECENT)
    working = [row(i, due) for i in mine if i["status"]["name"] == "In progress"]
    waiting = [row(i, due) for i in mine if i["status"]["name"] in ("Code Review", "Awaiting Feedback")]
    cycle = [row(i, due) for i in mine if i["status"]["name"] in ("Cycle Backlog", "Ready for Development", "Re-Open")]
    finished = [row(i) for i in mine if i["status"]["name"] in tk.DONE and (utc(i.get("closed_on")) or now) >= since]
    commits = [c for i in mine if i["status"]["name"] in tk.DONE and (utc(i.get("closed_on")) or now) >= since
               for c in su.cf(i, "Commits").split()]
    projects = {}
    for r in working + waiting + cycle:
        projects[r["project"]] = projects.get(r["project"], 0) + 1
    reviews, architecture = [], []
    who = f"Lane {lane}"
    for i in issues:
        for j in i.get("journals", []):
            if j.get("user", {}).get("name") != who or (utc(j.get("created_on")) or now) < since:
                continue
            t = (j.get("notes") or "").strip()
            key = su.title_of(i)[0]
            m = re.match(r"\*\*(Approve|Changes needed)\*\*", t)
            if m:
                reviews.append({"id": key, "said": m.group(1)})
            elif su.lane_of(i) != lane and ARCHITECTURE.search(t) and not re.match(r"(the user|chris)\b", t, re.I):   # its own word, not one it passed on
                architecture.append({"id": key, "note": re.sub(r"\s+", " ", t)[:240]})
    return {"role": "engineer", "lane": lane, "on": on, "projects": projects,
            "working": capped(working), "waiting": capped(waiting), "cycle backlog": capped(cycle),
            "finished": capped(finished), "load": len(working) + len(waiting) + len(cycle),
            "commits": commits[:20], "prs": [p for p in (prs or []) if p.get("lane") == lane][:12],
            "reviews": reviews[:20], "architecture": architecture[:8], "resonance": liner(f"oneone:{lane}", notes)}


def conductor(issues, field, now, due=None, on=None, notes=None):
    lanes = su.FIELDS[field]
    out = []
    for lane in lanes:
        mine = [i for i in issues if su.lane_of(i) == lane]
        out.append({"lane": lane, "on": (on or {}).get(lane),
                    "working": capped([row(i, due) for i in mine if i["status"]["name"] == "In progress"]),
                    "load": sum(1 for i in mine if i["status"]["name"] in OPEN)})
    blocked = [{**row(i, due), "lane": su.lane_of(i), "on": su.cf(i, "Blocked on") or "an answer"}
               for i in issues if su.lane_of(i) in lanes and i["status"]["name"] not in tk.CLOSED
               and (su.cf(i, "Blocked on") or i["status"]["name"] == "Awaiting Feedback")]
    backlog = [{**row(i, due), "lane": su.lane_of(i)} for i in issues if su.lane_of(i) in lanes
               and i["status"]["name"] in ("Cycle Backlog", "Ready for Development", "Re-Open")]
    return {"role": "conductor", "field": field, "lanes": out, "blocked": capped(blocked), "cycle backlog": capped(backlog),
            "initiative": None, "initiative note": "No Initiative is recorded yet.", "resonance": liner(f"conductor:{field}", notes)}


def navigator(issues, now, cy=None, notes=None):
    fields = []
    for field, lanes in su.FIELDS.items():
        in_cycle = [i for i in issues if su.lane_of(i) in lanes and cy and (i.get("fixed_version") or {}).get("name") == cy["name"]]
        done = sum(1 for i in in_cycle if i["status"]["name"] in tk.DONE)
        fields.append({"field": field, "cycle tickets": len(in_cycle), "closed": done,
                       "who is on what": {lane: [su.title_of(i)[0] for i in issues if su.lane_of(i) == lane
                                                 and i["status"]["name"] == "In progress"][:SHOWN] for lane in lanes}})
    return {"role": "navigator", "cycle": cy and {"name": cy["name"], "long": cy["long"], "dates": tk.frm_dates(cy)},
            "revolution": cy and cy["revolution"], "fields": fields,
            "score": None, "score note": "THE SCORE (its Quests and Initiatives) is not kept anywhere yet.",
            "resonance": liner("navigator", notes)}


def words(b):
    """A brief as plain words, for a prompt or a person."""
    def list_(c, f=lambda r: f"{r['id']} {su.short(r['title'])}" + (f" (expected {r['expected']})" if r.get("expected") else "")):
        s = "; ".join(f(r) for r in c["shown"]) or "nothing"
        return s + (f"; and {c['more']} more" if c["more"] else "")
    on = lambda v: "" if v is None else (" (on shift now)" if v else " (off shift or away now)")
    extra = resonance_words(b.get("resonance"))
    return "\n".join([x for x in (_words(b, list_, on), extra, b.get("charter") or "") if x])


def resonance_words(r):
    """T-855: the LINER NOTES lines a brief carries, as words: a SOLO is kudos to say aloud; a TUNING line about one daemon
    is a question to ask, never a verdict"""
    if not r or not r.get("lines"):
        return ""
    how = {"IN RESONANCE": "In resonance", "SOLOS": "Kudos to say aloud", "TUNING": "To ask about, as a question, never a verdict",
           "OPEN NOTES": "Also noted"}
    return f"From the LINER NOTES of {r['cycle']}:\n" + "\n".join(f"  {how.get(l['part'], l['part'])}: {l['text']}" for l in r["lines"])


def _words(b, list_, on):
    if b["role"] == "engineer":
        return "\n".join([
            f"The {b['lane']} lane's own work{on(b['on'])}. Its load: {b['load']} open tickets"
            + (" (" + ", ".join(f"{n} in {p}" for p, n in sorted(b["projects"].items())) + ")" if b["projects"] else "") + ".",
            f"In progress: {list_(b['working'])}.", f"Waiting on review or an answer: {list_(b['waiting'])}.",
            f"Its cycle backlog: {list_(b['cycle backlog'])}.", f"Finished in the last {RECENT} days: {list_(b['finished'])}.",
            f"Commits: {', '.join(b['commits']) or 'none named'}.",
            f"Pull requests: {', '.join(p['url'] for p in b['prs']) or 'none open'}.",
            "Reviews it gave: " + (", ".join("%s %s" % (r["id"], r["said"]) for r in b["reviews"]) or "none") + ".",
            "Its notes on others' architecture or alignment: " + ("; ".join(f"{a['id']}: {a['note']}" for a in b["architecture"]) or "none") + "."])
    if b["role"] == "conductor":
        return "\n".join([f"The {b['field']} Field, as its Conductor sees it. {b['initiative note']}"]
                         + [f"The {l['lane']} lane{on(l['on'])}, {l['load']} open: {list_(l['working'])}." for l in b["lanes"]]
                         + ["Blocked: " + list_(b["blocked"], lambda r: "%s (%s) on %s" % (r["id"], r["lane"], r["on"])) + ".",
                            f"The Field's cycle backlog: {list_(b['cycle backlog'])}."])
    c = b["cycle"]
    return "\n".join([f"{c['long']}, {c['dates']}." if c else "No cycle now.", b["score note"]]
                     + [f"{f['field']}: {f['closed']} of {f['cycle tickets']} of the cycle's tickets closed. On what: "
                        + "; ".join(f"{l} {', '.join(ids) or 'nothing'}" for l, ids in f["who is on what"].items()) + "."
                        for f in b["fields"]])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("role", choices=("engineer", "conductor", "navigator"))
    ap.add_argument("who", nargs="?", help="the channel (engineer) or the Field (conductor)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--live", action="store_true", help="read PRAXIS, not the nightly export")
    ap.add_argument("--offline", action="store_true", help="ask neither gh nor EUDAIMONIA")
    ap.add_argument("--export", type=Path, default=su.EXPORT, help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    if not a.offline:
        su.org.refresh()
    now = datetime.datetime.now(datetime.timezone.utc)
    data = json.loads(Path(a.export).read_text())
    issues = su.load_live() if a.live else [i for p in data["projects"].values() for i in p["issues"]]
    due = cycle_ends([v for p in data["projects"].values() for v in p.get("versions", [])])
    on, prs = None, None
    if not a.offline:
        try:
            rm = tk.Redmine("ops")
            on = {l: v.get("on") for l, v in tk.site(rm, tk.EUDAIMONIA, "/api/company/available", timeout=10).get("lanes", {}).items()}
        except (SystemExit, OSError, AttributeError):
            on = None
        try:
            import metronome
            prs = metronome.lane_prs("open")
        except (SystemExit, OSError, ImportError):
            prs = None
    if a.role == "engineer":
        lanes = [l for ls in su.FIELDS.values() for l in ls]
        if a.who not in lanes:
            raise SystemExit(f"brief engineer: which channel? {', '.join(lanes)}")
        b = engineer(issues, a.who, now, due, prs, (on or {}).get(a.who))
    elif a.role == "conductor":
        b = conductor(issues, su.field_of(a.who), now, due, on)
    else:
        b = navigator(issues, now, tk.frm_cycle_on(now.date()))
    if not a.offline and a.role in ("engineer", "conductor"):   # d-Suite 6.3: its Field's CHARTER, the Field's dials and norms
        import commons
        b["charter"] = commons.field_charter("ops", commons.lane_field(a.who) if a.role == "engineer" else b["field"])
    print(json.dumps(b, indent=1, ensure_ascii=False) if a.json else words(b))
    return 0


if __name__ == "__main__":
    sys.exit(main())
