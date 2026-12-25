#!/usr/bin/env python3
"""archive_copies.py -- a second copy of the archives on every other data drive (T-918; the user, 2026-12-25).

    python3 tools/archive_copies.py            # what it would copy now (changes nothing)
    python3 tools/archive_copies.py --act      # copy, then check each new file by SHA-256: rom_archive.sh does it nightly
    python3 tools/archive_copies.py --check    # re-read every file on both drives; --act does this itself every 30 days

It adds and updates files on the other drives and removes nothing, there or here. The drives are this Mac's own choice, in
~/.daemons/drives.json; a Mac without that file does nothing:

    {"from": {"volume": "/Volumes/ROVER_DATA", "path": "ARCHIVES"},
     "folders": ["DAEMONS ROM ARCHIVE", "DAEMONS PRIVATE ARCHIVE"],
     "to": [{"name": "IM1AC_DATA", "host": "im1ac", "volume": "/Volumes/IM1AC_DATA", "path": "ARCHIVES"}]}

A new drive is one more entry in "to"; "host" is an ssh name, left out for a drive plugged in here. A drive that is away is
skipped until the next night, and warned about after a week.
"""
import argparse
import json
import os
import shlex
import subprocess
import sys
import time
from pathlib import Path

HOME = Path(os.environ.get("DAEMONS_HOME") or Path.home() / ".daemons")
DAY = 86400
AWAY_DAYS, CHECK_DAYS = 7, 30
SKIP = (".DS_Store", "*.partial")
SSH = ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "-o", "ServerAliveInterval=30"]


def say(*words):
    print(time.strftime("%Y-%m-%d %H:%M"), "archive_copies:", *words, flush=True)


def read(path, default):
    try:
        return json.loads(Path(path).read_text())
    except FileNotFoundError:
        return default


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_suffix(".tmp")
    part.write_text(json.dumps(data))
    os.replace(part, path)


def sh(host, command, stdin=b""):
    return subprocess.run([*SSH, host, command] if host else ["/bin/sh", "-c", command], input=stdin, capture_output=True)


def root(place):
    return os.path.join(place["volume"], place.get("path", ""))


def mounted(place):
    """The drive itself, not an empty folder where it would be."""
    q = shlex.quote(place["volume"])
    r = sh(place.get("host"), f"test -d {q} && df -P {q}")
    return r.returncode == 0 and r.stdout.decode().rstrip().endswith(" " + place["volume"])


def listing(base, folders):
    """{path from base: [size, mtime]} of every file to copy."""
    out = {}
    for folder in folders:
        for d, _, names in os.walk(os.path.join(base, folder), onerror=fail):
            for n in names:
                p = os.path.join(d, n)
                if n == ".DS_Store" or n.endswith(".partial") or os.path.islink(p):
                    continue
                s = os.stat(p)
                out[os.path.relpath(p, base)] = [s.st_size, int(s.st_mtime)]
    return out


def fail(error):
    raise error


def sums(place, paths):
    """{path: SHA-256} of these files on that drive; a file it can't read is left out."""
    if not paths:
        return {}
    r = sh(place.get("host"), f"cd {shlex.quote(root(place))} && xargs -0 shasum -a 256 -b",
           b"".join(os.fsencode(p) + b"\0" for p in paths))
    found = {}
    for line in r.stdout.splitlines():
        digest, _, name = line.partition(b" *")
        found[os.fsdecode(name)] = digest.decode()
    return found


