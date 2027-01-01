#!/usr/bin/env python3
"""caretaker.py -- keeps a Mac's own disk from filling up (the user, 2026-12-08), on roverbyteseer and the laptop.

    python3 tools/caretaker.py               # what it would do now (changes nothing)
    python3 tools/caretaker.py --act         # do it: launchd runs this every half hour
    python3 tools/caretaker.py --night --act # and file old downloads on the drive: launchd runs this once a night
    python3 tools/caretaker.py --install     # write and load this Mac's two launchd agents

    under 40 GB free   clears caches that rebuild themselves, scratch folders no session has touched for a week, and the
                       finished worktrees (clean, already in origin/main, nothing open in them, untouched a day; seven for
                       any but the METRONOME's own)
    under 20 GB        still, after that: warns the user, and ~/.daemons/LOW-SPACE holds new METRONOME sessions until
                       25 GB is free (sessions already running are left to finish)
    the song maker     restarted once idle, which unloads it: loaded, it holds 23 GB of memory, most of it swapped to disk
    at night           what has sat in Downloads for 30 days is copied to the drive, compared byte for byte, and only then
                       removed here. Anything that looks like keys or passwords stays where it is, as does a folder with
                       links or a git checkout in it. Xcode archives go the same way after 14 days, to XCODE ARCHIVES beside
                       that folder. A drive that is a network share ("share") is mounted first.

It never touches conversations, uncommitted work, or any folder not named here. This Mac's choices are in
~/.daemons/caretaker.json: {"archive": "/Volumes/X/Folder", "volume": "/Volumes/X", "share": "smb://user@host/X",
"song_maker": true, "alerts": "user@host"} -- "alerts" is where a warning is left for Hermes to send; left out, it is this Mac.
"python" is the one launchd runs, for a Mac where macOS refuses the usual one the files: with Xcode chosen, /usr/bin/python3
counts as Xcode in Full Disk Access.
"""
import argparse
import filecmp
import json
import os
import plistlib
import re
import shlex
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME = Path(os.environ.get("DAEMONS_HOME") or Path.home() / ".daemons")
GB, DAY = 10 ** 9, 86400
CLEAN, ALARM, CLEAR, AGAIN = 40, 20, 25, 12 * 3600      # GB, GB, GB, seconds between warnings
SCRATCH_DAYS, TREE_DAYS, SESSION_TREE_DAYS, DOWNLOAD_DAYS, XCODE_DAYS, SONG_IDLE = 7, 1, 7, 30, 14, 25 * 60
SONG = "http://127.0.0.1:8001"
# what rebuilds itself, and the programs that would mind its going while they run
CACHES = (("Library/Caches/CocoaPods", "pod"), ("Library/Caches/org.swift.swiftpm", "xcodebuild|swift-build|Xcode"),
          ("Library/Caches/Homebrew", "brew"), ("Library/Caches/pip", "pip|pip3"), (".npm/_cacache", "npm|npx"),
          (".cache/uv", "uv|uvx"), ("Library/Developer/Xcode/DerivedData", "xcodebuild|Xcode"))
LANES = ("game", "story", "audio", "art", "docs", "ops", "playground", "hub", "writer", "checker", "plates", "reader", "outward", "inward")      # metronome.py's DESK
LANE_TREE = re.compile(rf"lane-|({'|'.join(LANES)})-[A-Z]-\d")                      # lane-game-C-222, or hub-T-711
PRIVATE = re.compile(r"backup.?code|recovery|passw|secret|credential|private.?key|\.(pem|p12|p8|key|kdbx|env|mobileprovision)$", re.I)
UNFINISHED = re.compile(r"\.(download|crdownload|part|partial)$", re.I)
ACT = False


def say(*words):
    print(time.strftime("%Y-%m-%d %H:%M"), "" if ACT else "(would)", *words, flush=True)


def run(*cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def read(path, default):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return default


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=1))


def free():
    return shutil.disk_usage(Path.home()).free / GB


