#!/usr/bin/env python3
"""T-835: each Field's SYNCUP, one a working day (CEREMONIES, eudaimonia docs/superpowers/specs/2026-12-13-ceremonies-design.md
section 4; its plan, step 2.1).

    python3 tools/syncup.py                       # today's, for every Field: who sits where and what each says (writes nothing)
    python3 tools/syncup.py --field Worlds        # one Field
    python3 tools/syncup.py --day 2026-12-15      # another day
    python3 tools/syncup.py --write               # write FRM/<cycle>/syncups/<Field>/W<w>D<d>.json
    python3 tools/syncup.py --write --voice       # and each seat's words in its daemon's voice: W<w>D<d>-<lane>.mp3

A SyncUp is made at THE METRONOME's first wake of a working day (EUDAIMONIA's WORKING HOURS, E-88): metronome.py runs this
with --write --voice when the day's files are not there yet. A day that is not a working day has none.

The seats go clockwise from the Field's Resolution Conductor (EUDAIMONIA's company log, T-777), then the Field's lanes in
FRM/COMPANY.md's order. Each lane says three things, read from the tickets and never from a model: what it is WORKING ON
(In progress), what it FINISHED since the working day before (closed since), and what BLOCKS it (Blocked on, or waiting on
an answer). A lane with nothing in any of them passes in one line. The words are fixed here and kept in the JSON, so a
line may be edited by hand and voiced again; every word is DRAFT and every line is respelled (daymon) for the voice only.

The tickets are read from the nightly export (docs/tickets/redmine-export.json, T-581), which the metronome's first wake
comes after; --live reads Redmine itself.

W is the week of the cycle, from 1; D the day of the week, from 0 (Sunday), as the site colours them (the user,
2026-12-13). The daemons' raised hands are T-836's, added to the same file (`hands`).
"""
import argparse
import datetime
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tickets as tk  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
EXPORT = ROOT / "docs" / "tickets" / "redmine-export.json"
# FRM/COMPANY.md section 1: the Fields and their lanes, in the order a SyncUp goes round when no Conductor is known
FIELDS = {"Worlds": ["game", "story", "audio", "art"], "Companions": ["app", "esp32", "pi-zero", "body"],
          "Platform": ["hub", "playground", "docs", "ops"]}
MOST = 3                                                   # tickets said of each kind; the rest are counted
WAITING = {"Awaiting Feedback", "Blocked"}
SAID = {"ops": "operations", "pi-zero": "pie zero", "esp32": "E S P thirty-two", "docs": "documents"}


def week_day(day, cy):
    """(W, D): the week of the cycle from 1, and the day of the week from 0, Sunday."""
    return (day - cy["start"]).days // 7 + 1, day.isoweekday() % 7


def field_of(name):
    for f in FIELDS:
        if f.lower() == (name or "").lower():
            return f
    raise SystemExit(f"no Field {name!r}: {', '.join(FIELDS)}")


def seats(field, conductor=None):
    """The Field's lanes, clockwise from its Resolution Conductor."""
    lanes = FIELDS[field]
    k = lanes.index(conductor) if conductor in lanes else 0
    return lanes[k:] + lanes[:k]


def cf(issue, name):
    return next((c.get("value") for c in issue.get("custom_fields", []) if c["name"] == name), None) or ""


def lane_of(issue):
    m = re.match(r"Lane (\S+)$", (issue.get("assigned_to") or {}).get("name", ""))
    return m.group(1) if m else None


def title_of(issue):
    key = cf(issue, "Ticket") or str(issue["id"])
    return key, re.sub(r"^%s\s+" % re.escape(key), "", issue["subject"]).strip()


def short(title):
    """A ticket's title as it is said aloud: up to its first colon, dash or comma (demoaudio.py's), past a short label
    ("B: the motion engine"), and without its last full stop."""
    title = re.sub(r"^[A-Z]{1,3}:\s+", "", title.strip())
    return re.split(r":| -- |, | \(", title)[0].strip().rstrip(".") or title