def copy(source, place, folder, dry):
    """One folder, by rsync. (files it moved or would move, "" or what went wrong)"""
    dest = os.path.join(root(place), folder) + "/"
    if not dry:
        r = sh(place.get("host"), f"mkdir -p {shlex.quote(dest)}")
        if r.returncode:
            return 0, r.stderr.decode().strip()
    elif sh(place.get("host"), f"test -d {shlex.quote(dest)}").returncode:
        return len(listing(root(source), [folder])), ""
    cmd = ["rsync", "-a", "--itemize-changes", *(f"--exclude={s}" for s in SKIP)]
    if dry:
        cmd.append("--dry-run")
    if place.get("host"):
        cmd += ["-e", " ".join(SSH)]
        # macOS's openrsync leaves a remote path to the far shell; rsync 3.2.4+ escapes it itself (T-795)
        old = b"openrsync" in subprocess.run(["rsync", "--version"], capture_output=True).stdout
        dest = place["host"] + ":" + (shlex.quote(dest) if old else dest)
    r = subprocess.run([*cmd, os.path.join(root(source), folder) + "/", dest], capture_output=True)
    moved = sum(1 for l in r.stdout.splitlines() if l[:2] in (b"<f", b">f"))
    return moved, "" if r.returncode in (0, 24) else f"rsync {r.returncode}: {r.stderr.decode(errors='replace').strip()[-300:]}"


def verify(source, place, files, known, everything):
    """Compare the files not yet checked (or all of them). (what is right now, what is wrong)"""
    todo = [p for p, at in files.items() if everything or known.get(p, [None])[:2] != at]
    here, there = sums(source, todo), sums(place, todo)
    good, bad = {p: known[p] for p in files if p in known and p not in todo}, []
    for p in todo:
        was = known.get(p)
        if p not in here or here[p] != there.get(p):
            bad.append(p)
        elif was and was[:2] == files[p] and was[2] != here[p]:
            bad.append(p)       # both sides agree, but not with what was checked before
        else:
            good[p] = [*files[p], here[p]]
    return good, bad


def warn(name, text):
    say("warn:", text)
    d = HOME / "caretaker" / "alerts"       # Hermes sends what is left here, as for the caretaker
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{int(time.time())}-{name}.txt").write_text(text)


def one(conf, place, act, check, now):
    """Bring one drive up to date. True when it holds a checked copy of everything."""
    source, name = conf["from"], place["name"]
    kept = HOME / "archive_copies" / f"{name}.json"
    state = read(kept, {"files": {}, "since": now})
    if not mounted(place):
        say(f"{name} is not reachable; it waits for the next run")
        last = max(state.get("done", 0) or state["since"], state.get("warned", 0))
        if act:
            if now - last > AWAY_DAYS * DAY:
                warn(name, f"The second copy of the archives has not reached {name} for {int((now - (state.get('done') or state['since'])) / DAY)} days.")
                state["warned"] = now
            write(kept, state)
        return False
    problems = []
    if act or not check:
        for folder in conf["folders"]:
            moved, wrong = copy(source, place, folder, not act)
            say(f"{name}: {folder}: {moved} files {'copied' if act else 'to copy'}")
            if wrong:
                problems.append(f"{folder} ({wrong})")
        if not act:
            for p in problems:
                say("problem:", p)
            return not problems
    everything = check or now - state.get("checked", state["since"]) > CHECK_DAYS * DAY
    files = listing(root(source), conf["folders"])
    good, bad = verify(source, place, files, state["files"], everything)
    problems += bad
    say(f"{name}: {len(good)} of {len(files)} files have a checked copy" + (" (all re-read)" if everything else ""))
    for p in problems[:20]:
        say("problem:", p)
    if act:
        state["files"] = good
        if everything:
            state["checked"] = now
        if not problems:
            state.update(done=now, warned=0)
        else:
            warn(name, f"The second copy of the archives on {name} has {len(problems)} problem(s), the first: {problems[0]}. "
                 "Nothing was removed; see ~/Library/Logs/rom_archive.log.")
        write(kept, state)
    return not problems


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--act", action="store_true")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)
    conf = read(HOME / "drives.json", None)
    if not conf:
        return 0
    if not mounted(conf["from"]):
        say(f"{conf['from']['volume']} is not here; nothing copied")
        return 1
    missing = [f for f in conf["folders"] if not os.path.isdir(os.path.join(root(conf["from"]), f))]
    if missing:
        say("not there to copy:", ", ".join(missing))
        conf["folders"] = [f for f in conf["folders"] if f not in missing]
    done = [one(conf, place, args.act, args.check, time.time()) for place in conf["to"]]
    return 0 if all(done) and not missing else 1


if __name__ == "__main__":
    sys.exit(main())
