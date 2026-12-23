#!/usr/bin/env python3
"""python3 tools/crashtriage.py FOLDER [--act] -- a crash report becomes a ticket, once (C-441, its first part).

    python3 tools/crashtriage.py ~/Downloads/crashes                 # report: what each file is, and what would happen
    python3 tools/crashtriage.py ~/Downloads/crashes --act         # open a ticket for a new crash, note a known one
    python3 tools/crashtriage.py FOLDER --bundle ca.codemusic        # only reports of apps whose bundle id begins so

It reads two kinds of file from FOLDER (and its folders):

  *.ips, *.crash   Apple's report, as Xcode's Organizer, TestFlight's feedback or a device's Analytics Data gives it:
                   one line of JSON (the app, its build), then the report as JSON.
  *.json           the app's own report: {"app", "build", "version", "when", "kind", "message", "stack"}, "stack" being
                   the JavaScript stack as one string. Nothing writes this form yet; it is what a reporter in the app
                   would send (C-441's question to the user).

Each crash gets a FINGERPRINT: whose it is, what kind it is and the first frames of the thread that crashed, ours before the
system's, with every address, offset and line number taken out, so the same crash in two builds or on two phones is one
crash. A ticket carries it as `crash:0123456789`, and that is how a later report finds its ticket:

  no ticket carries it          a new ticket (--project, --to), Backlog
  an open ticket carries it     a note on that ticket: seen again, in which build
  only closed tickets carry it  a new ticket related to the closed one: it has come back

**A ticket carries the kind, the build and frame names only.** Tickets are mirrored into public repositories, and a
report's message, paths and device can hold what a person typed or who they are: those stay in the ledger on this
machine (~/.cache/daemons/crashtriage.json), which is also how a file already triaged is never triaged twice.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
from pathlib import Path

LEDGER = Path(os.environ.get("DAEMONS_HOME") or Path.home() / ".cache" / "daemons") / "crashtriage.json"
TAG = re.compile(r"crash:([0-9a-f]{10})\b")
FRAMES = 5
# what differs between two reports of one crash: addresses, offsets, and a JavaScript bundle's line and column
NOISE = re.compile(r"0x[0-9a-fA-F]+|\b\d+\b|\s+\+\s*$")


def clean(frame):
    return re.sub(r"\s+", " ", NOISE.sub("", frame)).strip()


def read_apple(text):
    head, _, body = text.partition("\n")
    head, body = json.loads(head), json.loads(body)
    info, images = body.get("bundleInfo") or {}, body.get("usedImages") or []
    bundle = head.get("bundleID") or info.get("CFBundleIdentifier") or ""
    exc = body.get("exception") or {}
    kind = " ".join(x for x in (exc.get("type"), f"({exc['signal']})" if exc.get("signal") else "") if x) or "crash"
    # an Objective-C or Swift exception keeps the stack that threw it; the crashed thread then only shows abort()
    frames = body.get("lastExceptionBacktrace")
    if not frames:
        threads = body.get("threads") or []
        crashed = next((t for t in threads if t.get("triggered")), None)
        if crashed is None and threads:
            crashed = threads[min(body.get("faultingThread") or 0, len(threads) - 1)]
        frames = (crashed or {}).get("frames") or []
    out = []
    for f in frames:
        i = f.get("imageIndex")
        image = images[i] if isinstance(i, int) and 0 <= i < len(images) else {}
        ours = bool(bundle) and image.get("CFBundleIdentifier") == bundle or image.get("name") == head.get("app_name")
        # a frame without a symbol (a release build not yet symbolicated) is known only by its image
        out.append((ours, f"{image.get('name') or '?'} {f.get('symbol') or '<unsymbolicated>'}"))
    reason = (body.get("termination") or {}).get("indicator") or exc.get("subtype") or ""
    return {"source": "apple", "id": head.get("incident_id") or body.get("incident"),
            "app": head.get("app_name") or body.get("procName") or "?", "bundle": bundle,
            "version": head.get("app_version") or info.get("CFBundleShortVersionString") or "?",
            "build": str(head.get("build_version") or info.get("CFBundleVersion") or "?"),
            "when": head.get("timestamp") or body.get("captureTime") or "", "kind": kind, "frames": out,
            "private": {"reason": reason, "os": head.get("os_version"), "model": body.get("modelCode")}}


def read_app(text):
    d = json.loads(text)
    if not isinstance(d, dict) or "stack" not in d:
        raise ValueError("not the app's report: no \"stack\"")
    frames = []
    for line in str(d["stack"]).split("\n"):
        line = line.strip()
        # the stack's first line is the error's message, which can hold what a person typed: only frames are read
        if line.startswith("at "):
            line = line[3:]
        elif "@" not in line:
            continue
        # Hermes: "name (address at file:line:col)" or "name@file:line:col"; the name is what stays the same
        name = re.split(r"[@(]", line, 1)[0].strip()
        if name and name not in ("anonymous", "<anonymous>", "<unknown>"):
            frames.append((True, name))
    return {"source": "app", "id": d.get("id"), "app": d.get("app") or "?", "bundle": d.get("bundle") or "",
            "version": str(d.get("version") or "?"), "build": str(d.get("build") or "?"), "when": d.get("when") or "",
            "kind": str(d.get("kind") or "JavaScript error"), "frames": frames,
            "private": {"reason": d.get("message") or ""}}


def read(path):
    text = Path(path).read_text(errors="replace")
    crash = read_app(text) if str(path).endswith(".json") else read_apple(text)
    crash["id"] = crash["id"] or hashlib.sha1(text.encode()).hexdigest()[:16]
    return crash


def signature(crash):
    """The frames a crash is known by: ours first where any is ours (the system's above them are how it died, not
    where), else the top of the stack."""
    ours = [clean(f) for mine, f in crash["frames"] if mine]
    frames = ours or [clean(f) for _, f in crash["frames"]]
    return [f for f in frames if f][:FRAMES]


def fingerprint(crash):
    whose = crash["bundle"] or crash["app"]        # two apps dying in the same system call are two crashes
    return hashlib.sha1("\n".join([whose, crash["kind"], *signature(crash)]).encode()).hexdigest()[:10]


def title(crash):
    top = (signature(crash) or ["an unknown place"])[0]
    return f"Crash in {crash['app']}, build {crash['build']}: {crash['kind']} at {top}"[:200].replace(" | ", " / ")


def body(crash, fp):
    frames = "; ".join(signature(crash)[1:]).replace(" | ", " / ")
    return (f"crash:{fp}, first seen in version {crash['version']}" + (f"; then {frames}" if frames else "")
            + f". The report's own words are kept off the ticket, in {LEDGER.name} on the machine that triaged it")


def decide(fp, tickets):
    """tickets: [(key, is_closed, text)] -> ("note", key) | ("again", closed key) | ("new", None)."""
    carrying = [(k, closed) for k, closed, text in tickets if fp in TAG.findall(text or "")]
    for k, closed in carrying:
        if not closed:
            return "note", k
    return ("again", carrying[-1][0]) if carrying else ("new", None)


def load():
    try:
        return json.loads(LEDGER.read_text())
    except (OSError, ValueError):
        return {"seen": {}}


def save(ledger):
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    tmp = LEDGER.with_suffix(".tmp")
    tmp.write_text(json.dumps(ledger, indent=1))
    tmp.replace(LEDGER)


def redmine_tickets(lane, project):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import tickets as t
    rm = t.Redmine(lane)
    return [(t.cf(i).get("Ticket"), i["status"]["name"] in t.CLOSED, i.get("description")) for i in rm.issues(project)]


def act(what, key, crash, fp, a):
    """--act: the ticket or the note. Returns the ticket's key where it can be known."""
    import contextlib
    import io
    import tickets as t
    if what == "note":
        rm = t.Redmine(a.lane)
        t.update(rm, key, {}, f"Seen again: crash:{fp} in build {crash['build']} (version {crash['version']}), "
                              f"{crash['when'][:10] or 'undated'}, from {crash['source']}'s report.")
        return key
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        t.new_ticket(argparse.Namespace(
            lane=a.lane, project=a.project, title=title(crash) + (f" (back after {key})" if key else ""),
            body=body(crash, fp), where="", to=a.to, relate=[key] if key else [],
            source=f"a crash report, {crash['when'][:10] or datetime.date.today().isoformat()}"))
    print("    " + out.getvalue().strip().replace("\n", "\n    "))
    m = re.match(r"([TCEB]-\d+): opened", out.getvalue())
    return m.group(1) if m else None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("folder")
    ap.add_argument("--act", action="store_true", help="open and note tickets; without it, only report")
    ap.add_argument("--lane", default="ops", help="the channel that triages (default ops)")
    ap.add_argument("--project", default="companion", help="where a new ticket is opened (default companion)")
    ap.add_argument("--to", help="the channel a new ticket is for (default: the triaging channel)")
    ap.add_argument("--bundle", default="", help="only apps whose bundle id begins with this")
    ap.add_argument("--offline", action="store_true", help="do not ask Redmine: every crash not in the ledger is new")
    a = ap.parse_args(argv)
    if a.act and a.offline:
        ap.error("--act needs Redmine")

    files = sorted(p for p in Path(a.folder).expanduser().rglob("*")
                   if p.is_file() and p.suffix in (".ips", ".crash", ".json"))
    ledger, crashes, unread = load(), [], 0
    for p in files:
        try:
            c = read(p)
        except (ValueError, KeyError, TypeError, AttributeError) as e:
            unread += 1
            print(f"  ?? {p.name}: not read ({type(e).__name__}: {str(e)[:80]})")
            continue
        if a.bundle and not c["bundle"].startswith(a.bundle):
            continue
        if c["id"] in ledger["seen"]:
            continue
        crashes.append((p, c, fingerprint(c)))
    known = None if a.offline or not crashes else redmine_tickets(a.lane, a.project)
    opened = {}                                    # a crash opened in this run is known to the files after it
    for p, c, fp in crashes:
        what, key = decide(fp, (known or []) + [(k, False, f"crash:{f}") for f, k in opened.items()])
        if what != "note" and fp in opened:
            what, key = "note", opened[fp]
        say = {"new": "a new ticket", "note": f"a note on {key}", "again": f"a new ticket, back after {key}"}[what]
        print(f"  {p.name}: crash:{fp}  {c['app']} build {c['build']}  {c['kind']}\n    {title(c)}\n    -> {say}")
        if a.act:
            made = act(what, key, c, fp, a)
            if what != "note":
                opened[fp] = made or "the ticket just opened"
            ledger["seen"][c["id"]] = {"fingerprint": fp, "ticket": made or key, "file": p.name, "when": c["when"],
                                       "build": c["build"], **c["private"]}
            save(ledger)                           # after each: a run that stops never notes the same file twice
        elif what != "note":
            opened[fp] = "the ticket above"
    print(f"{len(files)} file(s), {len(crashes)} to triage, {unread} not read"
          + ("" if a.act or not crashes else "; nothing done without --act"))
    return 1 if unread else 0


if __name__ == "__main__":
    sys.exit(main())