def newest(path):
    """When anything in here last changed or arrived; links are never followed."""
    def at(p):
        s = os.lstat(p)
        return max(s.st_mtime, s.st_ctime, getattr(s, "st_birthtime", 0))
    top = at(path)
    if os.path.isdir(path) and not os.path.islink(path):
        for d, dirs, files in os.walk(path):
            for n in dirs + files:
                try:
                    top = max(top, at(os.path.join(d, n)))
                except OSError:
                    top = time.time()      # it changed as we looked: in use
    return top


def open_paths():
    """Every path a process of ours has open or is sitting in. None when it can't be read: then nothing is cleared."""
    out = run("lsof", "-nP", "-u", str(os.getuid()), "-Fn").stdout
    return {l[1:] for l in out.splitlines() if l.startswith("n/")} or None


def busy(path, opened):
    # /tmp is /private/tmp, and lsof gives the real one
    real = os.path.realpath(path)
    return any(p == real or p.startswith(real + "/") for p in opened)


def remove(path, why):
    say("clear", path, f"({why})")
    if ACT:
        shutil.rmtree(path, ignore_errors=True)


# ---- clearing --------------------------------------------------------------------------------------------------------
def clear_caches(opened):
    for rel, users in CACHES:
        p = Path.home() / rel
        if p.is_symlink() or not p.is_dir() or busy(p, opened):
            continue
        if run("pgrep", "-x", users).returncode == 0:
            continue
        remove(p, "a cache that rebuilds itself")


def clear_scratch(opened, base=None, now=None):
    base = Path(base or f"/private/tmp/claude-{os.getuid()}/s")
    for d in sorted(base.iterdir()) if base.is_dir() else ():
        if re.fullmatch(r"\d+", d.name) and d.is_dir() and not d.is_symlink() and not busy(d, opened) \
                and newest(d) < (now or time.time()) - SCRATCH_DAYS * DAY:
            remove(d, f"a session's scratch folder, untouched {SCRATCH_DAYS} days")


def clear_trees(opened):
    """Any finished worktree that nothing is open in. The branch stays, and git itself refuses to remove one with
    changes."""
    for w in sorted((ROOT / ".claude" / "worktrees").glob("*")):
        git = ("git", "-C", str(w))
        if w.is_symlink() or not (w / ".git").is_file() or busy(w, opened):
            continue
        status = run(*git, "status", "--porcelain")
        ignored = run(*git, "ls-files", "-o", "-i", "--exclude-standard", "--directory")
        merged = run(*git, "merge-base", "--is-ancestor", "HEAD", "origin/main")
        if status.returncode or status.stdout or ignored.returncode or merged.returncode:
            continue
        if any(not (w / f.rstrip("/")).is_symlink() and "__pycache__" not in f and not f.endswith(".DS_Store")
               for f in ignored.stdout.splitlines()):
            continue
        days = TREE_DAYS if LANE_TREE.match(w.name) else SESSION_TREE_DAYS
        if newest(w) > time.time() - days * DAY:
            continue
        say("remove worktree", w.name, "(finished and merged)")
        if ACT:
            r = run("git", "-C", str(ROOT), "worktree", "remove", str(w))
            if r.returncode:
                say("  kept:", r.stderr.strip())


# ---- the song maker --------------------------------------------------------------------------------------------------
def api(path):
    with urllib.request.urlopen(SONG + path, timeout=10) as r:
        return json.load(r)["data"]


def song_idle(state, health, jobs, now):
    """Pure: whether to unload it, having noted in `state` when it was last seen at work."""
    loaded = health.get("models_initialized") or health.get("llm_initialized")
    working = jobs.get("running") or jobs.get("queued")
    if not loaded or working or state.get("song_jobs") != jobs.get("total"):
        state.update(song_jobs=jobs.get("total"), song_at=now if loaded else 0)
        return False
    if not state.get("song_at"):
        state["song_at"] = now
    return now - state["song_at"] >= SONG_IDLE


