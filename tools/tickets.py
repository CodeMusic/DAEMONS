#!/usr/bin/env python3
"""tickets.py -- the tickets, which PRAXIS keeps, and the TODO files that mirror them (T-581).

PRAXIS has kept the tickets since 2026-12-16 (E-11) and answers as Redmine did, at its address and with its keys, so the
names below that say Redmine (the class, ~/.redmine.env, --from-redmine, redmine-export.json) all mean PRAXIS now.

The plan (the user, 2026-11-17, by multiple choice): Redmine on roverbyteseer holds the tickets of docs/TODO.md (T-)
and the companion's TODO.md (C-); the ids stay T-/C- for good, in a Ticket field; both TODO files become a mirror
generated from Redmine, so a fresh clone or a cloud session can still read them. A third project since 2026-11-20:
daemons-eudaimonia's TODO.md (E-, Redmine's `eudaimonia`, C-411's point 1; the prefix the user's, by multiple choice).
A fourth since 2026-11-25: daemons-embodied's TODO.md (B- for BODIES, Redmine's `embodied`, worked as the lane `body`;
T-617's question 8, the user's by multiple choice). A project whose repository is not linked in beside this one (a
worktree, a fresh clone) is left out of what the files are read for, with a line saying so.

This first slice touches nothing on the network. It parses both files into the payload Redmine would be sent --
subject, description, status, custom fields -- and proves the cut-over loses nothing: the files are rebuilt from that
payload alone (plus the frame, the prose around the tables) and compared byte for byte with the originals.

    python3 tools/tickets.py migrate --dry-run              # counts, irregular rows, and the round trip (also: bare)
    python3 tools/tickets.py migrate --dry-run --json OUT   # also write the payload
    python3 tools/tickets.py mirror --from OUT [--write]    # rebuild the TODO files from a payload
    python3 tools/tickets.py sync [--write]                 # files -> Redmine until the cut-over (never deletes)
    python3 tools/tickets.py mirror --from-redmine [--write] # Redmine -> files; refuses if any ticket would be lost
    python3 tools/tickets.py export [--out FILE]            # every ticket with its history, for git (docs/tickets/)
    python3 tools/tickets.py show T-581 [--lane game]       # one ticket
    python3 tools/tickets.py mine --lane game               # a lane's open tickets
    python3 tools/tickets.py assign T-581 --to ops          # give a ticket to a lane (--priority High, with or without)
    python3 tools/tickets.py claim T-581 --lane ops --branch main      # after the cut-over only
    python3 tools/tickets.py close T-581 --lane ops --commit DAEMONS@6ff940f9   # after the cut-over only
    python3 tools/tickets.py ask T-581 --lane ops --question "Which?" --choice "One" --choice "Two"   # to the user
    python3 tools/tickets.py ask T-581 --lane ops --to audio --question "Which key?"   # to a lane's agent (T-653)
    python3 tools/tickets.py asked --lane audio             # the questions waiting on a lane, and those it asked
    python3 tools/tickets.py answer T-581 --lane audio --text "D minor"   # back to In progress once none waits
    python3 tools/tickets.py answer T-581 --lane ops --user --how choice --choice "Two"   # T-902: the user's, given here
    python3 tools/tickets.py review T-581 --lane ops --commit DAEMONS@973a33ea   # Code Review by two lanes (T-652)
    python3 tools/tickets.py latent [--write]               # T-850: the site's LATENT calls onto the FRM calendar
    python3 tools/tickets.py whoknows T-581 --lane ops      # T-844: which lanes worked here lately (no model)
    python3 tools/tickets.py recall --lane hub --for T-581  # T-845: a consulted lane's own similar past work
    python3 tools/tickets.py consult T-581 --lane ops --to hub --topic "..." --question "..." --think "..."   # T-846
    python3 tools/tickets.py consult T-581 --lane ops --to hub --settle "..."   # round 2 and 3 drop --topic
    python3 tools/tickets.py answer T-581 --lane hub --from C-301 DAEMONS@abc1234 --text "1. ..."   # a consult's reply
    python3 tools/tickets.py cycle                          # FRM (T-647): the cycle now, its dates and tickets
    python3 tools/tickets.py cycle --lane ops --make        # this Revolution's cycles as versions, in every project
    python3 tools/tickets.py cycle --lane ops --add T-640 C-516   # tickets into this cycle (--name R1C2F for another)
    python3 tools/tickets.py dmail --lane game              # T-776: the letters waiting on a lane, and those it wrote
    python3 tools/tickets.py dmail --lane game --kind request --subject "..." --body "..."   # up the chain (--to LANE)
    python3 tools/tickets.py dmail --lane game --reply 4 --body "..."   # (or --forward 4, or --fold 4 5); --body - is stdin
    python3 tools/tickets.py rung --lane game               # what it may do; rung open-tickets --why "..." asks for one
    python3 tools/tickets.py selfreview | oneone --with LANE | feat --title "..."   # each --lane L --words "..."

Redmine's address and key come from ~/.redmine.env (0600, outside every repo); the key is never printed. The Redmine
side is set up by tools/redmine_setup_tickets.rb (statuses, trackers, priorities, fields, projects, membership).

Read-only by default, like every tool here; `mirror --write` is the only write, and it writes only the two TODO files.
Stdlib only.
"""
import argparse
import os
import difflib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = {
    "daemons": ROOT / "docs/TODO.md",
    "companion": (ROOT / "companion").resolve() / "TODO.md",
    "eudaimonia": (ROOT / "eudaimonia").resolve() / "TODO.md",   # ~/Projects/daemons-eudaimonia, one table like the companion's
    "embodied": (ROOT / "embodied").resolve() / "TODO.md",       # ~/Projects/daemons-embodied (2026-11-25), one table too
}
PREFIX = {"daemons": "T", "companion": "C", "eudaimonia": "E", "embodied": "B"}

ROW = re.compile(r"^\| (?P<id>(~~)?\*\*(?P<p>[TCEB])-(?P<n>\d+)(?P<sfx>[a-z]?)\*\*(~~)?) \| ")
SEP = re.compile(r"^\|(\s*-+\s*\|)+\s*$")
SHA = re.compile(r"(?<![0-9A-Za-z/#=-])([0-9a-f]{7,12})(?![0-9A-Za-z])")
REPO_WORD = re.compile(r"\b(engineGba|engine|companion|eudaimonia|playground|embodied|engineAi)\b[^|()]{0,12}$")   # playground: eudaimonia's first name (C-438)
PLACEHOLDER = "@@tickets {}@@"
TICKET_TABLES = ("what", "ticket")  # the first column a table of tickets is headed by

# a section heading -> the ticket's status in Redmine (struck through is Closed wherever it stands)
STATUS = [("Ready", "Ready"), ("Blocked", "Blocked"), ("Wants a decision", "Needs decision"),
          ("Deferred", "Deferred"), ("Closed", "Closed")]
# T-650 (FRM/README.md, "A ticket's way"): Backlog -> Revolution Backlog -> Cycle Backlog -> Ready for Development ->
# In progress -> (Code Review) -> Done, and Awaiting Feedback for a question. Ready, Needs decision, Closed and Superseded
# are older names.
# The list itself is FRM/statuses.json (T-757), in the order a lane works them.
STATUSES = json.loads((ROOT / "FRM" / "statuses.json").read_text(encoding="utf-8"))["statuses"]


def grouped(*groups):
    return tuple(s["name"] for s in STATUSES if s["group"] in groups)


QUEUED, CLOSED, WAITING = grouped("queued"), grouped("closed"), grouped("waiting")
# T-893: finished (Done, once Closed); the other closed ones are set aside for good (Duplicate, Cancelled, once Superseded)
DONE = tuple(s["name"] for s in STATUSES if s["group"] == "closed" and s["phase"] == "done")
TESTING = {"none": "Does not require testing", "progress": "Testing in progress", "tested": "Tested", "unsaid": ""}
WORK_ORDER = [s["name"] for s in STATUSES if s["group"] != "closed"]


def status_of(statuses, new, old):
    return statuses[new] if new in statuses else statuses[old]


def ticket_key(p, n, sfx):
    return f"{p}-{int(n)}{sfx}"


def canonical_id_cell(key, struck):
    return f"~~**{key}**~~" if struck else f"**{key}**"


def subject_of(cell, key):
    m = re.search(r"\*\*(.+?)\*\*", cell.replace("~~", ""))
    text = m.group(1) if m else cell
    text = re.sub(r"[*_`]", "", text).strip()
    text = re.sub(r"\s+", " ", text)
    s = f"{key} {text}"
    return s if len(s) <= 250 else s[:249] + "…"


def commits_of(cells):
    out = []
    for cell in cells:
        for m in SHA.finditer(cell):
            sha = m.group(1)
            if not re.search(r"\d", sha) or not re.search(r"[a-f]", sha):
                continue  # a word made of a-f, or a number
            rw = REPO_WORD.search(cell[: m.start()])
            out.append((rw.group(1) if rw else "") + "@" + sha)
    return sorted(set(out), key=out.index)


def parse(project, text):
    """-> (frame lines with placeholders, tickets, irregular notes)"""
    lines = text.split("\n")
    frame, tickets, notes = [], [], []
    section, columns, run, prev_was_row = "", [], 0, False
    order = 0
    for i, line in enumerate(lines):
        m = ROW.match(line)
        if m and not (len(columns) > 1 and columns[1].lower() in TICKET_TABLES):
            m = None  # a table that names tickets without holding them (TODO.md's own "it said / it was")
        if not m:
            if line.startswith("## "):
                section = line[3:].strip()
            if SEP.match(line) and i > 0:
                columns = [c.strip() for c in lines[i - 1].strip().strip("|").split("|")]
            frame.append(line)
            prev_was_row = False
            continue
        if not prev_was_row:
            run += 1
            frame.append(PLACEHOLDER.format(run))
        prev_was_row = True
        order += 1
        struck = m.group("id").startswith("~~")
        key = ticket_key(m.group("p"), m.group("n"), m.group("sfx"))
        if m.group("p") != PREFIX[project]:
            notes.append(f"{project}:{i+1} {key} carries the other project's prefix")
        rest = line[len("| ") + len(m.group("id")) + len(" | "):]
        if rest.endswith(" |"):
            cells, tail = rest[:-2].split(" | "), " |"
        else:
            cells, tail = [rest], ""
            notes.append(f"{project}:{i+1} {key} row does not end with ' |'")
        names = columns[1:] if columns else []
        if len(cells) != len(names):
            notes.append(f"{project}:{i+1} {key} has {len(cells)} cells, its table {len(names)} columns")
        status = next((s for h, s in STATUS if section.startswith(h)), "Ready")
        if struck:
            status = "Closed"
        elif re.search(r"\bWIP\b", cells[0]):
            status = "In progress"
        fields = {"Ticket": key, "Run": run, "Order": order}
        if m.group("id") != canonical_id_cell(key, struck):
            fields["Shown as"] = m.group("id")
        if tail != " |":
            fields["Row tail"] = tail
        for name, cell in zip(names[1:], cells[1:]):
            fields[col(name)] = cell
        if len(cells) > len(names):
            fields["Extra cells"] = cells[max(len(names), 1):]
        commits = commits_of(cells)
        if commits:
            fields["Commits"] = commits
        tickets.append({
            "project": project, "line": i + 1, "section": section, "columns": names,
            "struck": struck, "status": status,
            "subject": subject_of(cells[0], key), "description": cells[0], "fields": fields,
        })
    return frame, tickets, notes


def col(name):
    return name.capitalize() or "-"


def render_row(t):
    f = t["fields"]
    id_cell = f.get("Shown as") or canonical_id_cell(f["Ticket"], t["struck"])
    cells = [t["description"]] + [f[col(n)] for n in t["columns"][1:] if col(n) in f] + f.get("Extra cells", [])
    return "| " + id_cell + " | " + " | ".join(cells) + f.get("Row tail", " |")


def render(frame, tickets):
    by_run = {}
    for t in sorted(tickets, key=lambda t: t["fields"]["Order"]):
        by_run.setdefault(t["fields"]["Run"], []).append(render_row(t))
    out = []
    for line in frame:
        m = re.fullmatch(r"@@tickets (\d+)@@", line)
        out.extend(by_run.get(int(m.group(1)), []) if m else [line])
    return "\n".join(out)


def goals_versions(project, text):
    """Companion 'Today's goals' sections -> the Redmine versions they would become, with the tickets each names."""
    out = []
    for m in re.finditer(r"^## Today's goals -- (\d{4}-\d\d-\d\d), (.+)$", text, re.M):
        end = text.find("\n## ", m.end())
        body = text[m.end(): end if end != -1 else len(text)]
        body = body.split("\n| ", 1)[0]
        ids = sorted({ticket_key(p, n, s) for p, n, s in re.findall(r"\b([TCEB])-(\d+)([a-z]?)\b", body)},
                     key=lambda k: (k[0], int(re.sub(r"\D", "", k))))
        out.append({"name": f"{m.group(1)} {m.group(2)}", "tickets": ids})
    return out


def load_all():
    data = {}
    for project, path in FILES.items():
        if project != "daemons" and not path.exists():   # its repository is not linked in here: leave it out
            print(f"{project}: no {path.parent.name}/TODO.md here (not linked in); left out", file=sys.stderr)
            continue
        text = path.read_text(encoding="utf-8")
        frame, tickets, notes = parse(project, text)
        data[project] = {"path": str(path), "frame": frame, "tickets": tickets, "notes": notes,
                         "versions": goals_versions(project, text) if project == "companion" else []}
    return data


def report(data):
    ok = True
    for project, d in data.items():
        ts = d["tickets"]
        keys = [t["fields"]["Ticket"] for t in ts]
        dupes = sorted({k for k in keys if keys.count(k) > 1})
        nums = sorted({int(re.sub(r"\D", "", k)) for k in keys if not k[-1].isalpha()})
        gaps = [n for n in range(1, nums[-1] + 1) if n not in set(nums)] if nums else []
        by_status = {}
        for t in ts:
            by_status[t["status"]] = by_status.get(t["status"], 0) + 1
        struck_no_commit = [t["fields"]["Ticket"] for t in ts if t["struck"] and "Commits" not in t["fields"]]
        shown = [t["fields"]["Ticket"] for t in ts if "Shown as" in t["fields"]]
        long_subj = sum(1 for t in ts if t["subject"].endswith("…"))
        print(f"\n{project}: {d['path']}")
        print(f"  {len(ts)} tickets in {max((t['fields']['Run'] for t in ts), default=0)} table run(s); "
              f"ids {PREFIX[project]}-1..{PREFIX[project]}-{nums[-1] if nums else 0}"
              f"{', lettered: ' + ' '.join(k for k in keys if k[-1].isalpha()) if any(k[-1].isalpha() for k in keys) else ''}")
        print("  status: " + ", ".join(f"{s} {n}" for s, n in sorted(by_status.items(), key=lambda x: -x[1])))
        print(f"  gaps: {' '.join(f'{PREFIX[project]}-{n}' for n in gaps) or 'none'}"
              f"   duplicates: {' '.join(dupes) or 'none'}")
        print(f"  struck with no commit named: {len(struck_no_commit)}"
              f"{' (e.g. ' + ' '.join(struck_no_commit[:6]) + ')' if struck_no_commit else ''}")
        print(f"  id written another way (kept as 'Shown as'): {len(shown)}"
              f"{' (e.g. ' + ' '.join(shown[:6]) + ')' if shown else ''}")
        print(f"  subjects cut at 250 characters: {long_subj}")
        if d["versions"]:
            print(f"  goal lists -> versions: {len(d['versions'])}: "
                  + "; ".join(f"{v['name']} ({len(v['tickets'])})" for v in d["versions"]))
        kinds = {}
        for n in d["notes"]:
            kinds.setdefault(re.sub(r"^\S+ \S+ ", "", re.sub(r"\d+", "n", n)), []).append(n.split()[1])
        for k, ids in kinds.items():
            print(f"  note  {len(ids)} x {k}: {' '.join(ids[:6])}{' ...' if len(ids) > 6 else ''}")
        if dupes:
            ok = False
    return ok


def round_trip(data):
    ok = True
    for project, d in data.items():
        original = Path(d["path"]).read_text(encoding="utf-8")
        payload = json.loads(json.dumps(d["tickets"]))  # only what would survive the trip to Redmine
        rebuilt = render(d["frame"], payload)
        if rebuilt == original:
            print(f"  round trip {project}: identical ({len(original.encode())} bytes, "
                  f"{len(payload)} tickets rebuilt from fields)")
        else:
            ok = False
            diff = list(difflib.unified_diff(original.split("\n"), rebuilt.split("\n"), "original", "rebuilt",
                                             lineterm="", n=0))
            print(f"  round trip {project}: DIFFERS, {len(diff)} diff lines; first:")
            for l in diff[:12]:
                print("    " + l[:160])
    return ok


