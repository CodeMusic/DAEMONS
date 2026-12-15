#!/usr/bin/env python3
"""T-835: each Field's SYNCUP, one a working day (CEREMONIES, eudaimonia docs/superpowers/specs/2026-12-13-ceremonies-design.md
section 4; its plan, step 2.1).

    python3 tools/syncup.py                       # today's, for every Field: who sits where and what each says (writes nothing)
    python3 tools/syncup.py --field Worlds        # one Field
    python3 tools/syncup.py --day 2026-12-15      # another day
    python3 tools/syncup.py --write               # write FRM/<cycle>/syncups/<Field>/W<w>D<d>.json
    python3 tools/syncup.py --write --voice       # and each seat's words in its daemon's voice: W<w>D<d>-<lane>.mp3,
                                                  #   and each raised hand's exchange, talked and voiced: W<w>D<d>-hand<k>.mp3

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
2026-12-13).

T-836, the daemons' raised hands (`hands`): chosen from the tickets with no model -- a listener a presenter is blocked on
(unblock), one that was waiting on what a presenter finished (kudos), one whose own tickets share two words with what a
presenter said (similar work); at most two a presenter, each at the line it rose at. With --voice the house's model writes
each exchange, up to three rounds; one not settled is PARKED, and with --park goes on as a CONSULT from the lane that
raised the hand to the presenter's, in that ticket (T-837). A person's hand is raised live on the site, never here, and
parked there into WAITING ON YOU (E-94).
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


# ---- T-836: the daemons' raised hands -------------------------------------------------------------------------------
KINDS = ("unblock", "kudos", "similar work", "architecture", "interest", "idea")   # the spec's six, in the order chosen
HANDS_MOST = 2                                             # a presenter takes at most two
ROUNDS_MOST = 3                                            # each exchange up to three rounds, then parked
STOP = set("the a an and of to in on for with its it is by from at as or into that this be are was not new one".split())


def words(title):
    return {w for w in re.findall(r"[a-z0-9']{4,}", title.lower()) if w not in STOP}


def own(issues, lane):
    """A lane's tickets for comparing: everything open, and what closed in the last fortnight."""
    out = []
    for i in issues:
        if lane_of(i) == lane:
            key, title = title_of(i)
            out.append({"id": key, "title": title, "open": i["status"]["name"] != "Closed"})
    return out