def song_maker(state):
    try:
        idle = song_idle(state, api("/health"), api("/v1/stats")["jobs"], time.time())
    except (OSError, ValueError, KeyError):
        return
    if idle:
        say("unload the idle song maker")
        if ACT:
            run("launchctl", "kickstart", "-k", f"gui/{os.getuid()}/com.musai.acestep-api")
            state["song_at"] = 0


# ---- low space -------------------------------------------------------------------------------------------------------
def warn(conf, text):
    say("warn:", text)
    if not ACT:
        return
    name = f"{int(time.time())}-{os.getuid()}.txt"
    if conf.get("alerts"):
        run("ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", conf["alerts"],
            f"mkdir -p ~/.daemons/caretaker/alerts && cat > ~/.daemons/caretaker/alerts/{shlex.quote(name)}", input=text)
    else:
        d = HOME / "caretaker" / "alerts"
        d.mkdir(parents=True, exist_ok=True)
        (d / name).write_text(text)
    run("osascript", "-e", "on run a", "-e", 'display notification (item 1 of a) with title "DAEMONS caretaker"', "-e", "end run", text)


def low_space(conf, state, left, now):
    flag = HOME / "LOW-SPACE"
    if left < ALARM:
        if ACT:
            HOME.mkdir(parents=True, exist_ok=True)
            flag.write_text(f"{left:.0f} GB free\n")
        if now - state.get("warned", 0) > AGAIN:
            state["warned"] = now
            name = run("scutil", "--get", "ComputerName").stdout.strip() or "This Mac"
            warn(conf, f"{name} has {left:.0f} GB free, even after clearing its caches. New daemon sessions will wait until it has {CLEAR}.")
    elif left >= CLEAR and flag.exists():
        say("enough space again: daemon sessions may start")
        state["warned"] = 0
        if ACT:
            flag.unlink()


# ---- filing on the drive ---------------------------------------------------------------------------------------------
def tree(path, private=True):
    """{relative path: size} of every file; None if there is anything here this does not copy faithfully."""
    if os.path.islink(path):
        return None
    if os.path.isfile(path):
        return {"": os.path.getsize(path)}
    out = {}
    for d, dirs, files in os.walk(path):
        for n in dirs + files:
            p = os.path.join(d, n)
            if os.path.islink(p) or n == ".git" or not (os.path.isdir(p) or os.path.isfile(p)):
                return None
            if os.path.isfile(p):
                if private and PRIVATE.search(n):
                    return None
                out[os.path.relpath(p, path)] = os.path.getsize(p)
    return out


def same(a, b, files):
    return all(filecmp.cmp(os.path.join(a, f) if f else a, os.path.join(b, f) if f else b, shallow=False) for f in files)


def archive(src, dest_dir, private=True):
    """Copy, compare, then remove the original. True when it went; on any doubt the original stays."""
    files, at = tree(src, private), newest(src)
    if files is None:
        return False
    try:
        os.makedirs(dest_dir, exist_ok=True)
    except OSError as e:      # a drive that can be seen but not written to
        say("kept", src.name, f"({e})"[:200])
        return False
    dest, n = os.path.join(dest_dir, src.name), 2
    while os.path.exists(dest):
        dest, n = os.path.join(dest_dir, f"{src.stem} ({n}){src.suffix}"), n + 1
    part = dest + ".partial"
    try:
        if os.path.isdir(part):
            shutil.rmtree(part)
        elif os.path.exists(part):
            os.unlink(part)
        (shutil.copytree if src.is_dir() else shutil.copy2)(src, part)
        filecmp.clear_cache()
        if not same(str(src), part, files) or tree(src, private) != files or newest(src) != at:
            raise OSError("the copy does not match")
        os.rename(part, dest)
    except (OSError, shutil.Error) as e:
        say("kept", src.name, f"({e})"[:200])
        return False
    shutil.rmtree(src) if src.is_dir() else src.unlink()
    return True