def when(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


def report(issues, lane, since, until):
    """What a lane says: WORKING ON, FINISHED since `since` (up to `until`), BLOCKED. Each a list of {id, title, ...}."""
    out = {"working": [], "finished": [], "blocked": []}
    for i in issues:
        if lane_of(i) != lane:
            continue
        key, title = title_of(i)
        status, closed = i["status"]["name"], when(i.get("closed_on"))
        row = {"id": key, "title": title}
        if status == "Closed":
            if closed and since <= closed < until:
                out["finished"].append(row)
            continue
        on = cf(i, "Blocked on").strip()
        if on or status in WAITING:
            out["blocked"].append({**row, "on": on or ("an answer" if status == "Awaiting Feedback" else "")})
        elif status == "In progress":
            out["working"].append(row)
    for k in out:
        out[k].sort(key=lambda r: (r["id"][0], int(re.sub(r"\D", "", r["id"]) or 0)))
    return out


def listed(rows):
    names = [short(r["title"]) for r in rows[:MOST]]
    more = len(rows) - len(names)
    if more:
        names.append(f"{more} more")
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def lines(r, lane):
    """The seat's words, fixed here: a pass, or up to three short lines."""
    if not any(r.values()):
        return [f"Nothing in progress for the {lane} lane today, so I'll pass."]
    out = []
    out.append(f"I'm working on {listed(r['working'])}." if r["working"] else "Nothing in progress right now.")
    if r["finished"]:
        out.append(f"Since we last met I finished {listed(r['finished'])}.")
    if r["blocked"]:
        on = [x["on"] for x in r["blocked"] if x["on"]]
        out.append(f"I'm blocked on {listed(r['blocked'])}" + (f", waiting on {on[0]}." if on else "."))
    else:
        out.append("Nothing is blocking me.")
    return out


def previous_working_day(day, working):
    """The working day before `day` (a week back at most)."""
    for back in range(1, 8):
        d = day - datetime.timedelta(days=back)
        if working(d):
            return d
    return day - datetime.timedelta(days=1)


def make(issues, field, day, cy, conductor=None, since=None, daemons=None):
    """One Field's SyncUp, as it is written."""
    w, d = week_day(day, cy)
    since = since or day - datetime.timedelta(days=1)
    start = datetime.datetime.combine(since, datetime.time(), datetime.timezone.utc)
    until = datetime.datetime.combine(day, datetime.time(), datetime.timezone.utc)
    out = []
    for lane in seats(field, conductor):
        r = report(issues, lane, start, until)
        out.append({"lane": lane, "daemon": (daemons or {}).get(lane), "conductor": lane == conductor, **r,
                    "lines": [{"speaker": lane, "text": t} for t in lines(r, lane)]})
    return {"draft": True, "field": field, "cycle": cy["name"], "long": cy["long"], "week": w, "day": d,
            "date": day.isoformat(), "since": since.isoformat(), "seats": out, "hands": []}


def folder(cy, field):
    kind = "Horizon" if cy["name"].endswith("H") else "Forward"
    return ROOT / "FRM" / f"{cy['name']} {kind}" / "syncups" / field


def path(cy, field, day):
    w, d = week_day(day, cy)
    return folder(cy, field) / f"W{w}D{d}.json"


def load_export(p=EXPORT):
    return [i for proj in json.load(open(p))["projects"].values() for i in proj["issues"]]


def load_live():
    rm, out = tk.Redmine("ops"), []
    for proj in tk.PROJECT_OF.values():
        out += rm.call("GET", f"/issues.json?project_id={proj}&status_id=*&limit=100&sort=updated_on:desc")["issues"]
    return out


def company():
    """({Field: its Resolution Conductor's lane}, the seven working days from Sunday) from EUDAIMONIA, as the ops lane;
    ({}, None) if it can't be read: then every lane from the first, and every day a working day."""
    try:
        rm = tk.Redmine("ops")
        log = tk.site(rm, tk.EUDAIMONIA, "/api/company/log", timeout=10)
        conductors = {}
        for dm in log.get("daemons", []):
            if dm.get("role") == "resolution-conductor":
                for f, lanes in FIELDS.items():
                    if dm["lane"] in lanes:
                        conductors[f] = dm["lane"]
        got = tk.site(rm, tk.EUDAIMONIA, "/api/company/available", timeout=10)
        return conductors, got.get("hours", {}).get("days")
    except (SystemExit, OSError, KeyError, TypeError, AttributeError):
        return {}, None


def voice(sync, out_dir, stem):
    """Each seat's words in its daemon's voice (demoaudio.py's voice door and the companion's personas)."""
    import numpy as np, subprocess, wave
    import demoaudio as da
    people, kept = {}, {}
    for s in sync["seats"]:
        who = da.daemon_of(s["lane"])
        if who:
            kept[s["lane"]] = who
            s["daemon"] = who[0]
    people = da.personas(sorted({w[1] for w in kept.values()})) if kept else {}
    for s in sync["seats"]:
        if s["lane"] not in kept:
            continue
        recipe = people[str(kept[s["lane"]][1])]["recipe"]
        parts, t = [], 0.0
        for k, l in enumerate(s["lines"]):
            said = l["text"]
            for a, b in SAID.items():
                said = re.sub(r"\bthe %s lane\b" % a, "the %s lane" % b, said)
            if k:
                parts.append(np.zeros(int(da.GAP * da.SR), np.float32)); t += da.GAP
            y = da.speak(said, recipe)
            l["start"], l["end"] = round(t, 2), round(t + len(y) / da.SR, 2)
            parts.append(y); t += len(y) / da.SR
        wav, mp3 = out_dir / f".{stem}-{s['lane']}.wav", out_dir / f"{stem}-{s['lane']}.mp3"
        with wave.open(str(wav), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(da.SR)
            w.writeframes((np.clip(np.concatenate(parts), -1, 1) * 32767).astype("<i2").tobytes())
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-metadata", f"title={sync['field']} SyncUp (DRAFT)",
                        "-c:a", "libmp3lame", "-b:a", "64k", str(mp3)], check=True)
        wav.unlink()
        s["audio"], s["duration"] = mp3.name, round(t, 2)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--field", help="one Field: " + ", ".join(FIELDS))
    ap.add_argument("--day", type=datetime.date.fromisoformat, help="the day (default today)")
    ap.add_argument("--write", action="store_true", help="write the JSON (a day's file already there is kept)")
    ap.add_argument("--again", action="store_true", help="with --write: write over a day's file")
    ap.add_argument("--voice", action="store_true", help="with --write: and the voices")
    ap.add_argument("--live", action="store_true", help="read Redmine, not the nightly export")
    ap.add_argument("--export", type=Path, default=EXPORT, help=argparse.SUPPRESS)
    ap.add_argument("--offline", action="store_true", help="don't ask EUDAIMONIA (no Conductors, every day a working day)")
    a = ap.parse_args(argv)
    day = a.day or datetime.date.today()
    cy = tk.frm_cycle_on(day)
    if cy is None:
        raise SystemExit(f"no cycle on {day}: the FRM starts {tk.FRM_START}")
    conductors, days = ({}, None) if a.offline else company()
    working = (lambda d: bool(days[d.isoweekday() % 7])) if isinstance(days, list) and len(days) == 7 else (lambda d: True)
    if not working(day):
        print(f"{day} is not a working day: no SyncUp")
        return 0
    issues = load_live() if a.live else load_export(a.export)
    since = previous_working_day(day, working)
    for field in [field_of(a.field)] if a.field else FIELDS:
        sync, p = make(issues, field, day, cy, conductors.get(field), since), path(cy, field, day)
        print(f"{field}  {cy['name']} W{sync['week']}D{sync['day']}  ({day}, since {since})"
              + ("" if field in conductors else "  (no Conductor known: from the first lane)"))
        for s in sync["seats"]:
            print(f"  {'*' if s['conductor'] else ' '} {s['lane']:<11} " + " ".join(l["text"] for l in s["lines"]))
        if not a.write:
            continue
        if p.exists() and not a.again:
            print(f"  kept: {p.relative_to(ROOT)} is there already (--again to write over it)")
            continue
        p.parent.mkdir(parents=True, exist_ok=True)
        if a.voice:
            voice(sync, p.parent, p.stem)
        tmp = p.with_suffix(".json.new")
        tmp.write_text(json.dumps(sync, indent=1, ensure_ascii=False) + "\n")
        os.replace(tmp, p)
        print(f"  wrote {p.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