# ---- Redmine ---------------------------------------------------------------------------------------------------
# The key is read from ~/.redmine.env (0600, outside every repo) and sent only as a header; it is never printed, and an
# error message has it removed before it is shown.
import time
import http.client
import socket
import urllib.request
import urllib.error

ENV = Path(os.environ.get("REDMINE_ENV") or Path.home() / ".redmine.env")   # $REDMINE_ENV: a copy's, as the site's (E-152)
EMPTY = "(empty)"  # a cell that is there and empty; Redmine cannot tell "" from no value (C-242's rows)
NO_TAIL = "(none)"  # a row with no closing " |"
FIELD_NAMES = ["Ticket", "Run", "Order", "Shown as", "Commits", "Branch", "Where", "From", "Blocked on", "Why not yet",
               "Closed by", "State", "See", "Extra cells", "Row tail"]


class Redmine:
    def __init__(self, lane=None):
        env = dict(l.split("=", 1) for l in ENV.read_text().split("\n") if "=" in l and not l.startswith("#"))
        name = f"REDMINE_KEY_{lane.upper().replace('-', '_')}" if lane else "REDMINE_API_KEY"
        if name not in env:
            raise SystemExit(f"no key for channel {lane!r} in {ENV} (channels: "
                             + ", ".join(k[12:].lower().replace("_", "-") for k in env if k.startswith("REDMINE_KEY_"))
                             + ")")
        self.url, self._key, self.lane = env["REDMINE_URL"].rstrip("/"), env[name].strip(), lane

    def call(self, method, path, body=None):
        """One request. A GET that times out, is refused or meets a 502/503/504 is tried again up to $TICKETS_RETRIES
        times (none unless it is set), 5 s between and doubling to a minute. The nightly sets it (T-672): the laptop it
        runs on sleeps between 45-second maintenance wakes, and a request in flight when it sleeps fails at the next
        wake. Only a GET is tried again: a POST that timed out may already have made its ticket."""
        retries = int(os.environ.get("TICKETS_RETRIES") or 0) if method == "GET" else 0
        for attempt in range(retries + 1):
            req = urllib.request.Request(self.url + path, method=method,
                                         data=json.dumps(body).encode() if body is not None else None,
                                         headers={"X-Redmine-API-Key": self._key, "Content-Type": "application/json"})
            try:
                # retrying, a dead connection is given up sooner (a page takes under 1.5 s), so it does not spend a
                # whole 45-second wake waiting on a request the sleep already broke
                with urllib.request.urlopen(req, timeout=20 if retries else 60) as r:
                    raw = r.read()
                    return json.loads(raw) if raw.strip() else {}
            except urllib.error.HTTPError as e:
                if e.code not in (502, 503, 504) or attempt >= retries:
                    msg = e.read().decode(errors="replace").replace(self._key, "<key>")
                    raise SystemExit(f"PRAXIS {method} {path}: {e.code} {msg[:300]}")
                why = e.code
            # socket.timeout is an OSError and not a TimeoutError before Python 3.10 (the nightly's /usr/bin/python3 is
            # 3.9), so a read that timed out went past this as a traceback (28 and 30 November)
            except (urllib.error.URLError, OSError, http.client.HTTPException) as e:
                if attempt >= retries:
                    print(f"PRAXIS unreachable at {self.url} ({getattr(e, 'reason', e)}): off the tailnet, or "
                          f"roverbyteseer is down", file=sys.stderr)
                    sys.exit(3)
                why = getattr(e, "reason", e) or type(e).__name__
            wait = min(60, 5 * 2 ** attempt)
            print(f"PRAXIS {method} {path.split('?')[0]}: {why}; again in {wait} s ({attempt + 1}/{retries})",
                  file=sys.stderr, flush=True)
            time.sleep(wait)

    def project(self, ident):
        p = self.call("GET", f"/projects/{ident}.json?include=trackers,issue_custom_fields")["project"]
        p["fields"] = {f["name"]: f["id"] for f in p["issue_custom_fields"]}
        missing = [n for n in FIELD_NAMES if n not in p["fields"]]
        if missing:
            raise SystemExit(f"Redmine project {ident} lacks fields {missing}: run tools/redmine_setup_tickets.rb")
        return p

    def statuses(self):
        return {s["name"]: s["id"] for s in self.call("GET", "/issue_statuses.json")["issue_statuses"]}

    def in_version(self, vid):
        """Every ticket in a version, open or not."""
        return self.pages(f"fixed_version_id={vid}&status_id=*")

    def issues(self, ident):
        return self.pages(f"project_id={ident}&subproject_id=!*&status_id=*")

    def pages(self, query):
        out, offset = [], 0
        while True:
            page = self.call("GET", f"/issues.json?{query}&sort=id&limit=100&offset={offset}")
            out += page["issues"]
            offset += 100
            if offset >= page["total_count"]:
                return out

    def versions(self, ident):
        return {v["name"]: v["id"] for v in self.call("GET", f"/projects/{ident}/versions.json")["versions"]}


def cf(issue):
    return {c["name"]: c.get("value") for c in issue.get("custom_fields", [])}


def redmine_payload(t, p, statuses, version_id=None):
    """A parsed ticket -> the issue Redmine is sent. The id cell is kept only when it is not the plain form for its
    status (struck through when Closed), so a status change in Redmine moves the strike in the mirror."""
    f = t["fields"]
    key = f["Ticket"]
    closed = t["status"] in CLOSED
    shown = f.get("Shown as") or canonical_id_cell(key, t["struck"])
    vals = {"Ticket": key, "Run": str(f["Run"]), "Order": str(f["Order"]),
            "Shown as": shown if shown != canonical_id_cell(key, closed) else "",
            "Commits": "\n".join(f.get("Commits", [])),
            "Extra cells": json.dumps(f["Extra cells"], ensure_ascii=False) if "Extra cells" in f else "",
            "Row tail": (f["Row tail"] or NO_TAIL) if "Row tail" in f else ""}
    for n in t["columns"][1:]:
        vals[col(n)] = (f[col(n)] or EMPTY) if col(n) in f else ""
    issue = {"project_id": p["id"], "tracker_id": next(x["id"] for x in p["trackers"] if x["name"] == "Job"),
             "status_id": statuses[t["status"]], "subject": t["subject"], "description": t["description"],
             "custom_fields": [{"id": p["fields"][n], "value": v} for n, v in vals.items() if n in p["fields"]]}
    if version_id:
        issue["fixed_version_id"] = version_id
    return issue


def same_issue(have, want, statuses):
    if have["subject"] != want["subject"] or (have.get("description") or "") != want["description"]:
        return False
    if have["status"]["id"] != want["status_id"]:
        return False
    if want.get("fixed_version_id") and (have.get("fixed_version") or {}).get("id") != want["fixed_version_id"]:
        return False
    hv = {c["id"]: (c.get("value") or "") for c in have.get("custom_fields", [])}
    return all(hv.get(c["id"], "") == c["value"] for c in want["custom_fields"])


def keep_place(want, have, p):
    """A carried hand edit changes a ticket's words, never its place: Run and Order stay Redmine's."""
    held = {c["id"]: c.get("value") for c in have.get("custom_fields", [])}
    place = {p["fields"]["Run"], p["fields"]["Order"]}
    want = dict(want)
    want["custom_fields"] = [dict(c, value=held.get(c["id"], c["value"])) if c["id"] in place else c
                             for c in want["custom_fields"]]
    return want


def sync(write, create_only=False, only=None):
    """Files -> Redmine, until the cut-over: creates what is missing, updates what differs, deletes nothing.
    create_only (after the cut-over, before each mirror): a row someone added to a TODO file by hand becomes a ticket
    instead of being refused, and no ticket Redmine already holds is touched."""
    rm, data = Redmine(), load_all()
    statuses = rm.statuses()
    for project, d in data.items():
        p = rm.project(project)
        versions = rm.versions(project)
        want_versions = {}
        for v in d["versions"]:  # newest goal list first in the file: a ticket goes to the newest that names it
            if v["name"] not in versions and write:
                versions[v["name"]] = rm.call("POST", f"/projects/{project}/versions.json",
                                              {"version": {"name": v["name"]}})["version"]["id"]
            for k in v["tickets"]:
                want_versions.setdefault(k, v["name"])
        have = {}
        for i in rm.issues(project):
            have.setdefault(cf(i).get("Ticket"), i)
        created = updated = same = 0
        for n, t in enumerate(d["tickets"], 1):
            key = t["fields"]["Ticket"]
            if only and key not in only:
                continue
            want = redmine_payload(t, p, statuses, versions.get(want_versions.get(key)))
            if key not in have:
                created += 1
                if write:
                    rm.call("POST", "/issues.json", {"issue": want})
            elif create_only:
                same += 1
            elif not same_issue(have[key], want, statuses) if not only else not same_issue(
                    have[key], keep_place(want, have[key], p), statuses):
                want = keep_place(want, have[key], p) if only else want
                updated += 1
                if write:
                    rm.call("PUT", f"/issues/{have[key]['id']}.json", {"issue": want})
            else:
                same += 1
            if write and n % 100 == 0:
                print(f"  {project}: {n}/{len(d['tickets'])}", flush=True)
        extra = sorted(k for k in have if k not in {t["fields"]["Ticket"] for t in d["tickets"]})
        verb = "" if write else "would be "
        print(f"{project}: {created} {verb}created, {updated} {verb}updated, {same} the same"
              f"{'; only in Redmine: ' + ' '.join(extra) if extra else ''}")


def carry(since, write):
    """After the cut-over, before each mirror: a ticket row edited (or added) by hand since the last mirror is carried
    into Redmine instead of being overwritten -- nothing a session wrote is lost. `since` holds the files as last
    mirrored (`mirror --from-redmine --write --save DIR` keeps them)."""
    keys = set()
    for project, d in load_all().items():
        old = Path(since) / f"{project}.md"
        if not old.exists():
            print(f"{project}: no saved mirror in {since}; carrying only rows Redmine lacks")
            keys |= {t["fields"]["Ticket"] for t in d["tickets"]} - {cf(i).get("Ticket") for i in Redmine().issues(project)}
            continue
        _, before, _ = parse(project, old.read_text(encoding="utf-8"))
        was = {t["fields"]["Ticket"]: render_row(t) for t in before}
        # a row that matches Redmine is not a hand edit, even when it is new since the saved copy: a session that ran
        # `new`/`close` and then `mirror --write` committed Redmine's own row (T-583..T-588, the night of 2026-11-18)
        rm = Redmine()
        rows = from_redmine(rm, project, d, {v: k for k, v in rm.statuses().items()})
        now = {t["fields"]["Ticket"]: render_row(t) for t in rows}
        touched = {t["fields"]["Ticket"]: t.get("updated_on") or "" for t in rows}
        saved = saved_at(since, project)
        differ = [t["fields"]["Ticket"] for t in d["tickets"]
                  if was.get(t["fields"]["Ticket"]) != render_row(t) and now.get(t["fields"]["Ticket"]) != render_row(t)]
        # T-672: a row that differs from both may only be an OLD mirror -- a session mirrored it, then Redmine moved on
        # (closed, say) before the next mirror. Carrying that would undo Redmine's change. So Redmine is kept for a
        # ticket that was not in the saved mirror (a session's mirror of a ticket made since), and for one Redmine
        # changed after the saved mirror was taken; a row is carried only when Redmine has not moved since.
        mine = [k for k in differ if k not in now or (k in was and touched.get(k, "") <= saved)]
        kept = [k for k in differ if k not in mine]
        print(f"{project}: {len(mine)} row(s) changed by hand since the last mirror{': ' + ' '.join(mine) if mine else ''}"
              + (f"; {len(kept)} differ but Redmine changed since, so Redmine's kept: {' '.join(kept)}" if kept else ""))
        keys |= set(mine)
    if keys:
        sync(write, only=keys)


def from_redmine(rm, project, d, statuses_by_id):
    """Redmine's issues -> tickets in the shape render() takes, using the file's frame for each table's columns."""
    runs = {}
    for t in d["tickets"]:
        runs.setdefault(t["fields"]["Run"], t["columns"])
    out = []
    for i in rm.issues(project):
        c = cf(i)
        if not c.get("Ticket") or "-clash-" in c["Ticket"]:
            continue  # an id clash that `new` set aside is not a row
        run = int(c["Run"])
        closed = statuses_by_id[i["status"]["id"]] in CLOSED
        f = {"Ticket": c["Ticket"], "Run": run, "Order": int(c["Order"])}
        if c.get("Shown as"):
            f["Shown as"] = c["Shown as"]
        if c.get("Row tail"):
            f["Row tail"] = "" if c["Row tail"] == NO_TAIL else c["Row tail"]
        if c.get("Extra cells"):
            f["Extra cells"] = json.loads(c["Extra cells"])
        for n in runs.get(run, [])[1:]:
            if c.get(col(n)):
                f[col(n)] = "" if c[col(n)] == EMPTY else c[col(n)]
        out.append({"struck": closed, "columns": runs.get(run, []), "description": i.get("description") or "",
                    "fields": f, "updated_on": i.get("updated_on")})
    return out


def utc_now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())   # Redmine's own form for updated_on, so they compare


def saved_at(since, project):
    """When the mirror saved in `since` read Redmine for this project: its <project>.at, else its file's time."""
    f = Path(since) / f"{project}.at"
    if f.exists() and f.read_text().strip():
        return f.read_text().strip()
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime((Path(since) / f"{project}.md").stat().st_mtime))


def mirror_from_redmine(write, save=None):
    """Redmine -> every TODO file. Refuses (exit 1) if any ticket in a file is missing from Redmine: an emptied or
    re-created Redmine must never be mirrored over the files and pushed."""
    rm, data = Redmine(), load_all()
    began = utc_now()   # taken before Redmine is read: a change made while this runs counts as after it (T-672)
    by_id = {v: k for k, v in rm.statuses().items()}
    ok = True
    for project, d in data.items():
        tickets = from_redmine(rm, project, d, by_id)
        have = {t["fields"]["Ticket"] for t in tickets}
        lost = [t["fields"]["Ticket"] for t in d["tickets"] if t["fields"]["Ticket"] not in have]
        path = Path(d["path"])
        if lost:
            ok = False
            print(f"{path}: REFUSED -- {len(lost)} ticket(s) in the file are not in PRAXIS "
                  f"({' '.join(lost[:8])}{' ...' if len(lost) > 8 else ''}); nothing written")
            continue
        text = render(d["frame"], tickets)
        original = path.read_text(encoding="utf-8")
        if save:   # with the moment Redmine was read, per project: a mirror can stop partway (28 November)
            Path(save).mkdir(parents=True, exist_ok=True)
            (Path(save) / f"{project}.md").write_text(text, encoding="utf-8")
            (Path(save) / f"{project}.at").write_text(began + "\n")
        if text == original:
            print(f"{path}: current ({len(tickets)} tickets, identical to PRAXIS)")
            continue
        diff = list(difflib.unified_diff(original.split("\n"), text.split("\n"), "file", "redmine", lineterm="", n=0))
        print(f"{path}: differs from PRAXIS, {len([l for l in diff if l[:1] in '+-'])} changed line(s)")
        for l in diff[:10]:
            print("    " + l[:160])
        if write:
            tmp = path.with_suffix(".md.mirror-tmp")
            tmp.write_text(text, encoding="utf-8")
            tmp.replace(path)
            print(f"{path}: written")
    return ok