def hands(seats, issues):
    """Who raises a hand at whom, and why, read from the tickets with no model: a listener whose ticket a presenter is
    blocked on (unblock); one that was blocked on what a presenter just finished (kudos); one whose own work shares two
    rare words (in few tickets' titles) with what a presenter said (similar work). At most two a presenter; a listener once a presenter. The line it
    rose at is the presenter's line that named the ticket."""
    out = []
    mine = {s["lane"]: own(issues, s["lane"]) for s in seats}
    df = {}
    for i in issues:                                       # a word most tickets use says nothing of what two share
        for w in words(title_of(i)[1]):
            df[w] = df.get(w, 0) + 1
    rare = lambda t: {w for w in words(t) if df.get(w, 0) <= max(3, len(issues) // 100)}
    for p in seats:
        said = p["working"] + p["finished"] + p["blocked"]
        if not said:
            continue
        raised = []
        for l in seats:
            if l["lane"] == p["lane"]:
                continue
            ids = {t["id"] for t in mine[l["lane"]]}
            hit = None
            for b in p["blocked"]:
                if b["on"] in ids or b["on"] == l["lane"]:
                    hit = ("unblock", b, f"{p['lane']} is blocked on {b['on']}, which is {l['lane']}'s")
                    break
            if not hit:
                for b in l["blocked"]:
                    done = next((f for f in p["finished"] if f["id"] == b["on"]), None)
                    if done:
                        hit = ("kudos", done, f"{l['lane']} was waiting on {done['id']}, which {p['lane']} finished")
                        break
            if not hit:
                for x in p["working"] + p["finished"]:
                    near = next((t for t in mine[l["lane"]] if len(rare(t["title"]) & rare(x["title"])) >= 2), None)
                    if near:
                        hit = ("similar work", x, f"{x['id']} and {l['lane']}'s {near['id']} share "
                               + ", ".join(sorted(rare(near["title"]) & rare(x["title"]))[:3]))
                        break
            if hit:
                raised.append((KINDS.index(hit[0]), l["lane"], hit))
        for _, lane, (kind, about, why) in sorted(raised)[:HANDS_MOST]:
            at = next((k for k, t in enumerate(p["lines"]) if short(about["title"]) in t["text"]), 0)
            out.append({"presenter": p["lane"], "by": lane, "kind": kind, "about": about["id"], "at": at, "why": why,
                        "rounds": [], "parked": False})
    return out


TALK = """Two members of a team talk briefly at their daily stand-up, out loud. %(by)s raised a hand while %(presenter)s spoke,
because: %(why)s. Write their exchange about ticket %(about)s ("%(title)s"): %(by)s opens with one short spoken sentence of
%(kind)s, %(presenter)s answers in one or two. That is one round; write up to three rounds, and stop sooner if it is
settled. Speak only of what is below; never make up a fact. Reply with lines only, each beginning with who speaks, like
"%(by)s: ...". If after three rounds it is not settled, end with a line that is exactly: PARKED"""


def talk(hand, title, think):
    """An exchange, in up to three rounds, by the house's model (demoaudio.think); not settled, it is PARKED and taken up
    after the SyncUp (T-837: a CONSULT between two daemons)."""
    text = think(TALK % {**hand, "title": title}, "Their tickets' words are all they know. Write the exchange.")
    rounds, cur = [], []
    for line in text.splitlines():
        line = line.strip()
        if line == "PARKED":
            hand["parked"] = True
            break
        m = re.match(r"([a-z0-9-]+):\s*(.+)$", line, re.I)
        if not m or m.group(1).lower() not in (hand["by"], hand["presenter"]):
            continue
        if m.group(1).lower() == hand["by"] and cur:
            rounds.append(cur); cur = []
        cur.append({"speaker": m.group(1).lower(), "text": m.group(2)})
    if cur:
        rounds.append(cur)
    if len(rounds) > ROUNDS_MOST:
        rounds, hand["parked"] = rounds[:ROUNDS_MOST], True
    hand["rounds"] = rounds
    return hand


def park(sync, run=None):
    """T-837: a talk between two daemons that three rounds did not settle goes on after the SyncUp as a CONSULT (DAEMONS
    tickets.py consult, T-846) from the lane that raised the hand to the presenter's, in the ticket it was about,
    carrying what they said. Kudos need no answer. Each hand records the ticket it went on in; a refusal is said and
    leaves it parked here. A person's hand is parked on the site (E-94), never here."""
    import subprocess
    run = run or (lambda cmd: subprocess.run(cmd, capture_output=True, text=True, timeout=120))
    for h in sync["hands"]:
        if not h.get("parked") or h.get("consult") or h.get("caller") or h["kind"] == "kudos" or h["by"] == h["presenter"]:
            continue
        said = [l for r in h["rounds"] for l in r]
        mine = [l["text"] for l in said if l["speaker"] == h["by"]]
        one = lambda t, n: re.sub(r"\s+", " ", t).strip()[:n]
        topic = one(f"parked at the {sync['field']} SyncUp, {sync['cycle']} W{sync['week']}D{sync['day']}: {h['kind']}, {h['about']}", 200)
        question = one(mine[-1] if mine else h["why"], 300)
        think = one("we left it parked at the SyncUp; we said: " + " / ".join(f"{l['speaker']}: {l['text']}" for l in said), 900)
        r = run([sys.executable, str(ROOT / "tools/tickets.py"), "consult", h["about"], "--lane", h["by"], "--to", h["presenter"],
                 "--topic", topic, "--question", question, "--think", think])
        if r.returncode == 0:
            h["consult"] = h["about"]
            print(f"    parked: {h['by']} consults {h['presenter']} in {h['about']}")
        else:
            print(f"    parked, no consult ({h['by']} at {h['presenter']}, {h['about']}): {(r.stderr or r.stdout).strip()[:200]}")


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
            "date": day.isoformat(), "since": since.isoformat(), "seats": out, "hands": hands(out, issues)}


def folder(cy, field):
    kind = "Horizon" if cy["name"].endswith("H") else "Forward"
    return ROOT / "FRM" / f"{cy['name']} {kind}" / "syncups" / field


def path(cy, field, day):
    w, d = week_day(day, cy)
    return folder(cy, field) / f"W{w}D{d}.json"


def load_export(p=EXPORT):
    return [i for proj in json.loads(Path(p).read_text())["projects"].values() for i in proj["issues"]]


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


def recipes(lanes):
    """{lane: (daemon's name, its voice recipe)} for each lane that has a daemon (demoaudio.py's door, the companion's
    personas)."""
    import demoaudio as da
    kept = {l: da.daemon_of(l) for l in lanes}
    kept = {l: w for l, w in kept.items() if w}
    people = da.personas(sorted({w[1] for w in kept.values()})) if kept else {}
    return {l: (w[0], people[str(w[1])]["recipe"]) for l, w in kept.items()}


def record(lines, recipe, out_dir, name, title):
    """Lines ({speaker, text}) in their speakers' voices into <name>.mp3, each line given its start and end."""
    import numpy as np, subprocess, wave
    import demoaudio as da
    parts, t, before = [], 0.0, None
    for l in lines:
        said = l["text"]
        for a, b in SAID.items():
            said = re.sub(r"\bthe %s lane\b" % a, "the %s lane" % b, said)
        if before is not None:
            gap = da.GAP if l["speaker"] == before else da.TURN
            parts.append(np.zeros(int(gap * da.SR), np.float32)); t += gap
        y = da.speak(said, recipe[l["speaker"]])
        l["start"], l["end"] = round(t, 2), round(t + len(y) / da.SR, 2)
        parts.append(y); t += len(y) / da.SR
        before = l["speaker"]
    wav, mp3 = Path(out_dir) / f".{name}.wav", Path(out_dir) / f"{name}.mp3"
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(da.SR)
        w.writeframes((np.clip(np.concatenate(parts), -1, 1) * 32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-metadata", f"title={title} (DRAFT)",
                    "-c:a", "libmp3lame", "-b:a", "64k", str(mp3)], check=True)
    wav.unlink()
    return mp3.name, round(t, 2)


def voice(sync, out_dir, stem, issues):
    """Each seat's words in its daemon's voice, then each raised hand's exchange (T-836), talked by the house's model and
    voiced the same way."""
    import demoaudio as da
    got = recipes([s["lane"] for s in sync["seats"]])
    recipe = {l: r for l, (_, r) in got.items()}
    for s in sync["seats"]:
        if s["lane"] in got:
            s["daemon"] = got[s["lane"]][0]
            s["audio"], s["duration"] = record(s["lines"], recipe, out_dir, f"{stem}-{s['lane']}", f"{sync['field']} SyncUp, {s['lane']}")
    titles = {title_of(i)[0]: title_of(i)[1] for i in issues}
    for k, h in enumerate(sync["hands"]):
        if h["by"] not in recipe or h["presenter"] not in recipe:
            continue
        talk(h, titles.get(h["about"], ""), da.think)
        flat = [l for r in h["rounds"] for l in r]
        if flat:
            h["audio"], h["duration"] = record(flat, recipe, out_dir, f"{stem}-hand{k + 1}", f"{sync['field']} SyncUp, a raised hand")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--field", help="one Field: " + ", ".join(FIELDS))
    ap.add_argument("--day", type=datetime.date.fromisoformat, help="the day (default today)")
    ap.add_argument("--write", action="store_true", help="write the JSON (a day's file already there is kept)")
    ap.add_argument("--again", action="store_true", help="with --write: write over a day's file")
    ap.add_argument("--voice", action="store_true", help="with --write: and the voices")
    ap.add_argument("--park", action="store_true", help="with --voice: a talk left parked opens a CONSULT in its ticket (T-837)")
    ap.add_argument("--doc", action="store_true", help="with --write: and the minutes as a DOC in the MANIFOLD WORKSPACE (d-Suite 3.6)")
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
        for h in sync["hands"]:
            print(f"    hand: {h['by']} at {h['presenter']} ({h['kind']}, {h['about']}): {h['why']}")
        if not a.write:
            continue
        if p.exists() and not a.again:
            print(f"  kept: {p.relative_to(ROOT)} is there already (--again to write over it)")
            continue
        p.parent.mkdir(parents=True, exist_ok=True)
        if a.voice:
            voice(sync, p.parent, p.stem, issues)
            if a.park:
                park(sync)
        tmp = p.with_suffix(".json.new")
        tmp.write_text(json.dumps(sync, indent=1, ensure_ascii=False) + "\n")
        os.replace(tmp, p)
        print(f"  wrote {p.relative_to(ROOT)}")
        if a.doc:   # d-Suite 3.6: the minutes as a doc too, in the Field's folder, by its Conductor; the JSON stays
            import workspace as ws
            by = next((x["lane"] for x in sync["seats"] if x.get("conductor")), sync["seats"][0]["lane"] if sync["seats"] else "ops")
            h = ws.write_doc(by, f"{field} SyncUp, {cy['name']} W{sync['week']}D{sync['day']}", ws.syncup_md(sync), folder=field)
            if h:
                print(f"  and as {h}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