def drive(conf):
    """Whether there is a drive to file on, mounting it first when it is a network share."""
    volume, share = conf.get("volume"), conf.get("share")
    if not conf.get("archive") or not volume:
        return False
    if not os.path.ismount(volume) and share and ACT:
        try:
            run("osascript", "-e", "on run a", "-e", "mount volume (item 1 of a)", "-e", "end run", share, timeout=60)
        except subprocess.TimeoutExpired:
            pass
    if not os.path.ismount(volume):
        say("the drive is not here; filing waits:", volume)
        return False
    return True


def xcode_archives(conf, folder=None, now=None):
    now = now or time.time()
    base, dest = Path(folder or Path.home() / "Library/Developer/Xcode/Archives"), Path(conf["archive"]).parent / "XCODE ARCHIVES"
    for p in sorted(base.glob("*/*.xcarchive")):
        if p.is_symlink() or newest(p) > now - XCODE_DAYS * DAY:
            continue
        say("file", p.name, "->", dest)
        if ACT:
            # each holds a provisioning profile, which PRIVATE would otherwise keep here
            archive(p, str(dest / p.parent.name), private=False)


def downloads(conf, folder=None, now=None):
    dest = conf["archive"]
    now = now or time.time()
    try:
        items = sorted(Path(folder or Path.home() / "Downloads").iterdir())
    except OSError as e:
        say("Downloads can't be read:", e)
        return
    for p in items:
        if p.name.startswith(".") or p.is_symlink() or PRIVATE.search(p.name) or UNFINISHED.search(p.name):
            continue
        if newest(p) > now - DOWNLOAD_DAYS * DAY:
            continue
        say("file", p.name, "->", dest)
        if ACT:
            archive(p, os.path.join(dest, time.strftime("%Y-%m", time.localtime(newest(p)))))


# ---- launchd ---------------------------------------------------------------------------------------------------------
def install():
    python = read(HOME / "caretaker.json", {}).get("python", "/usr/bin/python3")
    agents, log = Path.home() / "Library" / "LaunchAgents", str(Path.home() / "Library" / "Logs" / "caretaker.log")
    for label, args, when in (("ca.codemusic.caretaker", ["--act"], {"StartInterval": 1800, "RunAtLoad": True}),
                              ("ca.codemusic.caretaker-night", ["--night", "--act"],
                               {"StartCalendarInterval": {"Hour": 4, "Minute": 10}})):
        path = agents / f"{label}.plist"
        path.write_bytes(plistlib.dumps({
            "Label": label, "ProgramArguments": [python, str(Path(__file__).resolve()), *args], **when,
            "EnvironmentVariables": {"PATH": "/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin"}, "LowPriorityIO": True,
            "ProcessType": "Background", "StandardOutPath": log, "StandardErrorPath": log}))
        run("launchctl", "bootout", f"gui/{os.getuid()}/{label}")
        time.sleep(1)
        r = run("launchctl", "bootstrap", f"gui/{os.getuid()}", str(path))
        print(label, "loaded" if not r.returncode else r.stderr.strip())


def main():
    global ACT
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--act", action="store_true")
    ap.add_argument("--night", action="store_true")
    ap.add_argument("--install", action="store_true")
    args = ap.parse_args()
    if args.install:
        return install()
    ACT = args.act
    conf, kept = read(HOME / "caretaker.json", {}), HOME / "caretaker" / "state.json"
    if args.night:
        if drive(conf):
            downloads(conf)
            xcode_archives(conf)
        return
    state = read(kept, {})
    if conf.get("song_maker"):
        song_maker(state)
    left = free()
    if left < CLEAN or not ACT:
        say(f"{left:.0f} GB free")
        opened = open_paths()
        if opened:
            # once a day, or every time when it is short: a Mac that sits just under CLEAN would never keep a cache
            if left < ALARM or time.time() - state.get("cleared", 0) > DAY:
                state["cleared"] = time.time()
                clear_caches(opened)
            clear_scratch(opened)
            clear_trees(opened)
        left = free()
    low_space(conf, state, left, time.time())
    if ACT:
        write(kept, state)


if __name__ == "__main__":
    sys.exit(main())