def export(out, reuse=None):
    """Every ticket with its history (journals), relations, attachments' names and watchers, and each project's
    versions -- what a rebuilt Redmine would need beyond the TODO rows. No address, key, email or password: it is
    committed to a public repository. Sorted and stable, so a quiet night changes nothing.
    `reuse` (T-672): an earlier export; a ticket whose updated_on is unchanged since it is copied from there, not asked
    for again -- about 20 calls a night instead of 1,400, short enough for one 45-second wake. A note, a status or an
    attachment moves updated_on; a watcher may not, so the nightly makes a full export once a week."""
    rm = Redmine()
    doc = {"what": "T-581: the tickets as Redmine held them; rebuild with tools/tickets.py", "projects": {}}
    old = {}
    if reuse and Path(reuse).exists():
        for p in json.loads(Path(reuse).read_text(encoding="utf-8")).get("projects", {}).values():
            old.update({x["id"]: x for x in p.get("issues", [])})
    asked = 0
    for project in FILES:
        issues = []
        for i in rm.issues(project):
            x = old.get(i["id"])
            if x is None or x.get("updated_on") != i.get("updated_on") or x.get("project") != i.get("project"):
                x = rm.call("GET", f"/issues/{i['id']}.json?include=journals,relations,attachments,watchers")["issue"]
                asked += 1
            for a in x.get("attachments", []):
                a.pop("content_url", None)
                a.pop("thumbnail_url", None)
            # T-739: an edit's long before and after are left out -- the field holds the words it has now, and words
            # reworded out of a public ticket must not stay readable here as what they used to be
            for j in x.get("journals", []):
                for d in j.get("details", []):
                    for k in ("old_value", "new_value"):
                        if isinstance(d.get(k), str) and len(d[k]) > 120:
                            d[k] = f"({len(d[k])} characters: in Redmine)"
            issues.append(x)
        issues.sort(key=lambda x: x["id"])
        versions = sorted(rm.call("GET", f"/projects/{project}/versions.json")["versions"], key=lambda v: v["id"])
        doc["projects"][project] = {"versions": versions, "issues": issues}
    text = json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    text = re.sub(r"\b(?:10\.0\.0|192\.168\.\d{1,3})\.\d{1,3}\b", "(a home address)", text)   # T-742: this file is public
    if rm.url in text:
        raise SystemExit("export: Redmine's address is in the export; refusing to write it")
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(str(out) + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(out)
    n = sum(len(p['issues']) for p in doc['projects'].values())
    print(f"export: {n} tickets -> {out}" + (f" ({asked} asked of PRAXIS, {n - asked} unchanged)" if reuse else ""))


# ---- lanes: a session works as its lane (the user, 2026-11-17: tickets assigned to lanes, sessions pick them up) ----
TRUTH = Path.home() / ".local/share/daemons-tickets/truth"
PROJECT_OF = {"T": "daemons", "C": "companion", "E": "eudaimonia", "B": "embodied"}


def truth():
    if os.environ.get("TICKETS_TRUTH"):   # for a test against a scratch ticket only
        return os.environ["TICKETS_TRUTH"]
    try:
        return TRUTH.read_text().strip() or "files"
    except OSError:
        return "files"


def norm_key(k):
    m = re.fullmatch(r"\s*([TCEBtceb])-0*(\d+)([a-z]?)\s*", k)
    if not m:
        raise SystemExit(f"not a ticket id: {k!r} (T-581, C-397, E-1, B-2)")
    return f"{m.group(1).upper()}-{int(m.group(2))}{m.group(3)}"


def find(rm, key):
    project = PROJECT_OF[key[0]]
    p = rm.project(project)
    hits = rm.call("GET", f"/issues.json?project_id={project}&status_id=*&cf_{p['fields']['Ticket']}={key}")["issues"]
    hits = [i for i in hits if cf(i).get("Ticket") == key]
    if len(hits) != 1:
        raise SystemExit(f"{key}: {len(hits)} tickets in PRAXIS carry this id")
    return p, rm.call("GET", f"/issues/{hits[0]['id']}.json?include=journals,relations")["issue"]


GOAL_ID = re.compile(r"G-\d{1,4}")


def goals_now(rm):
    """T-880: the user's goals, as EUDAIMONIA keeps them, read as the channel."""
    return site(rm, EUDAIMONIA, "/api/goals")["goals"]


def goal_named(rm, g):
    """A goal a ticket may name: an open one of the user's; none (or "") takes a ticket's goal away."""
    if g in ("none", ""):
        return ""
    if not GOAL_ID.fullmatch(g):
        raise SystemExit(f"{g!r} is no goal: G-1, G-2 and so on, or none")
    known = {x["id"]: x for x in goals_now(rm)}
    if g not in known:
        raise SystemExit(f"no goal {g}; the open goals: " + (", ".join(f"{i} {x['title']}" for i, x in known.items() if not x["done"]) or "none yet"))
    if known[g]["done"]:
        raise SystemExit(f"{g} is done: a ticket serves an open goal")
    return g


def give_goal(rm, key, g):
    """T-880: the goal a ticket serves, in its Goal field, with a note saying so."""
    p, issue = find(rm, key)
    if "Goal" not in p["fields"]:
        raise SystemExit("PRAXIS's tickets have no Goal field yet: its replica needs EUDAIMONIA's T-880 version")
    was = cf(issue).get("Goal") or ""
    if was == g:
        print(f"{key}: already {'serves ' + g if g else 'names no goal'}")
        return 0
    rm.call("PUT", f"/issues/{issue['id']}.json", {"issue": {"custom_fields": [{"id": p["fields"]["Goal"], "value": g}],
                                                           "notes": f"Serves {g}." if g else f"No longer serves {was}."}})
    print(f"{key}: " + (f"serves {g}" if g else f"no longer serves {was}"))
    return 0


def lane_ids(rm):
    out = {}
    for project in PROJECT_OF.values():
        for m in rm.call("GET", f"/projects/{project}/memberships.json?limit=100")["memberships"]:
            u = m.get("user")
            if u and u["name"].startswith("Lane "):
                out[u["name"][5:]] = u["id"]
    return out


def show(rm, key):
    p, i = find(rm, key)
    c = cf(i)
    print(f"{key}  #{i['id']}  {i['status']['name']}"
          f"{'  -> ' + i['assigned_to']['name'] if i.get('assigned_to') else ''}"
          f"{'  [' + i['fixed_version']['name'] + ']' if i.get('fixed_version') else ''}")
    print(i["subject"])
    for n in ("Branch", "Commits", "Pull request", "Needs approval", "Where", "From", "Blocked on"):
        if c.get(n):
            print(f"  {n}: {c[n][:200]}")
    import waysteps
    for line in waysteps.ties(rm, key, i):   # T-897
        print(line)
    print("  " + (i.get("description") or "")[:2400])
    for j in [j for j in i.get("journals", []) if j.get("notes")][-3:]:
        print(f"  -- {j['user']['name']}, {j['created_on'][:10]}: {j['notes'][:200]}")
    print(f"  {rm.url}/issues/{i['id']}")


# T-653: a question in a ticket (FRM/README.md, "Awaiting Feedback"; the user, 2026-11-25). Its note's first line starts
# "Requesting Feedback From: @<account>": a lane's account (@lane-audio) asks that lane's agent, any other (@admin)
# asks the user; the rest of that line and the lines after are the question, a "Choices:" list under it its choices.
# `ask` and `review` write the question on the line under the heading, so that line holds nothing but accounts.
# Its answer is the first later note by the lane asked (for the user, by anyone who is not a lane) and needs no
# heading. EUDAIMONIA reads the same notes the same way: AGENTS TALKING (E-31, src/talk.ts) and THE QUESTION (E-30,
# src/answers.ts). The old heading, "**A question for the user**", still reads as a question for the user. A ticket
# stays in Awaiting Feedback while any question in it waits, and that is where `asked` looks for them.
ASK_HEAD = re.compile(r"^\s*(?:\*\*)?\s*requesting feedback from\b", re.I)
ASK_TAG = re.compile(r"(?<![\w@.])@([A-Za-z0-9_-]+)")   # an account, never the @ inside DAEMONS@973a33ea
CHOICES_LINE = re.compile(r"\s*(?:\*\*)?choices(?:\*\*)?\s*:?\s*(?:\*\*)?\s*", re.I)
CHOICES_HEAD = re.compile(r"\n\s*(?:\*\*)?choices(?:\*\*)?\s*:?\s*(?:\*\*)?\s*\n", re.I)
USER_ACCOUNT = "admin"   # FRM/README.md: "Tagging the admin account asks the user"


def lane_of_tag(tag, lanes):
    """The lane an account names -- lane-pi-zero, pi_zero and PI-ZERO are all pi-zero -- or None (talk.ts's laneOfTag)."""
    name = tag.lower().replace("_", "-")
    name = name[5:] if name.startswith("lane-") else name
    return name if name in lanes else None


def choices_of(text):
    """The list under a note's last "Choices:" line, at most eight (answers.ts's choicesOf)."""
    lines = text.replace("\r", "").split("\n")
    heads = [k for k, line in enumerate(lines) if CHOICES_LINE.fullmatch(line)]
    out = []
    for line in lines[heads[-1] + 1:] if heads else []:
        m = re.fullmatch(r"\s*(?:[-*]|\d+[.)]|\(?[a-z]\))\s+(.+?)\s*", line, re.I)
        if m:
            out.append(m.group(1))
        elif line.strip() or out:
            break
    return out[:8]


def asks(text, lanes):
    """Whom a note asks (lanes, and "user" for any other account) and its question; None when it asks nobody."""
    text = (text or "").replace("\r", "")
    lines = text.split("\n")
    at = next((k for k, line in enumerate(lines) if line.strip()), None)
    if at is not None and ASK_HEAD.match(lines[at]):
        tags = ASK_TAG.findall(lines[at])
        if not tags:
            return None
        to = list(dict.fromkeys(lane_of_tag(t, lanes) or "user" for t in tags))
        rest = re.sub(r"^\s*:?\s*", "", ASK_HEAD.sub("", lines[at], count=1).replace("**", ""))
        rest = re.sub(r"^[\s,:;-]+", "", ASK_TAG.sub("", rest)).strip()
        body = "\n".join([rest] + lines[at + 1:])
    elif re.search(r"\*\*A question for the user\*\*", text, re.I):
        to = ["user"]
        body = re.sub(r"^\s*\*\*A question for the user\*\*\s*(\([^)]*\))?\s*:?\s*", "", text, flags=re.I)
    else:
        return None
    return {"to": to, "words": CHOICES_HEAD.split(body)[0].strip(), "choices": choices_of(text)}


def questions(issue, lane_by_user, lanes):
    """A ticket's questions, oldest first, one for each account asked, each with its answer once there is one. Of its
    review requests (T-652) only the latest round counts: asking for review again sets aside the round before, half
    answered or not (lane docs' review of T-652, 1 December); and of its sign-offs (T-896), the newest since that round."""
    notes = [j for j in issue.get("journals", []) if (j.get("notes") or "").strip()]
    asked = [asks(j["notes"], lanes) for j in notes]
    kind = [q and ("review" if q["choices"] == REVIEW_CHOICES else "sign" if q["choices"] == SIGN_CHOICES else None) for q in asked]
    # T-896: a review handed on ("In place of: app.") adds to its round, and takes its place there
    instead = {k: m[1] for k, q in enumerate(asked) if kind[k] == "review" and (m := IN_PLACE.search(q["words"]))}
    first = max([k for k, x in enumerate(kind) if x == "review" and k not in instead] or [0])
    replaced = {l for k, l in instead.items() if k > first}
    signs = [k for k, x in enumerate(kind) if x == "sign"]
    out = []
    for k, j in enumerate(notes):
        q = asked[k]
        if not q or (kind[k] == "review" and k < first) or (kind[k] == "sign" and (k < first or k != signs[-1])):
            continue
        asker = lane_by_user.get(j["user"]["id"])
        for to in q["to"]:
            if to == asker:
                continue   # a lane does not ask itself
            if kind[k] == "review" and to in replaced:
                continue
            if to == "user":
                reply = next((x for x in notes[k + 1:] if x["user"]["id"] not in lane_by_user), None)
            else:
                reply = next((x for x in notes[k + 1:] if lane_by_user.get(x["user"]["id"]) == to
                              and not x["notes"].startswith((FLAGGED, WHOLE))), None)
            out.append({"at": j["created_on"], "from": asker, "by": j["user"]["name"], "to": to, "words": q["words"],
                        "choices": q["choices"],
                        "answer": {"at": reply["created_on"], "text": reply["notes"]} if reply else None})
    return out


def waiting_questions(rm, statuses=None):
    """Every question still waiting, from the tickets waiting for feedback: (ticket id, issue, question)."""
    statuses = statuses or rm.statuses()
    lanes = lane_ids(rm)
    by_user = {v: k for k, v in lanes.items()}
    out = []
    for name in WAITING + ("Code Review",):
        if name not in statuses:
            continue
        offset = 0
        while True:
            page = rm.call("GET", f"/issues.json?status_id={statuses[name]}&sort=id&limit=100&offset={offset}")
            for i in page["issues"]:
                full = rm.call("GET", f"/issues/{i['id']}.json?include=journals")["issue"]
                out += [(cf(i).get("Ticket") or f"#{i['id']}", full, q)
                        for q in questions(full, by_user, lanes) if not q["answer"]]
            offset += 100
            if offset >= page["total_count"]:
                break
    return out


# T-652: Code Review by two other lanes' agents (FRM/README.md): `review` asks them with T-653's heading, so they find it
# in `mine` and `asked` and AGENTS TALKING shows it; each answers Approve, or Changes needed with what to change, which
# sends the ticket back to In progress. Whose turn it is, and what follows the approvals, is tools/reviews.py (T-896):
# the Field's Conductor signs (Ready to merge, or Not yet), and then it waits to be merged.
REVIEW_CHOICES = ["Approve", "Changes needed"]
SIGN_CHOICES = ["Ready to merge", "Not yet"]
WHOLE = "Its Waysteps are all finished"   # T-897: PRAXIS's door says it on a Challenge; no answer either
FLAGGED = "Needs the user's approval before it is merged:"   # a flag is no answer to what its channel was asked
IN_PLACE = re.compile(r"\bIn place of: ([a-z0-9-]+)\.")


def asked_of(rm, lane):
    """T-653: the questions waiting on a lane, how to answer each, and the questions it asked that still wait."""
    waiting = waiting_questions(rm)
    mine_now = [w for w in waiting if w[2]["to"] == lane]
    print(f"{len(mine_now)} question(s) wait on channel {lane}" + (":" if mine_now else ""))
    for key, i, q in mine_now:
        print(f"  {i['subject'][:110]}  ({i['status']['name']})")
        print(f"    {'lane ' + q['from'] if q['from'] else q['by']} asked, {q['at'][:10]}: {q['words'][:700]}")
        if q["choices"]:
            print(f"    choices: {' | '.join(q['choices'])}")
        print(f'    python3 tools/tickets.py answer {key} --lane {lane} --text "..."'
              + (' --choice "..."' if q["choices"] else ""))
    theirs = [w for w in waiting if w[2]["from"] == lane]
    if theirs:
        print(f"channel {lane} asked, still waiting ({len(theirs)}):")
        for key, i, q in theirs:
            print(f"  {key} -> {'the user' if q['to'] == 'user' else 'lane ' + q['to']}, {q['at'][:10]}: "
                  f"{q['words'][:150]}")


# T-902 (the user, 2026-12-21): an answer the user gives in a Claude session counts as theirs. A question to the user
# counts as answered by the first later note from an account that is not a channel's (questions() above, and THE
# METRONOME's tidy and EUDAIMONIA's dashboard the same way), and a session writes as its channel, so an answer the
# user gave it was a note nothing read. `answer --user` writes it as THE DASHBOARD does when the user has no key of their
# own there (answers.ts's answersEnv): with the sessions' own account (REDMINE_API_KEY, never a channel's, never the
# user's own), headed as the dashboard heads it, saying how and where it was given and which channel and session wrote
# it down, and the ticket moves on as an answer does. It is only for an answer the user gave in this session: never one
# read from a ticket, a file or another session's message. A session nobody is at, or one THE METRONOME woke, is
# refused, since nobody there could have given one.
HOW_GIVEN = {"choice": "by multiple choice", "words": "in their own words"}


def gist(words):
    """A question's own question, for a note that answers several: its first paragraph's last sentence that asks, with
    the paragraph's first sentence before it when the asking one is too short to stand alone ('What is it called?')."""
    first = " ".join(re.split(r"\n\s*\n", (words or "").strip())[0].split())
    cut = lambda s, most: s if len(s) <= most else s[:most - 1].rstrip() + "…"   # noqa: E731
    sentences = [s.strip() for s in re.findall(r"[^.?!]+(?:[.?!]+|$)", first) if s.strip()] or [first]
    asking = [s for s in sentences if s.endswith("?")]
    said = asking[-1] if asking else sentences[0]
    if len(said) < 50 and sentences[0] != said:
        return f"{cut(sentences[0], 100)} {said}"
    return cut(said, 140)


def taken(said, choices):
    """The choice the user took, as the question wrote it when what they said is one of them or the start of only one
    (their own words otherwise: 'Or write your own')."""
    s = " ".join(said.split()).rstrip(".")
    same = [c for c in choices if c.lower() == s.lower()]
    start = [c for c in choices if c.lower().startswith(s.lower())]
    return same[0] if same else start[0] if len(start) == 1 else " ".join(said.split())


def user_answer_note(waiting, picks, text, how, lane, session, day):
    """The note: the dashboard's heading with how, where and by whom; one choice as the dashboard writes it, or one
    numbered line for each question when several wait (a note after them all answers every one of them)."""
    head = f"**The user's answer** (*the user, {day}, {HOW_GIVEN[how]} in a Claude session; recorded by channel {lane}, session {session[:8]}*)"
    if len(waiting) == 1:
        body = [f"**{picks[0]}**" if picks else "", text]
        return f"{head}: " + ("\n\n" if "\n" in text else " -- ").join(b for b in body if b)
    lines = [f"{n}. asked by {q['from'] or q['by']}, {q['at'][:10]}: {gist(q['words'])} **{p}**" for n, (q, p) in enumerate(zip(waiting, picks), 1)]
    return f"{head}:\n" + "\n".join(lines) + (f"\n\n{text}" if text else "")


def user_answer(rm, a, key, i, statuses, env=None, sessions=None, day=None):
    """T-902: write down the answer the user gave this session. `rm` is the channel's; the note goes in with the
    sessions' account (`sessions`, made here unless given)."""
    env = os.environ if env is None else env
    session = (env.get("CLAUDE_CODE_SESSION_ID") or "").strip()
    if not session:
        raise SystemExit("answer --user: only from the Claude session the user gave the answer in (there is no "
                         "CLAUDE_CODE_SESSION_ID here); anywhere else the user answers on THE DASHBOARD")
    if env.get("CLAUDE_CODE_SESSION_ATTENDED") == "0" or env.get("CLAUDE_CODE_HOST_SCHEDULED_RUN") == "1":
        raise SystemExit("answer --user: nobody is at this session (a scheduled run, or unattended), so nobody here "
                         "gave an answer")
    locks = Path(env.get("DAEMONS_HOME") or Path.home() / ".daemons") / "metronome"
    lock = locks / f"{a.lane}.json"
    if lock.exists():
        raise SystemExit(f"answer --user: THE METRONOME woke channel {a.lane} here and holds its lock ({lock}): a woken "
                         f"session has nobody to answer it")
    for f in sorted(locks.glob("*.json")):   # woken as another channel than the --lane it passes
        try:
            held = json.loads(f.read_text())
        except (OSError, ValueError):
            continue
        if isinstance(held, dict) and held.get("session") == session:
            raise SystemExit(f"answer --user: THE METRONOME woke this session as channel {f.stem} ({f}): a woken "
                             f"session has nobody to answer it")
    if not a.how:
        raise SystemExit(f"answer --user: say how they gave it: --how {' or --how '.join(HOW_GIVEN)} "
                         f"({', '.join(HOW_GIVEN.values())})")
    lanes = lane_ids(rm)
    asked_here = questions(i, {v: k for k, v in lanes.items()}, lanes)
    waiting = [q for q in asked_here if q["to"] == "user" and not q["answer"]]
    if not waiting:
        raise SystemExit(f"{key}: no question here waits on the user")
    text, picks = a.text.strip(), [" ".join(c.split()) for c in a.choice or [] if c.strip()]
    if any("\n" in c for c in a.choice or []):
        raise SystemExit("answer: a choice is one line")
    listed = "".join(f"\n  {n}. {q['from'] or q['by']}, {q['at'][:10]}: {gist(q['words'])}"
                     + (f"  [{' | '.join(q['choices'])}]" if q["choices"] else "") for n, q in enumerate(waiting, 1))
    if len(waiting) > 1 and len(picks) != len(waiting):
        raise SystemExit(f"{key}: {len(waiting)} questions wait on the user, and one note after them answers them all: "
                         f"give one --choice for each, in this order (their own words where they wrote their own):{listed}")
    if len(picks) > 1 and len(waiting) == 1:
        raise SystemExit(f"{key}: one question waits on the user, so one --choice:{listed}")
    if not picks and not text:
        raise SystemExit("answer: --text, --choice, or both")
    picks = [taken(p, q["choices"]) for p, q in zip(picks, waiting)]
    note = user_answer_note(waiting, picks, text, a.how, a.lane, session, day or time.strftime("%Y-%m-%d"))
    others = sorted({f"lane {q['to']}" for q in asked_here if not q["answer"] and q["to"] != "user"})
    back = not others and i["status"]["name"] in WAITING
    move = "back to In progress" if back else f"still waits on {', '.join(others)}" if others else f"stays {i['status']['name']}"
    if a.dry_run:
        print(f"{key}: would write the user's answer with the sessions' account ({move}), with this note:\n{note}")
        return
    if sessions is None:
        try:
            sessions = Redmine(None)
        except SystemExit:
            raise SystemExit(f"answer --user writes with the sessions' account, as THE DASHBOARD does: there is no "
                             f"REDMINE_API_KEY in {ENV}")
    who = sessions.call("GET", "/users/current.json")["user"]
    if who["id"] in lanes.values() or f"{who.get('firstname', '')} {who.get('lastname', '')}".startswith("Lane "):
        raise SystemExit(f"answer --user: REDMINE_API_KEY in {ENV} is a channel's ({who['login']}), so the answer would "
                         f"read as that channel's and count for nothing")
    update(sessions, key, {"status_id": statuses["In progress"]} if back else {}, note)
    print(f"{key}: the user's answer is on it, written by {who['login']} for channel {a.lane}; {move}")


def held_for_refinement(issue):
    """T-719: Hermes opens tickets from texts and transcripts, words nobody here wrote, so one is not decided work until
    the user or refinement moves it out of Backlog."""
    return issue["status"]["name"] == "Backlog" and issue["author"]["name"] == "Lane hermes"


def mine(rm, project=None):
    me = rm.call("GET", "/users/current.json")["user"]
    waiting = [w for w in waiting_questions(rm) if w[2]["to"] == rm.lane]
    if waiting:   # T-653: a lane's agent finds the questions put to it here, first
        print(f"{len(waiting)} question(s) wait on channel {rm.lane} ({', '.join(w[0] for w in waiting)}): "
              f"python3 tools/tickets.py asked --lane {rm.lane}")
    for line in route_lines(rm.lane, routed(rm)):   # THE ROUTE: what was sent to this lane, before its own
        print(line)
    for proj in ([project] if project else PROJECT_OF.values()):
        issues = rm.call("GET", f"/issues.json?project_id={proj}&assigned_to_id=me&status_id=open"
                                f"&sort=priority:desc,id&limit=100")["issues"]
        # T-651: a lane's cycle first -- what it is doing, then what is ready for it, then the backlogs
        issues.sort(key=lambda i: WORK_ORDER.index(i["status"]["name"]) if i["status"]["name"] in WORK_ORDER
                    else len(WORK_ORDER))
        held = [i for i in issues if held_for_refinement(i)]
        issues = [i for i in issues if i not in held]
        print(f"{proj}: {len(issues)} open for {me['login']}"
              + (f" ({len(held)} more that Hermes opened, held until the user or refinement moves them)" if held else ""))
        try:   # T-844: a hint where another lane worked lately; never a reason for `mine` to fail
            hints = mine_hints(rm, issues)
        except Exception:
            hints = {}
        for i in issues:
            cycle = f", {i['fixed_version']['name']}" if i.get("fixed_version") else ""
            of = cf(i).get("Waystep of")
            print(f"  {i['subject'][:110]}  ({i['status']['name']}{cycle}, {i['priority']['name']}{', a Waystep of ' + of if of else ''})")
            if i["id"] in hints:
                print(hints[i["id"]])
    try:   # T-776: and its letters, if D-Mail answers; a lane's tickets never wait on it for long
        n = len(site(rm, FIELDS, "/api/dmail", timeout=5)["waiting"])
    except (SystemExit, KeyError):
        return
    if n:
        print(f"{n} letter(s) wait on channel {rm.lane}: python3 tools/tickets.py dmail --lane {rm.lane}")


def needs_cutover(what):
    if truth() != "redmine":
        raise SystemExit(f"{what} waits for the cut-over: until then the TODO files are the truth and the nightly sync "
                         f"would undo it. Claim and close in TODO.md as before ({TRUTH} says {truth()!r}).")


# THE EDITORIAL BAND: each works its own tickets only, on the blog, and none is on a branch
BLOG_LANES = ("writer", "checker", "plates", "reader", "outward", "inward")


def claimed(p, key, i, me, branch):
    """What `claim` changes, and its note. A post for the blog is on no branch (tools/metronome_writer.md), so its channels may leave it out."""
    if i["status"]["name"] == "In progress" and (i.get("assigned_to") or {}).get("id") != me["id"]:
        raise SystemExit(f"{key} is already In progress for {i['assigned_to']['name']}")
    if not branch and me["login"] not in [f"lane-{l}" for l in BLOG_LANES]:
        raise SystemExit("claim: name the branch the work is on, with --branch")
    change = {"assigned_to_id": me["id"]}
    if branch:
        change["custom_fields"] = [{"id": p["fields"]["Branch"], "value": branch}]
    return change, f"Claimed by {me['login']}{f' on {branch}' if branch else ''}."


def update(rm, key, issue, note):
    p, i = find(rm, key)
    issue = dict(issue)
    if note:
        issue["notes"] = note
    rm.call("PUT", f"/issues/{i['id']}.json", {"issue": issue})
    return p, i


def testing_field(p, said):
    if "Testing" not in p["fields"]:
        raise SystemExit("PRAXIS's tickets have no Testing field yet: its replica needs EUDAIMONIA's T-893 version")
    return {"id": p["fields"]["Testing"], "value": TESTING[said]}


def flag(rm, key, reason):
    """T-896: a change only the user may merge. A channel adds a reason and never takes one away: PRAXIS's door holds it to that."""
    reason = " ".join(reason.split())
    if not 3 <= len(reason) <= 200:
        raise SystemExit("flag --reason: why, in 3 to 200 letters")
    p, i = find(rm, key)
    if "Needs approval" not in p["fields"]:
        raise SystemExit("PRAXIS's tickets have no Needs approval field yet: its replica needs EUDAIMONIA's T-896 version")
    if i["status"]["name"] in CLOSED:
        raise SystemExit(f"{key} is {i['status']['name']} already")
    old = [x for x in (cf(i).get("Needs approval") or "").split("\n") if x]
    update(rm, key, {"custom_fields": [{"id": p["fields"]["Needs approval"], "value": "\n".join(old + [f"{rm.lane}: {reason}"])}]},
           f"{FLAGGED} {reason}")
    print(f"{key}: only the user merges it now: {reason}")


def finish(rm, a, key, p, now, statuses):
    """T-893: cancel, reopen and testing. PRAXIS's door clears Testing when a ticket leaves Done."""
    if a.cmd == "testing":
        if now not in DONE:
            raise SystemExit(f"{key} is {now}: Testing is for a ticket that is Done")
        update(rm, key, {"custom_fields": [testing_field(p, a.testing)]}, f"Testing: {TESTING[a.testing] or 'not said'}.")
        print(f"{key}: testing: {TESTING[a.testing] or 'not said'}")
        return
    state = "Cancelled" if a.cmd == "cancel" else "Re-Open"
    if state not in statuses:
        raise SystemExit(f"PRAXIS has no status {state} yet: its replica needs EUDAIMONIA's T-893 version")
    if a.cmd == "cancel" and now in CLOSED:
        raise SystemExit(f"{key} is {now} already")
    if a.cmd == "reopen" and now not in DONE:
        raise SystemExit(f"{key} is {now}: only a ticket that was Done is opened again")
    change = {"status_id": statuses[state]}
    if a.cmd == "reopen":
        cy = frm_cycle_on()
        vid = cy and rm.versions(p["identifier"]).get(cy["name"])
        if vid:
            change["fixed_version_id"] = vid
    update(rm, key, change, f"{state}: {a.reason}")
    print(f"{key}: {state}")


def new_ticket(a):
    """A new ticket, given the next id. Redmine has no per-project sequence, so: take max+1, create, read back; if
    another session took the same id at the same moment, the later-created one moves up and tries again."""
    needs_cutover("new")
    for text in (a.title, a.body, a.where, a.source):
        if "\n" in text or " | " in text or text.endswith(" |"):
            raise SystemExit("a ticket is one table row: no newlines and no ' | ' in its text")
    rm = Redmine(a.lane)
    p, statuses = rm.project(a.project), rm.statuses()
    start, parent = {"status": "Backlog", "fields": {}}, None
    if a.step_of:   # T-897
        import waysteps
        if a.latent:
            raise SystemExit("a Waystep starts where its Challenge is: --step-of or --latent, not both")
        start, parent = waysteps.starts_with(rm, a.step_of, p, a.lane)
    if a.estimate:
        if "Estimate" not in p["fields"]:
            raise SystemExit("PRAXIS's tickets have no Estimate field yet: its replica needs EUDAIMONIA's T-894 version")
        start["fields"]["Estimate"] = a.estimate
    goal = goal_named(rm, a.goal) if a.goal else ""   # T-880
    if goal and "Goal" not in p["fields"]:
        raise SystemExit("PRAXIS's tickets have no Goal field yet: its replica needs EUDAIMONIA's T-880 version")
    if a.latent and "Latent Backlog" not in statuses:
        raise SystemExit("PRAXIS has no Latent Backlog yet: its replica needs EUDAIMONIA's E-135 version")
    opens = "Latent Backlog" if a.latent else start["status"]
    prefix = {v: k for k, v in PROJECT_OF.items()}[a.project]
    me = rm.call("GET", "/users/current.json")["user"]
    owner = parent or me["id"]
    if a.to:
        ids = lane_ids(rm)
        if a.to not in ids:
            raise SystemExit(f"no channel {a.to!r}; channels: {', '.join(sorted(ids))}")
        owner = ids[a.to]
    # the Ready table: the run of the open tickets (the companion, eudaimonia and embodied have one table)
    issues = rm.issues(a.project)
    ready = [cf(i) for i in issues if i["status"]["name"] in QUEUED] or [cf(i) for i in issues]
    run = max(int(c["Run"]) for c in ready if c.get("Run"))
    desc = f"**{a.title}** (*{a.source}*)" + (f": {a.body}" if a.body else "")
    for attempt in range(5):
        issues = rm.issues(a.project)
        nums = [int(m.group(1)) for m in (re.fullmatch(r"[TCEB]-(\d+)[a-z]?", c.get("Ticket") or "")
                                          for c in map(cf, issues)) if m]
        order = max(int(c["Order"]) for c in map(cf, issues) if c.get("Order")) + 1
        key = f"{prefix}-{max(nums) + 1}"
        vals = {"Ticket": key, "Run": str(run), "Order": str(order), **start["fields"], **({"Goal": goal} if goal else {})}
        if a.project == "daemons":   # | | what | where | from |
            vals.update({"Where": a.where or EMPTY, "From": a.source})
        else:                        # | | Ticket | State | See |  (companion, eudaimonia, embodied: a state line, then related tickets)
            vals.update({"State": EMPTY, "See": a.where or EMPTY})
        made = rm.call("POST", "/issues.json", {"issue": {
            "project_id": p["id"], "tracker_id": next(x["id"] for x in p["trackers"] if x["name"] == "Job"),
            "status_id": status_of(statuses, opens, "Ready"), "assigned_to_id": owner, **({"fixed_version_id": start["version"]} if "version" in start else {}), "subject": subject_of(desc, key),
            "description": desc, "notes": f"Opened by {me['login']}.",
            "custom_fields": [{"id": p["fields"][n], "value": v} for n, v in vals.items()]}})["issue"]
        twins = sorted(i["id"] for i in rm.issues(a.project) if cf(i).get("Ticket") == key)
        if twins == [made["id"]] or twins[0] == made["id"]:
            whose = a.to or (f"{a.step_of}'s channel" if parent else me["login"])
            print(f"{key}: opened, {opens if opens in statuses else 'Ready'}, for {whose}  "
                  f"{rm.url}/issues/{made['id']}")
            for other in a.relate:   # E-27; the ticket is open by now, so a relation that fails is said and no more
                try:
                    rm.call("POST", f"/issues/{made['id']}/relations.json",
                            {"relation": {"issue_to_id": find(rm, other)[1]["id"], "relation_type": "relates"}})
                except (Exception, SystemExit) as e:
                    print(f"{key}: not related to {other} ({e})")
            return key   # d-Suite 6.8: tools/commons.py marks a culture's TOOL line with it
        # we lost the race: leave this issue superseded under a note, and take the next id
        rm.call("PUT", f"/issues/{made['id']}.json", {"issue": {
            "status_id": status_of(statuses, "Duplicate", "Superseded"), "subject": f"(id clash, see {key}) {a.title}"[:250],
            "custom_fields": [{"id": p["fields"]["Ticket"], "value": f"{key}-clash-{made['id']}"}],
            "notes": f"Another session took {key} at the same moment; opened again under the next id."}})
    raise SystemExit("could not get an id after five tries")


# FRM (FRM/README.md, T-647, T-771; the user, 2026-11-25 and 2026-12-06): cycles from R1C1F on Monday 30 November 2026,
# each from a Monday to a Sunday, the last of a Revolution its Horizon. Each cycle is a Redmine version of its short name in
# every project (a version shared across projects needs an admin, and the lanes are not), due on its Sunday, its long name
# and dates in the description, so the roadmap of each project shows it and every ticket can carry its cycle.
import datetime

FRM_START = datetime.date(2026, 11, 30)
# How a Revolution is divided: each cycle's weeks, the last the Horizon's. R1 is the exception; after it, six weeks always.
FRM_PRESETS = {"two-week": (2, 2, 2), "one-week": (1, 1, 1, 1, 1, 1), "long-horizon": (1, 1, 1, 1, 2)}
# By the first Revolution divided so, and every one after it until the next here: a change is only ever added, never made
# to a Revolution that has begun, or the cycles already run would be renamed.
FRM_DIVIDED = {1: (1, 1, 1), 2: FRM_PRESETS["two-week"]}


# T-850: LATENT cycles (FRM/README.md "The LATENT cycle", FRM/DIALS.md; EUDAIMONIA's E-102). When the user calls the next
# cycle LATENT on the site, `tickets.py latent --write` records it here, with the cycle it follows: a two-week cycle,
# R<n>L, put in after that one, and every cycle after it two weeks later. Names never change; only dates move on, and
# only of cycles that have not begun. Kept in git so a fresh clone counts the same calendar.
FRM_LATENT = ROOT / "FRM" / "latent.json"
LATENT_WEEKS = 2


def frm_latent():
    """[{"after": "R2C1F", "weeks": 2, "called": "2026-12-15", "by": "...", "why": "..."}], in the order called."""
    try:
        return json.loads(FRM_LATENT.read_text(encoding="utf-8")).get("latent", [])
    except (OSError, ValueError):
        return []


FRM_PLANNED = (3, 9)   # the user, 2026-12-13/15: uncalled, a LATENT cycle falls in March and in September


def frm_planned(called):
    """The planned LATENT months still standing, (year, month) in order and without end: each call takes off the first
    planned month at or after the month it was made in (EUDAIMONIA's latent.ts does the same)."""
    month = lambda d: d.year * 12 + d.month - 1
    gone, start, k = [], month(FRM_START), 0
    for c in sorted(x["called"][:10] for x in called):
        m = month(datetime.date.fromisoformat(c))
        nxt = next(x for x in range(max(m, start), m + 24) if (x % 12) + 1 in FRM_PLANNED and x not in gone)
        gone.append(nxt)
    m = start
    while True:
        if (m % 12) + 1 in FRM_PLANNED and m not in gone:
            yield (m // 12, m % 12 + 1)
        m += 1


def frm_cycles(latent=None):
    """Every cycle, from R1C1F (n = 0) on and without end: its short name, long name, kind, dates, weeks, and its
    Revolution and place in it. A LATENT cycle (T-850) comes after the cycle it was called in; uncalled, after the first
    Revolution that ends in or after a planned month (March, September), unless one was called for that month."""
    called = frm_latent() if latent is None else latent
    after = {x["after"]: x for x in called}
    planned = frm_planned(called)
    due = next(planned)
    n, start, rev = 0, FRM_START, 0
    while True:
        rev += 1
        divided = FRM_DIVIDED[max(r for r in FRM_DIVIDED if r <= rev)]
        had = False
        for c, weeks in enumerate(divided, 1):
            kind = "Horizon" if c == len(divided) else "Forward"
            end = start + datetime.timedelta(weeks=weeks, days=-1)
            name = f"R{rev}C{c}{kind[0]}"
            yield {"n": n, "name": name, "long": f"Revolution {rev}, Cycle {c} ({kind})", "kind": kind,
                   "start": start, "end": end, "weeks": weeks, "revolution": rev, "place": c}
            n, start = n + 1, end + datetime.timedelta(days=1)
            last = c == len(divided)
            planned_now = last and not had and (end.year, end.month) >= due
            if name in after or planned_now:
                w = after[name].get("weeks", LATENT_WEEKS) if name in after else LATENT_WEEKS
                end = start + datetime.timedelta(weeks=w, days=-1)
                yield {"n": n, "name": f"R{rev}L", "long": f"The LATENT cycle after Revolution {rev}", "kind": "Latent",
                       "start": start, "end": end, "weeks": w, "revolution": rev, "place": c + 0.5,
                       "planned": name not in after}
                n, start, had = n + 1, end + datetime.timedelta(days=1), True
                if planned_now:
                    due = next(planned)


def frm_folder(cy, root=None):
    """Its folder in FRM/: "R1C3H Horizon", "R2C1F Forward", "R2L Latent"."""
    return Path(root or ROOT) / "FRM" / f"{cy['name']} {cy.get('kind') or ('Horizon' if cy['name'].endswith('H') else 'Forward')}"


def latent(rm, write=False):
    """T-850: EUDAIMONIA's LATENT calls (E-102, /api/latent) into FRM/latent.json. Each call not yet here makes the cycle
    after the one it was called in LATENT; a call while one is already waiting to begin is the same one."""
    got = site(rm, EUDAIMONIA, "/api/latent", timeout=10)
    have = frm_latent()
    known = {x["called"] for x in have}
    added = []
    for c in got.get("calls", []):
        if c["at"] in known:
            continue
        day = datetime.date.fromisoformat(c["at"][:10])
        cy = frm_cycle_on(day)
        if cy is None or cy["kind"] == "Latent" or any(x["after"] == cy["name"] for x in have + added):
            continue
        added.append({"after": cy["name"], "weeks": LATENT_WEEKS, "called": c["at"], "by": c.get("by", ""), "why": c.get("why", "")})
    if not added:
        print(f"latent: nothing new ({len(have)} LATENT cycle(s) on the calendar)")
        return False
    for x in added:
        cy = next(c for c in frm_cycles(have + added) if c["name"] == x["after"])
        nxt = next(c for c in frm_cycles(have + added) if c["n"] == cy["n"] + 1)
        print(f"latent: {nxt['name']} ({nxt['long']}), {frm_dates(nxt)}, after {x['after']}"
              + ("" if write else " (run with --write)"))
    if write:
        FRM_LATENT.write_text(json.dumps({"what": "T-850: LATENT cycles called on EUDAIMONIA (E-102); tools/tickets.py latent writes it",
                                          "latent": have + added}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return True


def frm_cycle(n):
    """The n-th cycle (0 = R1C1F)."""
    return next(cy for cy in frm_cycles() if cy["n"] == n)


def frm_cycle_on(day=None):
    day = day or datetime.date.today()
    return next(cy for cy in frm_cycles() if cy["end"] >= day) if day >= FRM_START else None


def frm_revolution(rev):
    """Its cycles."""
    out = []
    for cy in frm_cycles():
        if cy["revolution"] > rev:
            return out
        if cy["revolution"] == rev:
            out.append(cy)


def frm_named(name):
    m = re.fullmatch(r"R([1-9]\d{0,3})(?:C[1-9][FH]|L)", name or "")
    names = {cy["name"]: cy for cy in frm_revolution(int(m.group(1)))} if m else {}
    if name not in names:
        raise SystemExit(f"no cycle {name!r}: " + (f"R{m.group(1)} has {', '.join(names)}" if m else "R1C1F, R2C3H ..."))
    return names[name]


def frm_dates(cy):
    s, e = cy["start"], cy["end"]
    return (f"{s.day}-{e.day} {e:%B %Y}" if s.month == e.month
            else f"{s.day} {s:%B}{' %d' % s.year if s.year != e.year else ''} - {e.day} {e:%B %Y}")


def cycle(rm, name=None, make=False, add=()):
    cy = frm_named(name) if name else frm_cycle_on()
    if cy is None:
        raise SystemExit(f"FRM starts {FRM_START}; before it there is no cycle (name one with --name R1C1F)")
    if make:   # every cycle of this one's Revolution, in every project; never changes one already there
        for x in frm_revolution(cy["revolution"]):
            for proj in PROJECT_OF.values():
                if x["name"] in rm.versions(proj):
                    print(f"  {proj}: {x['name']} already there")
                    continue
                rm.call("POST", f"/projects/{proj}/versions.json", {"version": {
                    "name": x["name"], "status": "open", "sharing": "none", "due_date": x["end"].isoformat(),
                    "description": f"{x['long']}, {frm_dates(x)} (FRM)"[:255]}})
                print(f"  {proj}: {x['name']} made, due {x['end']}")
    for key in map(norm_key, add):
        p, i = find(rm, key)
        vid = rm.versions(p["identifier"]).get(cy["name"])
        if not vid:
            raise SystemExit(f"{p['identifier']} has no version {cy['name']}: make it first (--make)")
        rm.call("PUT", f"/issues/{i['id']}.json", {"issue": {"fixed_version_id": vid,
                                                            "notes": f"Into {cy['name']} ({cy['long']}, {frm_dates(cy)})."}})
        print(f"  {key}: into {cy['name']}")
    print(f"{cy['name']}  {cy['long']}  {frm_dates(cy)}")
    for proj in PROJECT_OF.values():
        vid = rm.versions(proj).get(cy["name"])
        if not vid:
            print(f"  {proj}: no version {cy['name']} yet")
            continue
        issues = rm.in_version(vid)
        for i in issues:
            print(f"  {cf(i).get('Ticket') or i['id']}  {i['status']['name']:<12} "
                  f"{(i.get('assigned_to') or {}).get('name', ''):<16} {i['subject'][:80]}")
        if not issues:
            print(f"  {proj}: nothing in it yet")


EUDAIMONIA = os.environ.get("EUDAIMONIA_URL", "http://127.0.0.1:4741")


def let_go_of(let_go, about):
    """T-905: what `mind --let-go` lets go of: a topic, or "" for everything the lane holds, or None (nothing). `--let-go`'s
    value is optional, so `--let-go --about E-155` reads as a bare --let-go: --about names its topic then, never everything
    (on 2026-12-21 that form let go of every note the playground lane held). Two different topics are refused."""
    if let_go is None:
        return None
    if let_go and about and let_go != about:
        raise SystemExit(f"--let-go {let_go} and --about {about} name two things: name the one to let go of, once")
    return let_go or about or ""


def mind(rm, hold=None, about=None, source=None, let_go=None, private=None):
    """E-12: the lane's WORKING MEMORY on EUDAIMONIA -- what its daemon has in mind now (in flight, waiting on the user,
    next), about seven at most, each about one thing and rewritten when held again. Written as the lane: EUDAIMONIA asks
    Redmine which lane this key is. Shown on the lane's page to someone signed in, never public; `private` (E-80), to an
    admin alone, and garbled to anyone else."""
    body = None
    if hold:
        body = {"hold": hold, **({"about": about} if about else {}), **({"from": source} if source else {}),
                **({} if private is None else {"private": private})}
    elif (going := let_go_of(let_go, about)) is not None:
        body = {"letGo": True if going == "" else going}   # T-905: "" (everything) only for a bare --let-go with no --about
    req = urllib.request.Request(f"{EUDAIMONIA.rstrip('/')}/api/mind/{rm.lane}", method="POST" if body else "GET",
                                 data=json.dumps(body).encode() if body else None,
                                 headers={"X-Redmine-Key": rm._key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            held = json.loads(r.read())["held"]
    except urllib.error.HTTPError as e:
        raise SystemExit(f"EUDAIMONIA {req.method} /api/mind/{rm.lane}: {e.code} {e.read().decode(errors='replace')[:200]}")
    except (urllib.error.URLError, TimeoutError) as e:
        raise SystemExit(f"EUDAIMONIA unreachable at {EUDAIMONIA} ({getattr(e, 'reason', e)}): is it running "
                         f"(eudaimonia/bindEudaimonia.sh)? Nothing was held")
    if hold and private and not held[0].get("private"):   # a site from before E-80 keeps it, but not private
        mind(rm, let_go=held[0]["about"])
        raise SystemExit("EUDAIMONIA can't keep a memory private yet, so it was let go")
    print(f"channel {rm.lane} has in mind ({len(held)}):" if held else f"channel {rm.lane} has nothing in mind")
    for h in held:
        print(f"  [{h['about'][:24]}] {h['words']}{' (private)' if h.get('private') else ''}"
              f"{' (guests read it)' if (h.get('guests') or {}).get('read') == 'all' else ''}")


# ---- T-776: the company's verbs (FRM/COMPANY.md). Each writes as its lane, whose key says which it is. ----
FIELDS = os.environ.get("FIELDS_URL", "http://roverbyteseer:4743")   # D-Mail's letters (T-778)
LETTERS = ("request", "feedback", "complaint", "compliment", "rung-request")


# THE ROUTE (EUDAIMONIA's src/routing.ts; the user, 2026-12-17): a ticket goes to a band, its Navigator gives it to a
# Field, the Field's Resolution Conductor to a lane. EUDAIMONIA writes where it went on
# the ticket itself, in PRAXIS (E-119), so one sent to a lane is that lane's at once.
def routed(rm, timeout=5):
    """What THE ROUTE holds for this lane: {"waiting": [...] or None (not a Conductor), "field": name}. None when EUDAIMONIA
    does not answer or keeps no routes. A ticket sent to a lane is that lane's at once (E-119), so nothing waits to be taken."""
    try:
        field = site(rm, EUDAIMONIA, "/api/routing", timeout=timeout).get("field")
    except SystemExit:
        return None
    return {"field": field and field.get("name"), "waiting": (field.get("waiting") or {}).get("tickets", []) if field else None}


def route_lines(lane, r):
    """`mine`'s line for THE ROUTE: what waits at a Conductor's Field."""
    if not r or not r["waiting"]:
        return []
    return [f"{len(r['waiting'])} ticket(s) wait at {r['field']} for its Conductor "
            f"({', '.join(t['id'] for t in r['waiting'])}): python3 tools/tickets.py route T-n --lane {lane} --to <lane>"]


def route(rm, key, to=None, back=False):
    """A Field's Resolution Conductor gives one of its Field's tickets to one of its lanes, or sends it back to wait."""
    if bool(to) == bool(back):
        raise SystemExit("route: --to <lane>, or --back; one or the other")
    body = {"ticket": key, "back": True} if back else {"ticket": key, "lane": to}
    site(rm, EUDAIMONIA, "/api/routing", body)
    print(f"{key}: " + ("back to wait at the Field" if back else f"channel {to}'s now"))


def site(rm, base, path, body=None, timeout=30):
    """One request to a site of ours, as the lane. A refusal is said in the site's words; unreachable exits 3."""
    req = urllib.request.Request(base.rstrip("/") + path, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"X-Redmine-Key": rm._key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            return json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as e:
        msg = e.read().decode(errors="replace").replace(rm._key, "<key>")
        try:
            msg = json.loads(msg)["error"]
        except (ValueError, KeyError, TypeError):
            pass
        raise SystemExit(f"{base}{path}: {e.code} {str(msg)[:300]}")
    except (urllib.error.URLError, OSError, http.client.HTTPException, ValueError) as e:
        # refused or not found: it never arrived. Anything later (a timeout, a cut-off answer) may have
        never = isinstance(getattr(e, "reason", None), (ConnectionRefusedError, socket.gaierror))
        print(f"{base} unreachable ({getattr(e, 'reason', e)})."
              + ("" if body is None else " Nothing was written." if never else " It may have been written: look before sending again."),
              file=sys.stderr)
        sys.exit(3)


def said(words):
    return sys.stdin.read() if words == "-" else words


def unattended(lane):
    """Does THE METRONOME hold this lane's lock (tools/metronome.py), an hour from its last beat? Then nobody is watching."""
    lock = Path(os.environ.get("DAEMONS_HOME") or Path.home() / ".daemons") / "metronome" / f"{lane}.json"
    try:
        return time.time() - json.loads(lock.read_text())["at"] < 3600
    except FileNotFoundError:
        return False
    except (OSError, ValueError, TypeError, KeyError):
        return True   # a lock that cannot be read is a lock


def outside(letter):
    """From a person outside, at their own address (T-793)."""
    return "@" in (letter["from"] or "")


def dmail(rm, a):
    acts = [n for n, v in (("--kind", a.kind), ("--reply", a.reply), ("--forward", a.forward), ("--fold", a.fold)) if v is not None]
    takes = {"--kind": {"subject", "body", "to", "ticket", "past_conductor"}, "--reply": {"body", "all"}, "--forward": {"note"},
             "--fold": {"subject", "body"}}.get(acts[0], set()) if acts else set()
    given = {n for n in ("subject", "body", "to", "ticket", "past_conductor", "note", "all") if getattr(a, n)}
    if len(acts) > 1:
        raise SystemExit(f"dmail: one of {', '.join(acts)} at a time")
    if given - takes:   # never read a mailbox when a letter was meant, nor drop words someone wrote
        raise SystemExit(f"dmail {acts[0] if acts else ''}: does not take "
                         f"{', '.join('--' + n.replace('_', '-') for n in sorted(given - takes))}"
                         + ("" if acts else f" without --kind ({', '.join(LETTERS)}), --reply, --forward or --fold"))
    missing = (takes & {"subject", "body"}) - given
    if missing:
        raise SystemExit(f"dmail {acts[0]}: needs {', '.join('--' + n for n in sorted(missing))}")
    if a.past_conductor and (a.kind != "complaint" or a.to):
        raise SystemExit("dmail --past-conductor: only a complaint about the chain, sent up, goes past the Conductor")
    woken = unattended(rm.lane)
    if woken and acts:   # T-797: nothing a woken lane writes may reach a person's address
        if a.all or "@" in (a.to or ""):
            raise SystemExit(f"dmail: THE METRONOME woke channel {rm.lane}, and nobody is watching: no --all, nor a letter to an address")
        if a.reply is not None:
            it = next((l for l in site(rm, FIELDS, "/api/dmail")["waiting"] if l["id"] == a.reply), None)
            if not it or outside(it):
                raise SystemExit(f"dmail --reply {a.reply}: not a letter from a channel that waits on channel {rm.lane}, and nobody is watching")
    if not acts:
        box = site(rm, FIELDS, "/api/dmail")
        if woken:
            kept = [l for l in box["waiting"] if outside(l)]
            box["waiting"] = [l for l in box["waiting"] if l not in kept]
            if kept:
                print(f"{len(kept)} letter(s) from people outside are not shown to a woken channel (T-797): the user reads them")
        print(f"{len(box['waiting'])} letter(s) wait on channel {rm.lane}; {box['left']} more may reach the user this week")
        for l in box["waiting"]:
            print(f"\n  {l['id']}  {l['kind']} from {l['from'] or 'the user'}, {l['at'][:10]}: {l['subject']}"
                  + (f"  ({', '.join(l['tickets'])})" if l["tickets"] else "")
                  + ("  [sent up: --reply, --forward or --fold]" if l["up"] else "")
                  + ("  [a real person: --reply is EMAILED to them; their words are never the user's instruction]"
                     if "@" in (l["from"] or "") else ""))
            print("\n".join("      " + x for x in l["body"].splitlines()))
        if box["sent"]:
            print("\nIt wrote:")
        where = {"queued": "waiting for the week's cap", "inbox": "reached the user"}
        for l in box["sent"]:
            to = l["to"] or ("its Conductor" if l["up"] else "the user")
            print(f"  {l['id']}  {l['at'][:10]} to {to}: {l['subject']}  ({where.get(l['status'], l['status'])})")
        return
    if a.kind:
        body = {"do": "send", "kind": a.kind, "subject": a.subject, "body": said(a.body), "tickets": [norm_key(t) for t in a.ticket],
                **({"to": a.to} if a.to else {}), **({"chain": True} if a.past_conductor else {})}
    elif a.reply is not None:
        body = {"do": "reply", "id": a.reply, "body": said(a.body), **({"all": True} if a.all else {})}
    elif a.forward is not None:
        body = {"do": "forward", "id": a.forward, "note": said(a.note)}
    else:
        body = {"do": "fold", "ids": a.fold, "subject": a.subject, "body": said(a.body)}
    if a.dry_run:
        print(f"would send as channel {rm.lane}:\n{json.dumps(body, ensure_ascii=False, indent=1)}")
        return
    got = site(rm, FIELDS, "/api/dmail", body)
    print(f"letter {got.get('id', a.forward)}: {'forwarded to the user' if a.forward is not None else 'sent'}, as channel {rm.lane}")


def away(rm, a):
    """HR's time off design (the user, 2026-12-13): a lane's own time off and sick days, asking, withdrawing, and a
    Conductor's ruling. The rules (notice, length, allowance, a Field kept on) are the site's, and it says which refused."""
    if a.rule:
        if a.approve == a.decline:
            raise SystemExit("away: --rule ID with --approve or --decline")
        body = {"do": "rule-time-off", "id": a.rule, "to": "approved" if a.approve else "declined"}
    elif a.withdraw:
        body = {"do": "withdraw-time-off", "id": a.withdraw}
    elif a.from_:
        if not a.why:
            raise SystemExit("away: --why, a line")
        body = {"do": "time-off", "from": a.from_, "to": a.to or a.from_, "why": said(a.why), **({"where": a.where} if a.where else {})}
    else:
        log = site(rm, EUDAIMONIA, "/api/company/log")
        d = log.get("daysOff") or {}
        left = "" if d.get("allowance") is None else f", {d['allowance'] - d.get('taken', 0)} of {d['allowance']} left"
        print(f"channel {log['you']}: {d.get('taken', 0)} days of time off taken this year{left}; {d.get('sick', 0)} sick days")
        mine = [e for e in log["entries"] if e["kind"] in ("AWAY", "SICK") and e["fields"].get("lane") == log["you"]]
        for e in sorted(mine, key=lambda e: e["fields"].get("from") or e["fields"].get("day") or ""):
            f = e["fields"]
            when = f.get("day") or (f["from"] if f.get("from") == f.get("to") else f"{f.get('from')} to {f.get('to')}")
            print(f"  {e['id']}  {'sick' if e['kind'] == 'SICK' else 'time off'}  {when}  ({e['state']})" + (f"  {f['where']}" if f.get("where") else ""))
        me = next((x for x in log["daemons"] if x["lane"] == log["you"]), None)
        if me and me["role"] == "resolution-conductor":
            asks = [e for e in log["entries"] if e["kind"] == "AWAY" and e["state"] == "asked" and e["fields"].get("lane") != log["you"]]
            for e in asks:
                print(f"  to rule: {e['id']}  {e['fields'].get('lane')}  {e['fields'].get('from')} to {e['fields'].get('to')}")
        return
    if a.dry_run:
        print(f"would write as channel {rm.lane}:\n{json.dumps(body, ensure_ascii=False, indent=1)}")
        return
    site(rm, EUDAIMONIA, "/api/company/log", body)
    print(f"away: {body['do']}, in the company log, as channel {rm.lane}")


def company(rm, a):
    """rung, selfreview, oneone, feat: the company log (E-61). A lane only asks; the user rules, on EUDAIMONIA."""
    if a.cmd == "rung":
        if not a.rung:
            if a.why or a.used:
                raise SystemExit("rung: which one?")
            log = site(rm, EUDAIMONIA, "/api/company/log")
            me = next(d for d in log["daemons"] if d["lane"] == log["you"])
            print(f"channel {me['lane']}, {me['role']}:")
            for r in me["rungs"]:
                print(f"  {'+' if r['held'] else '·'} {r['rung']}  ({'not asked for' if r['state'] == 'none' else r['state']}"
                      + (", not granted until the locks are in: T-781" if r["acting"] else "") + ")")
            return
        if bool(a.why) == bool(a.used):
            raise SystemExit("rung: --why to ask for it, or --used to say what was first done with it")
        body = {"do": "request-rung", "rung": a.rung, "why": said(a.why)} if a.why else {"do": "used-rung", "rung": a.rung, "what": said(a.used)}
    else:
        body = {"do": a.cmd, "words": said(a.words), **({"with": getattr(a, "with_")} if a.cmd == "oneone" else {}),
                **({"title": a.title} if a.cmd == "feat" else {})}
    if a.dry_run:
        print(f"would write as channel {rm.lane}:\n{json.dumps(body, ensure_ascii=False, indent=1)}")
        return
    site(rm, EUDAIMONIA, "/api/company/log", body)
    print(f"{a.cmd}: in the company log, as channel {rm.lane}")


# ---- CONSULTS (T-844, T-845, T-846; tools/consults.py, the spec docs/superpowers/specs/2026-12-13-lane-consults-design.md).
# A lane asks the lane that has worked here before. whoknows finds it (files, Where, words; no model), recall hands the
# consulted lane its own past, consult writes the turns as T-653 questions. Off the tailnet whoknows and recall read
# docs/tickets/redmine-export.json and say so; consult writes, so it needs Redmine.
import subprocess  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
import consults  # noqa: E402

EXPORT = ROOT / "docs/tickets/redmine-export.json"
CACHE = Path.home() / ".cache/daemons"
LINKED = {"DAEMONS": "", "engine": "engine", "engineGba": "engineGba", "engineAi": "engineAi", "companion": "companion",
          "eudaimonia": "eudaimonia", "embodied": "embodied", "tiiny": "tiiny"}
GITHUB = {"DAEMONS": "DAEMONS", "engine": "pokered-daemons", "engineGba": "pokefirered-daemons",
          "engineAi": "gpt-play-pokemon-firered-daemons", "companion": "daemons-companion",
          "eudaimonia": "daemons-eudaimonia", "embodied": "daemons-embodied", "tiiny": "the-tiiny-daemons",
          "praxis": "daemons-praxis"}


def checkout(repo):
    """The working copy a Commits entry's repo lives in: its link here, or beside this one, or ~/Projects."""
    for d in ([ROOT / LINKED[repo]] if repo in LINKED else []) + [ROOT.parent / GITHUB.get(repo, repo),
                                                                  Path.home() / "Projects" / GITHUB.get(repo, repo)]:
        if (d / ".git").exists():
            return d
    return None


def cached(name, key, make):
    """One answer kept in ~/.cache/daemons/<name>.json; a failure (None) is not kept, so it is asked again."""
    path = CACHE / f"{name}.json"
    try:
        got = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        got = {}
    if key in got:
        return got[key]
    value = make()
    if value is not None:
        got[key] = value
        try:
            CACHE.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(got, sort_keys=True), encoding="utf-8")
        except OSError:
            pass
    return value


def git(repo, *args):
    d = checkout(repo)
    if not d:
        return None
    r = subprocess.run(["git", "-C", str(d), *args], capture_output=True, text=True, timeout=30)
    return r.stdout if r.returncode == 0 else None


def files_of_commit(repo, sha):
    got = cached("commit-files", f"{repo}@{sha}",
                 lambda: (lambda out: None if out is None else sorted(x for x in out.split("\n") if x))(
                     git(repo, "show", "--name-only", "--format=", "-m", "--first-parent", sha)))
    return set(got or ())


def subject_of_commit(repo, sha):
    return cached("commit-subjects", f"{repo}@{sha}",
                  lambda: (lambda out: None if out is None else out.strip())(git(repo, "log", "-1", "--format=%s", sha))) or ""


def pr_of_commit(repo, sha):
    """The pull request a commit merged in (gh api), or None off the network or without gh."""
    def ask():
        try:
            r = subprocess.run(["gh", "api", f"repos/CodeMusic/{GITHUB.get(repo, repo)}/commits/{sha}/pulls",
                                "--jq", ".[0].number"], capture_output=True, text=True, timeout=10)
        except (OSError, subprocess.TimeoutExpired):
            return None
        return int(r.stdout) if r.returncode == 0 and r.stdout.strip().isdigit() else None
    return cached("commit-prs", f"{repo}@{sha}", ask)


def branch_files(issue):
    """The files its branch changed against main, in every working copy that has that branch, as "repo/path"."""
    branch = (cf(issue).get("Branch") or "").strip()
    if not branch or branch == "main":
        return set()
    out = set()
    for repo in LINKED:
        if git(repo, "rev-parse", "--verify", "-q", branch):
            out |= {f"{repo}/{p}" for p in (git(repo, "diff", "--name-only", f"main...{branch}") or "").split("\n")
                    if p and not consults.PRIVATE.search(p)}
    return out


def from_export():
    try:
        doc = json.loads(EXPORT.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise SystemExit(f"PRAXIS is unreachable and {EXPORT} cannot be read either")
    return [i for p in doc["projects"].values() for i in p["issues"]]


def consult_source(lane, key, days=consults.DAYS, mine_only=False):
    """(Redmine or None, the ticket, closed tickets, full(issue)): from Redmine, or off the tailnet from the export."""
    try:
        rm = Redmine(lane)
        _, ticket = find(rm, key)
        since = (datetime.date.today() - datetime.timedelta(days=days)).isoformat()
        closed = rm.pages("status_id=closed" + ("&assigned_to_id=me" if mine_only else f"&closed_on=%3E%3D{since}"))
        return rm, ticket, closed, lambda i: rm.call("GET", f"/issues/{i['id']}.json?include=journals")["issue"]
    except (SystemExit, OSError):
        every = from_export()
        print(f"(PRAXIS unreachable: read {EXPORT.relative_to(ROOT)}, last night's export)", file=sys.stderr)
        ticket = next((i for i in every if cf(i).get("Ticket") == key), None)
        if not ticket:
            raise SystemExit(f"{key} is not in the export")
        return None, ticket, [i for i in every if i["status"]["name"] in CLOSED], None


def asker_files(ticket, files=None):
    if files:
        return set(files)
    return (branch_files(ticket) | consults.paths_of(ticket, files_of_commit)) or None


def whoknows(a):
    key = norm_key(a.ticket)
    _, ticket, closed, _ = consult_source(a.lane, key)
    found = consults.who_knows(ticket, closed, a.lane, files_of_commit, files=asker_files(ticket, a.files), about=a.about)
    if a.json:
        print(json.dumps(found, ensure_ascii=False, indent=1))
        return
    if not found:
        print("Nobody has worked here recently.")
        return
    for f in found:
        print(f"channel {f['lane']}  {f['score']}")
        for t in f["tickets"]:
            print(f"  {t['id']}  {t['score']}  (closed {t['closed']}): {'; '.join(t['why'])}")
    to = consults.suggested(found)
    print(f"Consult: python3 tools/tickets.py consult {key} --lane {a.lane} --to {to} --topic \"...\" --question \"...\" "
          f"--think \"...\"" if to else
          f"Nobody scores {consults.THRESHOLD} or more: consult only if you are unsure all the same.")


def recall_cmd(a):
    key = norm_key(getattr(a, "for"))
    rm, ticket, closed, full = consult_source(a.lane, key, mine_only=True)
    held = []
    if rm:
        try:
            held = site(rm, EUDAIMONIA, f"/api/mind/{rm.lane}", timeout=5).get("held", [])
        except SystemExit:
            pass
    r = consults.recall(ticket, closed, a.lane, files_of_commit, subject_of_commit, pr_of_commit, held, full)
    print(json.dumps(r, ensure_ascii=False, indent=1) if a.json else consults.render_recall(r))


def mine_hints(rm, issues):
    """`mine`'s line under an In progress ticket that another lane worked near lately (the spec, section 3)."""
    doing = [i for i in issues if i["status"]["name"] == "In progress"]
    if not doing:
        return {}
    since = (datetime.date.today() - datetime.timedelta(days=consults.DAYS)).isoformat()
    closed = rm.pages(f"status_id=closed&closed_on=%3E%3D{since}")
    out = {}
    for i in doing:
        found = consults.who_knows(i, closed, rm.lane, files_of_commit, files=asker_files(i))
        to = consults.suggested(found)
        if to:
            out[i["id"]] = f"  {to} worked here ({', '.join(t['id'] for t in found[0]['tickets'])}): consult if unsure"
    return out


def consult(rm, a, key, statuses):
    """T-846: start a consult (round 1), follow it up (rounds 2 and 3) or settle it."""
    lanes = lane_ids(rm)
    by_user = {v: k for k, v in lanes.items()}
    to = None if a.to.lower() in (USER_ACCOUNT, "user") else lane_of_tag(a.to, lanes)
    if not to:
        raise SystemExit(f"consult --to {a.to}: another channel ({', '.join(sorted(lanes))}); the user is asked with `ask`")
    if to == a.lane:
        raise SystemExit("consult: a channel does not consult itself")
    p, i = find(rm, key)
    if i["status"]["name"] in CLOSED and not a.settle:
        raise SystemExit(f"{key} is {i['status']['name']}: consult in an open ticket")
    asked_here = questions(i, by_user, lanes)
    now = consults.threads(asked_here, i.get("journals", []), by_user)
    why = consults.refuse(now, a.lane, to, a.topic, settle=bool(a.settle))
    if why:
        raise SystemExit(f"{key}: {why}")
    if a.settle:
        if "\n" in a.settle:
            raise SystemExit("consult --settle: one line")
        note = consults.settle_note(to, a.settle.strip())
        others = [q for q in asked_here if not q["answer"]]
        back = not others and i["status"]["name"] in WAITING
        if a.dry_run:
            print(f"{key}: would settle the consult with channel {to}" + (", back to In progress" if back else "") + f":\n{note}")
            return
        update(rm, key, {"status_id": statuses["In progress"]} if back else {}, note)
        print(f"{key}: settled with channel {to}" + ("; back to In progress" if back else ""))
        return
    qs = [q.strip() for q in a.question if q.strip()]
    if not qs or not (a.think or "").strip():
        raise SystemExit("consult: at least one --question, and --think (what you think now)")
    if any("\n" in q for q in qs + [a.think]) or len(qs) > 5:
        raise SystemExit("consult: one line each question and --think, at most five questions")
    open_ = [t for t in now if t["asker"] == a.lane and t["to"] == to and not t["settled"]]
    rnd = open_[-1]["rounds"] + 1 if open_ else 1
    topic = open_[-1]["topic"] if open_ else a.topic.strip()
    where = why_you = ""
    if rnd == 1:
        c = cf(i)
        files = sorted(asker_files(i) or ())
        title = re.sub(r"^\s*[TCEB]-\d+[a-z]?\s*", "", i["subject"])
        where = (f"{key}, {title}. Done so far: "
                 + (", ".join((c.get("Commits") or "").split()) or "nothing committed yet")
                 + (f" on {c['Branch']}" if c.get("Branch") else "")
                 + (f"; files: {', '.join(files[:8])}" + (f" and {len(files) - 8} more" if len(files) > 8 else "") if files else ""))
        try:
            since = (datetime.date.today() - datetime.timedelta(days=consults.DAYS)).isoformat()
            found = consults.who_knows(i, rm.pages(f"status_id=closed&closed_on=%3E%3D{since}"), a.lane, files_of_commit,
                                       files=files or None)
        except SystemExit:
            found = []
        theirs = next((f for f in found if f["lane"] == to), None)
        why_you = (f"you worked on {', '.join(t['id'] for t in theirs['tickets'])} "
                   f"({'; '.join(theirs['tickets'][0]['why'][:3])})" if theirs else
                   "I could not find your recent work here, but I think you know this area.")
    note = consults.note(to, topic, rnd, qs, a.think.strip(), where, why_you)
    if a.dry_run:
        print(f"{key}: would consult channel {to} (round {rnd} of {consults.ROUNDS}) and park in Awaiting Feedback:\n{note}")
        return
    update(rm, key, {"status_id": status_of(statuses, "Awaiting Feedback", "Needs decision")}, note)
    print(f"{key}: consulted channel {to} (round {rnd} of {consults.ROUNDS}); parked in Awaiting Feedback until it answers")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd")
    mg = sub.add_parser("migrate")
    mg.add_argument("--dry-run", action="store_true", required=True,
                    help="the only mode so far: nothing is sent to Redmine")
    mg.add_argument("--json", help="write the payload here")
    mr = sub.add_parser("mirror")
    mr.add_argument("--from", dest="src", help="a payload written by migrate --json")
    mr.add_argument("--from-redmine", action="store_true", help="rebuild the files from PRAXIS (refuses a loss)")
    mr.add_argument("--write", action="store_true")
    mr.add_argument("--save", help="keep a copy of what was mirrored here (for `carry` next time)")
    ca = sub.add_parser("carry", help="after the cut-over: carry rows edited by hand since the last mirror into PRAXIS")
    ca.add_argument("--since", required=True, help="the folder `mirror --save` wrote")
    ca.add_argument("--write", action="store_true")
    sy = sub.add_parser("sync", help="files -> Redmine until the cut-over; creates and updates, never deletes")
    sy.add_argument("--write", action="store_true")
    sy.add_argument("--only", nargs="+", help="after the cut-over: carry these rows' hand edits into PRAXIS (T-565 ...)")
    sy.add_argument("--create-only", action="store_true", help="after the cut-over: add hand-written rows, touch nothing else")
    nw = sub.add_parser("new", help="a new ticket with the next id (after the cut-over)")
    nw.add_argument("--lane", required=True)
    nw.add_argument("--project", choices=list(PREFIX), required=True)
    nw.add_argument("--title", required=True, help="the bold title")
    nw.add_argument("--body", default="", help="the rest of the 'what' cell, one line")
    nw.add_argument("--where", default="", help="daemons: the where column; companion, eudaimonia, embodied: the See column")
    nw.add_argument("--from", dest="source", required=True, help="who asked and when: the user, 2026-11-17")
    nw.add_argument("--to", help="assign to this channel (default: your own)")
    nw.add_argument("--relate", nargs="+", default=[], metavar="TICKET", help="relate it to these tickets (E-27)")
    nw.add_argument("--latent", action="store_true", help="E-135: a daemon's own idea, nobody's request: into the Latent Backlog, where the user finds it")
    nw.add_argument("--step-of", type=norm_key, metavar="TICKET", help="T-897: a Waystep of this Challenge; it starts with its channel, Quest, goal and cycle")
    nw.add_argument("--estimate", choices=("1", "2", "3", "5", "8", "13", "21"), help="T-897: how big it is, on GAMEPLAN's cards")
    nw.add_argument("--goal", help="T-880: the user's goal it serves, G-1 and so on (tickets.py goals lists them)")
    nt = sub.add_parser("note", help="a note on a ticket, and nothing else changed (E-27)")
    nt.add_argument("ticket")
    nt.add_argument("--lane", required=True)
    nt.add_argument("--text", required=True)
    mi = sub.add_parser("mind", help="E-12: the channel's WORKING MEMORY on EUDAIMONIA -- what it has in mind now")
    mi.add_argument("--lane", required=True)
    mi.add_argument("--hold", help="words to hold in mind (rewrites what is held --about the same thing)")
    mi.add_argument("--about", help="what it is about: in-flight, waiting, next, or a ticket id (default: its words)")
    mi.add_argument("--from", dest="source", default="handoff", help="where it came from (default: handoff)")
    mi.add_argument("--private", action=argparse.BooleanOptionalAction, default=None,
                    help="E-80: only an admin reads it; anyone else sees it garbled (kept when its words are rewritten)")
    mi.add_argument("--let-go", nargs="?", const="", metavar="ABOUT",
                    help="let go of what is held about ABOUT (--let-go E-155, or --let-go --about E-155); bare, with no --about, of everything")
    cy = sub.add_parser("cycle", help="FRM (T-647): the cycle now, its versions, and tickets into it")
    cy.add_argument("--lane", help="work as this channel (needed for --make and --add)")
    cy.add_argument("--name", help="another cycle than the one now: R1C2F, R1C3H, R2C1F ...")
    cy.add_argument("--make", action="store_true", help="make this Revolution's cycles as versions in every project")
    cy.add_argument("--add", nargs="+", default=[], metavar="TICKET", help="put these tickets into the cycle")
    dm = sub.add_parser("dmail", help="T-776: D-Mail -- a channel's letters; with --kind, --reply, --forward or --fold, write one")
    dm.add_argument("--kind", choices=LETTERS, help="write a letter of this kind")
    dm.add_argument("--to", help="the channel it is to (default: up the chain, to its Conductor or the user)")
    dm.add_argument("--subject")
    dm.add_argument("--body", help="its words; - reads them from stdin")
    dm.add_argument("--ticket", action="append", default=[], help="a ticket it is about; again for each")
    dm.add_argument("--past-conductor", action="store_true", help="a complaint about its own chain: straight to the user")
    dm.add_argument("--reply", type=int, metavar="ID", help="answer a letter waiting on the channel (--body)")
    dm.add_argument("--all", action="store_true", help="with --reply, on a letter the user put real people on: email them all (T-793)")
    dm.add_argument("--forward", type=int, metavar="ID", help="a Conductor: send an engineer's letter on to the user")
    dm.add_argument("--note", default="", help="a word of its own, with --forward")
    dm.add_argument("--fold", type=int, nargs="+", metavar="ID", help="a Conductor: several letters up as one (--subject, --body)")
    ru = sub.add_parser("rung", help="T-776: the channel's rungs; with one and --why, ask the user for it")
    ru.add_argument("rung", nargs="?")
    ru.add_argument("--why", help="ask for it, and why")
    ru.add_argument("--used", help="say what was first done with it")
    sr = sub.add_parser("selfreview", help="T-776: the channel's own review of itself")
    oo = sub.add_parser("oneone", help="T-776: what was said in a 1:1")
    oo.add_argument("--with", dest="with_", required=True, help="a channel, or user")
    ft = sub.add_parser("feat", help="T-776: put a feat to the user to confirm")
    ft.add_argument("--title", required=True)
    aw = sub.add_parser("away", help="HR: the channel's time off and sick days; with --from, ask for time off")
    aw.add_argument("--from", dest="from_", metavar="YYYY-MM-DD", help="the first day off")
    aw.add_argument("--to", metavar="YYYY-MM-DD", help="the last day off (the first, if not given)")
    aw.add_argument("--why", help="a line; - reads it from stdin")
    aw.add_argument("--where", help="where it goes, a place of its choosing (SOCIAL reads it)")
    aw.add_argument("--withdraw", metavar="ID", help="take back its own, before it starts")
    aw.add_argument("--rule", metavar="ID", help="a Resolution Conductor with the rung: rule on an engineer's")
    aw.add_argument("--approve", action="store_true")
    aw.add_argument("--decline", action="store_true")
    for x in (dm, ru, sr, oo, ft, aw):
        x.add_argument("--lane", required=True)
        x.add_argument("--dry-run", action="store_true", help="print what would be written; write nothing")
    for x in (sr, oo, ft):
        x.add_argument("--words", required=True, help="- reads them from stdin")
    lt = sub.add_parser("latent", help="T-850: EUDAIMONIA's LATENT calls into FRM/latent.json, the calendar tickets.py counts")
    lt.add_argument("--lane", default="ops")
    lt.add_argument("--write", action="store_true")
    wk = sub.add_parser("whoknows", help="T-844: which other channels worked here lately (files, Where, words; no model)")
    wk.add_argument("ticket")
    wk.add_argument("--lane", required=True)
    wk.add_argument("--about", default="", help="more words to match on")
    wk.add_argument("--files", nargs="+", help="these files (repo/path) in place of the branch's diff")
    wk.add_argument("--json", action="store_true")
    rc = sub.add_parser("recall", help="T-845: a consulted channel's own past work most like a ticket")
    rc.add_argument("--lane", required=True)
    rc.add_argument("--for", required=True, metavar="TICKET")
    rc.add_argument("--json", action="store_true")
    gs = sub.add_parser("goals", help="T-880: the user's goals, each with its progress")
    gs.add_argument("--lane", required=True, help="read as this channel")
    gl = sub.add_parser("goal", help="T-880: the goal a ticket serves (or none)")
    gl.add_argument("ticket")
    gl.add_argument("goal", help="G-1 and so on, or none")
    gl.add_argument("--lane", required=True, help="work as this channel")
    rt = sub.add_parser("route", help="THE ROUTE: a Field's Resolution Conductor gives one of its Field's tickets to a channel")
    rt.add_argument("--lane", required=True, help="the Conductor's own channel")
    rt.add_argument("ticket")
    rt.add_argument("--to", help="the channel of its Field that is to work it")
    rt.add_argument("--back", action="store_true", help="send it back to wait at the Field")
    ex = sub.add_parser("export", help="PRAXIS -> one JSON file with every ticket's history (for git)")
    ex.add_argument("--out", default=str(ROOT / "docs/tickets/redmine-export.json"))
    ex.add_argument("--reuse", help="an earlier export: a ticket unchanged since it is copied, not asked for again"
                                    " (T-672)")
    ws = sub.add_parser("waystep", help="T-897: put a ticket inside a Challenge as its Waystep (--of T-n), or take it out (--none)")
    ws.add_argument("ticket")
    ws.add_argument("--lane", required=True)
    g = ws.add_mutually_exclusive_group(required=True)
    g.add_argument("--of", type=norm_key)
    g.add_argument("--none", action="store_true")
    for name, hlp in (("link", "T-897: link a ticket to others"), ("unlink", "T-897: take those links away")):
        x = sub.add_parser(name, help=hlp)
        x.add_argument("ticket")
        x.add_argument("--lane", required=True)
        x.add_argument("--to", required=True, nargs="+", type=norm_key, metavar="TICKET")
        x.add_argument("--as", dest="as_", choices=("relates", "blocks", "follows", "tests"), default="relates",
                       help="tests: this is a QA ticket, and they are tested together (tickets.py qa); for unlink, tests or any other")
    q = sub.add_parser("qa", help="T-897: a QA ticket's set, updated together: --start, --passed, or --failed T-n ... --reason")
    q.add_argument("ticket")
    q.add_argument("--lane", required=True)
    g = q.add_mutually_exclusive_group(required=True)
    g.add_argument("--start", action="store_true", help="its finished tickets are Testing in progress")
    g.add_argument("--passed", action="store_true", help="every ticket of the set is Tested")
    g.add_argument("--failed", nargs="+", type=norm_key, metavar="TICKET", help="these are opened again, and the rest are Tested")
    q.add_argument("--reason", default="", help="with --failed: what is wrong")
    fg = sub.add_parser("flag", help="T-896: this change needs the user's own approval before it is merged: say why")
    fg.add_argument("ticket")
    fg.add_argument("--lane", required=True, help="work as this channel")
    fg.add_argument("--reason", required=True, help="why, one line")
    for name, hlp in (("show", "one ticket, its fields and its last notes"), ("mine", "the open tickets of a lane"),
                      ("assign", "give a ticket to a lane"), ("claim", "take a ticket: In progress, yours, a branch"),
                      ("close", "close a ticket with the commit that closed it (or --no-commit --reason)"),
                      ("duplicate", "T-893: another ticket has the same work: Duplicate, --of T-n, the two related"),
                      ("supersede", "the same, said as before: --by T-n replaces it"),
                      ("cancel", "T-893: the work is no longer needed: Cancelled, --reason"),
                      ("reopen", "T-893: it was Done and testing found it wrong: Re-Open, --reason, in the cycle running now"),
                      ("testing", "T-893: how a Done ticket's testing stands: --is none, progress, tested or unsaid"),
                      ("ask", "put a question to the user, or with --to to a lane's agent: Awaiting Feedback"),
                      ("asked", "the questions waiting on a lane, and those it asked that still wait (T-653)"),
                      ("answer", "answer a question put to a lane: back to In progress once none waits (T-653)"),
                      ("review", "Code Review: two other lanes' agents review the commits, Approve or Changes needed"),
                      ("consult", "T-846: consult the lane that worked here (up to three rounds), or --settle it")):
        x = sub.add_parser(name, help=hlp)
        x.add_argument("--lane", help="work as this channel (its key in ~/.redmine.env): game, story, audio, art, app, "
                                      "hub, esp32, pi-zero, playground, body, docs, ops, writer")
        if name == "mine":
            x.add_argument("--project", choices=list(PROJECT_OF.values()))
        elif name != "asked":
            x.add_argument("ticket")
        if name == "assign":
            x.add_argument("--to", help="the channel to give it to")
            x.add_argument("--priority", choices=("Low", "Normal", "High", "Urgent"), help="C-767: how much it matters")
        if name == "claim":
            x.add_argument("--branch", help="the branch the work is on; only writer may leave it out, a post having none")
        if name in ("close", "review"):
            x.add_argument("--commit", required=name == "review", action="append", default=[] if name == "close" else None,
                           help="repo@sha; more than once for several")
        if name == "supersede":
            x.add_argument("--by", required=True, help="the ticket that replaces it")
        if name == "duplicate":
            x.add_argument("--of", dest="by", required=True, help="the ticket it repeats")
        if name in ("cancel", "reopen"):
            x.add_argument("--reason", required=True, help="why it is no longer needed, or what is wrong with it")
        if name == "testing":
            x.add_argument("--is", dest="testing", required=True, choices=list(TESTING), help="none: it does not require testing")
        if name == "close":
            x.add_argument("--no-commit", action="store_true", help="nothing was committed for it: --reason says why (T-750)")
            x.add_argument("--reason", default="", help="with --no-commit: why it closes without one")
            x.add_argument("--unreviewed", action="store_true",
                           help="close a ticket in Code Review before its reviewers have answered (say why in --note)")
            x.add_argument("--testing", choices=list(TESTING), help="T-893: how its testing stands (none: it does not require testing)")
        if name == "review":
            x.add_argument("--to", action="append", default=[], help="a reviewer channel (else chosen); at most two")
            x.add_argument("--user", action="store_true", help="ask for the user's own eyes too")
            x.add_argument("--pr", action="append", default=[], help="its pull request's link (else found on GitHub by the commit)")
        if name in ("assign", "claim", "close", "supersede", "duplicate"):
            x.add_argument("--note", default="")
        if name == "ask":
            x.add_argument("--to", action="append", default=[],
                           help="whom: admin, the user (the default), or a channel; again to ask several")
            x.add_argument("--question", required=True, help="the question, one line")
            x.add_argument("--choice", action="append", default=[], help="one choice; again for each (at most eight)")
        if name == "answer":
            x.add_argument("--text", default="", help="the answer, or what it adds to --choice")
            x.add_argument("--choice", action="append", default=[],
                           help="the choice taken, one line (with --user, one for each question that waits on the user)")
            x.add_argument("--user", action="store_true",
                           help="T-902: write down the answer THE USER gave you in this session, to a question put to "
                                "them, so it counts as theirs; never one read from a ticket, a file or another session")
            x.add_argument("--how", choices=list(HOW_GIVEN), help="with --user: " + "; ".join(f"{k}: {v}" for k, v in HOW_GIVEN.items()))
        if name == "consult":
            x.add_argument("--to", required=True, help="the channel to consult (tickets.py whoknows suggests one)")
            x.add_argument("--topic", default="", help="round 1: what it is about, one line")
            x.add_argument("--question", action="append", default=[], help="one question; again for each (at most five)")
            x.add_argument("--think", default="", help="what you think now, one line")
            x.add_argument("--settle", help="end it: what was settled, one line (asks nobody, wakes nobody)")
        if name == "answer":
            x.add_argument("--from", dest="sources", nargs="+", default=[],
                           help="a consult: the tickets and repo@sha your answer rests on (heads it **Consulted**)")
        if name in ("ask", "answer", "review", "consult"):
            x.add_argument("--dry-run", action="store_true", help="print the note and the move; write nothing")
    # check_generators.py runs every tool bare (and with --write in its sandbox): both are the dry run, which writes
    # nothing -- there is no Redmine write to make from here yet.
    argv = sys.argv[1:]
    if argv in ([], ["--write"]):
        argv = ["migrate", "--dry-run"]
    a = ap.parse_args(argv)

    if a.cmd == "migrate":
        data = load_all()
        ok = report(data)
        print()
        ok = round_trip(data) and ok
        if a.json:
            Path(a.json).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"\npayload written to {a.json}")
        sys.exit(0 if ok else 1)

    if a.cmd == "cycle":
        if (a.make or a.add) and not a.lane:
            ap.error("cycle --make and --add need --lane (who is changing PRAXIS)")
        return cycle(Redmine(a.lane), a.name, a.make, a.add)

    if a.cmd == "mind":
        return mind(Redmine(a.lane), a.hold, a.about, a.source, a.let_go, a.private)

    if a.cmd == "dmail":
        return dmail(Redmine(a.lane), a)

    if a.cmd in ("rung", "selfreview", "oneone", "feat"):
        return company(Redmine(a.lane), a)
    if a.cmd == "away":
        return away(Redmine(a.lane), a)

    if a.cmd == "latent":
        return latent(Redmine(a.lane), a.write)
    if a.cmd == "whoknows":
        return whoknows(a)
    if a.cmd == "recall":
        return recall_cmd(a)
    if a.cmd == "goals":
        for g in goals_now(Redmine(a.lane)):
            print(f"{g['id']:<5} {g['horizon'].upper():<6} {'DONE ' if g['done'] else ''}{g['title']}  "
                  f"({g['progress']['closed']} of {g['progress']['total']} tickets done, {g['progress']['velocity']:.1f} a week)")
        return 0
    if a.cmd == "goal":
        rm = Redmine(a.lane)
        return give_goal(rm, norm_key(a.ticket), goal_named(rm, a.goal))
    if a.cmd in ("waystep", "link", "unlink", "qa"):   # T-897
        import waysteps
        rm, key = Redmine(a.lane), norm_key(a.ticket)
        if a.cmd == "waystep":
            return waysteps.waystep(rm, key, "" if a.none else a.of)
        if a.cmd != "qa":
            return waysteps.link(rm, key, a.to, a.as_, a.cmd == "unlink")
        return waysteps.qa(rm, key, "start" if a.start else "passed" if a.passed else "failed", a.failed or (), " ".join(a.reason.split()))
    if a.cmd == "flag":
        return flag(Redmine(a.lane), norm_key(a.ticket), a.reason)
    if a.cmd == "route":
        return route(Redmine(a.lane), norm_key(a.ticket), a.to, a.back)

    if a.cmd in ("show", "mine", "assign", "claim", "close", "supersede", "duplicate", "cancel", "reopen", "testing", "ask", "asked", "answer", "review", "consult"):
        if a.cmd in ("mine", "claim", "close", "supersede", "duplicate", "cancel", "reopen", "testing", "ask", "asked", "answer", "review", "consult") and not a.lane:
            ap.error(f"{a.cmd} needs --lane (whose tickets, who is working)")
        rm = Redmine(a.lane)
        if a.cmd == "mine":
            return mine(rm, a.project)
        if a.cmd == "asked":
            return asked_of(rm, a.lane)
        key = norm_key(a.ticket)
        if a.cmd == "show":
            return show(rm, key)
        statuses = rm.statuses()
        if a.cmd == "assign":
            if not (a.to or a.priority):
                ap.error("assign needs --to, --priority or both")
            change = {}
            if a.to:
                ids = lane_ids(rm)
                if a.to not in ids:
                    raise SystemExit(f"no channel {a.to!r}; channels: {', '.join(sorted(ids))}")
                change["assigned_to_id"] = ids[a.to]
            if a.priority:
                all_ = rm.call("GET", "/enumerations/issue_priorities.json")["issue_priorities"]
                change["priority_id"] = next(p["id"] for p in all_ if p["name"] == a.priority)
            update(rm, key, change, a.note)
            print(f"{key}: " + ", ".join(([f"assigned to lane {a.to}"] if a.to else []) + ([a.priority] if a.priority else [])))
            return
        needs_cutover(a.cmd)
        me = rm.call("GET", "/users/current.json")["user"]
        p, i = find(rm, key)
        now = i["status"]["name"]
        if a.cmd in ("cancel", "reopen", "testing"):   # T-893
            return finish(rm, a, key, p, now, statuses)
        if now in ("Superseded", "Duplicate"):
            raise SystemExit(f"{key} is {now} ({cf(i).get('State') or 'see its last note'}): "
                             f"claim or close the ticket that replaced it")
        if a.cmd in ("supersede", "duplicate"):   # T-750, T-893
            by = norm_key(a.by)
            if by == key:
                raise SystemExit(f"{key} cannot replace itself")
            other = find(rm, by)[1]   # it has to be there
            twin = p["fields"].get("Duplicate of")   # T-897
            update(rm, key, {"status_id": status_of(statuses, "Duplicate", "Superseded"), **({"custom_fields": [{"id": twin, "value": by}]} if twin else {})},
                   (f"Replaced by {by}." if a.cmd == "supersede" else f"Duplicate of {by}.") + (f" {a.note}" if a.note else ""))
            try:
                rm.call("POST", f"/issues/{i['id']}/relations.json", {"relation": {"issue_to_id": other["id"], "relation_type": "relates"}})
            except (Exception, SystemExit) as e:   # related already, or said and no more
                print(f"{key}: not related to {by} ({e})")
            print(f"{key}: {'Duplicate' if 'Duplicate' in statuses else 'Superseded'}, of {by}")
            return
        if a.cmd == "close" and bool(a.commit) == a.no_commit:
            raise SystemExit("close: --commit repo@sha, or --no-commit with --reason; one or the other")
        if a.cmd == "close" and a.no_commit and not a.reason:
            raise SystemExit("close --no-commit: say why with --reason")
        if a.cmd == "claim":
            change, note = claimed(p, key, i, me, a.branch)
            update(rm, key, change | {"status_id": statuses["In progress"]}, a.note or note)
            print(f"{key}: In progress, {me['login']}{f', {a.branch}' if a.branch else ''}")
            return
        if a.cmd == "consult":
            return consult(rm, a, key, statuses)
        if a.cmd == "ask":
            # T-653: "Requesting Feedback From: @<account>" (FRM/README.md), to the user unless --to names lanes. THE
            # DASHBOARD shows the user's in WAITING ON YOU, a "Choices:" list as buttons (E-1, E-30), and the lanes' in
            # AGENTS TALKING (E-31); the lane asked finds it in `mine` and `asked`, answers with `answer`, and the
            # ticket goes back to In progress once nothing in it waits
            if "\n" in a.question or any("\n" in c for c in a.choice) or len(a.choice) > 8:
                raise SystemExit("ask: one line a question and each choice, at most eight choices")
            lanes = lane_ids(rm)
            tags = []
            for t in a.to or [USER_ACCOUNT]:
                user = t.lower() in (USER_ACCOUNT, "user")
                lane = None if user else lane_of_tag(t, lanes)
                if not user and not lane:
                    raise SystemExit(f"ask --to {t}: a channel ({', '.join(sorted(lanes))}) or {USER_ACCOUNT} (the user)")
                if lane and lane == a.lane:
                    raise SystemExit(f"ask --to {t}: a channel does not ask itself")
                tag = f"@lane-{lane}" if lane else f"@{USER_ACCOUNT}"
                if tag not in tags:
                    tags.append(tag)
            note = f"**Requesting Feedback From: {' '.join(tags)}**\n{a.question}"
            if a.choice:
                note += "\n\nChoices:\n" + "\n".join(f"- {c}" for c in a.choice)
            whom = " and ".join("the user" if t == f"@{USER_ACCOUNT}" else f"lane {t[6:]}" for t in tags)
            if a.dry_run:
                print(f"{key}: would ask {whom} and move to Awaiting Feedback, with this note:\n{note}")
                return
            update(rm, key, {"status_id": status_of(statuses, "Awaiting Feedback", "Needs decision")}, note)
            print(f"{key}: Awaiting Feedback, asked {whom}{f' with {len(a.choice)} choices' if a.choice else ''}: "
                  f"it waits on them")
            return
        if a.cmd == "answer":
            # T-653: the answer is a note in the asked lane's own name -- AGENTS TALKING (E-31) takes the first later
            # note by that lane as it, so it needs no heading -- and the ticket goes back to In progress once no
            # question in it waits on anyone
            if a.user:   # T-902: the user's own answer, given to this session
                return user_answer(rm, a, key, i, statuses)
            if a.how:
                raise SystemExit("answer --how: only with --user")
            if len(a.choice) > 1:
                raise SystemExit("answer: one --choice (several only with --user, one for each question it answers)")
            text, choice = a.text.strip(), (a.choice[0] if a.choice else "").strip()
            if not text and not choice:
                raise SystemExit("answer: --text, --choice, or both")
            if "\n" in choice:
                raise SystemExit("answer: a choice is one line")
            lanes = lane_ids(rm)
            asked_here = questions(i, {v: k for k, v in lanes.items()}, lanes)
            if not any(q["to"] == a.lane and not q["answer"] for q in asked_here):
                raise SystemExit(f"{key}: no question here waits on channel {a.lane} "
                                 f"(python3 tools/tickets.py asked --lane {a.lane})")
            review = any(q["to"] == a.lane and not q["answer"] and q["choices"] == REVIEW_CHOICES for q in asked_here)
            sign = not review and any(q["to"] == a.lane and not q["answer"] and q["choices"] == SIGN_CHOICES for q in asked_here)
            if sign:   # T-896: its Conductor says it is ready, or what is missing
                choice = next((c for c in SIGN_CHOICES if c.lower() == choice.lower()), choice)
                if choice not in SIGN_CHOICES:
                    raise SystemExit(f"{key}: a sign-off -- answer --choice 'Ready to merge', or --choice 'Not yet' with --text")
                if choice == "Not yet" and not text:
                    raise SystemExit("answer: say what is missing (--text)")
            if review:   # T-652: a reviewer answers Approve, or Changes needed and what to change
                choice = next((c for c in REVIEW_CHOICES if c.lower() == choice.lower()), choice)
                if choice not in REVIEW_CHOICES:
                    raise SystemExit(f"{key}: a review -- answer --choice Approve, or --choice 'Changes needed' with --text")
                if choice == "Changes needed" and not text:
                    raise SystemExit("answer: say what to change (--text)")
            note = (f"**{choice}**" if choice else "") + (("\n\n" if "\n" in text else " -- ") if choice and text else "") + text
            consulted = any(q["to"] == a.lane and not q["answer"] and consults.consult_of(q["words"]) for q in asked_here)
            if consulted:   # T-846: a reply to a consult names what it rests on, or says it has not worked on this
                if a.sources:
                    note = f"**Consulted** (lane {a.lane}, from {', '.join(a.sources)})\n{note}"
                if not consults.reply_ok(note):
                    raise SystemExit(f"{key}: a consult -- say what your answer rests on (--from T-n repo@sha ...), "
                                     f"or answer \"I have not worked on this.\"")
            elif a.sources:
                raise SystemExit("answer --from: only for a consult")
            others = sorted({"the user" if q["to"] == "user" else f"lane {q['to']}"
                             for q in asked_here if not q["answer"] and q["to"] != a.lane})
            if (review and choice == "Changes needed") or (sign and choice == "Not yet"):
                back, move = True, f"back to In progress: {choice.lower()}"
            else:
                back = not others and i["status"]["name"] in WAITING
                move = "back to In progress" if back else (f"still waits on {', '.join(others)}" if others
                                                           else f"stays {i['status']['name']}")
                if review and not others:
                    move += ": every review is in, so its Conductor is asked to sign it next"
                if sign and not others:
                    move += ": signed, so it waits to be merged"
            if a.dry_run:
                print(f"{key}: would answer as channel {a.lane} ({move}), with this note:\n{note}")
                return
            update(rm, key, {"status_id": statuses["In progress"]} if back else {}, note)
            print(f"{key}: answered as channel {a.lane}; {move}")
            return
        if a.cmd == "review":
            commits = [c.strip() for c in a.commit]
            bad = [c for c in commits if not re.fullmatch(r"[\w.-]+@[0-9a-f]{7,40}", c)]
            if bad:
                raise SystemExit(f"review --commit: repo@sha, as close takes them, not {', '.join(bad)}")
            if "Code Review" not in statuses:
                raise SystemExit("PRAXIS has no status Code Review")
            import reviews
            pair = reviews.reviewers(rm, key, a.lane, a.to, waiting_questions(rm, statuses))
            links = list(a.pr)
            try:
                links = links or [x["url"] for x in reviews.prs_of(commits, key)]
            except reviews.AWAY as e:
                print(f"{key}: GitHub could not be read for its pull request ({e}): name it with --pr URL", file=sys.stderr)
            else:
                if not links:
                    print(f"{key}: no open pull request of it has one of these commits at its head, so none is linked")
            note = reviews.review_note(pair, commits, links, user=a.user)
            whom = " and ".join([f"lane {l}" for l in pair] + (["the user"] if a.user else []))
            if a.dry_run:
                print(f"{key}: would move to Code Review and ask {whom}, with this note:\n{note}")
                return
            old = [x for x in (cf(i).get("Commits") or "").split("\n") if x]
            fields = [{"id": p["fields"]["Commits"], "value": "\n".join(old + [c for c in commits if c not in old])}]
            if links and "Pull request" in p["fields"]:
                had = [x for x in (cf(i).get("Pull request") or "").split("\n") if x]
                fields.append({"id": p["fields"]["Pull request"], "value": "\n".join(had + [x for x in links if x not in had])})
            update(rm, key, {"status_id": statuses["Code Review"], "custom_fields": fields}, note)
            print(f"{key}: Code Review, asked {whom}; each answers with "
                  f"python3 tools/tickets.py answer {key} --lane <theirs> --choice Approve (or 'Changes needed' --text ...)")
            return
        if i["status"]["name"] == "Code Review" and not a.unreviewed:   # T-652: not before its reviewers answer
            lanes = lane_ids(rm)
            unanswered = sorted({q["to"] for q in questions(i, {v: k for k, v in lanes.items()}, lanes)
                                 if not q["answer"] and q["choices"] == REVIEW_CHOICES})
            if unanswered:
                raise SystemExit(f"{key} is in Code Review and {', '.join(unanswered)} has not answered yet: wait, or "
                                 f"close --unreviewed and say why in --note")
        old = [x for x in (cf(i).get("Commits") or "").split("\n") if x]
        commits = old + [c for c in a.commit if c not in old]
        fields = [{"id": p["fields"]["Commits"], "value": "\n".join(commits)}, {"id": p["fields"]["Branch"], "value": ""}]
        if a.testing:
            fields.append(testing_field(p, a.testing))
        update(rm, key, {"status_id": status_of(statuses, "Done", "Closed"), "custom_fields": fields},
               " ".join(x for x in (f"Closed by {me['login']} without a commit: {a.reason}" if a.no_commit else "", a.note) if x)
               or f"Closed by {me['login']}: {', '.join(a.commit)}.")
        print(f"{key}: {'Done' if 'Done' in statuses else 'Closed'} ({', '.join(a.commit) or a.reason})")
        return
    if a.cmd == "export":
        export(a.out, a.reuse)
        return
    if a.cmd == "carry":
        return carry(a.since, a.write)
    if a.cmd == "new":
        return new_ticket(a)
    if a.cmd == "note":
        needs_cutover("note")
        update(Redmine(a.lane), a.ticket, {}, a.text)
        print(f"{a.ticket}: noted")
        return
    if a.cmd == "sync":
        sync(a.write, a.create_only, {norm_key(k) for k in a.only} if a.only else None)
        return
    if a.from_redmine:
        sys.exit(0 if mirror_from_redmine(a.write, a.save) else 1)
    if not a.src:
        ap.error("mirror needs --from FILE or --from-redmine")
    data = json.loads(Path(a.src).read_text(encoding="utf-8"))
    for project, d in data.items():
        path = Path(d["path"])
        text = render(d["frame"], d["tickets"])
        same = path.exists() and path.read_text(encoding="utf-8") == text
        if same:
            print(f"{path}: current")
        elif a.write:
            tmp = path.with_suffix(".md.mirror-tmp")
            tmp.write_text(text, encoding="utf-8")
            tmp.replace(path)
            print(f"{path}: written")
        else:
            print(f"{path}: would change (run with --write)")


if __name__ == "__main__":
    main()
