#!/usr/bin/env python3
"""throttle.py -- keeps Claude sessions from freezing a Mac (the user, 2026-12-09), on roverbyteseer and the laptop.

    python3 tools/throttle.py            # what it sees now and what it would do (changes nothing)
    python3 tools/throttle.py --run      # the governor itself: launchd keeps it running
    python3 tools/throttle.py --install  # write and load this Mac's launchd agent

A Claude session is a `claude` process and everything it started: its builds, tests, emulators. While the whole Mac
is under the CEILING (85% of every core, by default) nothing is touched. Above it, the sessions share what is left
fairly: each gets an equal part, a session that wants less than its part gives the rest to the others, and a session
that wants more is paused for a fraction of every two seconds (SIGSTOP, then SIGCONT) so that it uses no more than its
part. Nothing else is ever paused -- not the app, not the system, not a server -- and every paused process is let go
when the governor stops, and again when it starts, should it have died holding one.

While the sessions are held back for a minute, or memory is critical, ~/.daemons/BUSY holds new METRONOME sessions;
two calm minutes clear it. This Mac's choices are in ~/.daemons/throttle.json: {"ceiling": 85} (a percentage of every
core), {"floor": 25} (what the sessions keep however busy the rest of the Mac is).
"""
import argparse
import json
import os
import plistlib
import re
import signal
import subprocess
import time
from pathlib import Path

HOME = Path(os.environ.get("DAEMONS_HOME") or Path.home() / ".daemons")
CORES = os.cpu_count() or 1
TICK, IDLE_TICK = 2.0, 5.0              # seconds: a pause cycle while throttling; a look while calm
MOST_PAUSED = 0.9                       # never paused for more of a cycle than this
HOLD_AFTER, CALM_AFTER = 60, 120        # seconds over the ceiling before BUSY; seconds calm before it goes
SESSION = re.compile(r"(^|/)claude$")   # the CLI, however it was installed: ~/.local/bin/claude, the app's claude-code
ME = os.getuid()


def say(*words):
    print(time.strftime("%Y-%m-%d %H:%M:%S"), *words, flush=True)


def read(path, default):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return default


def cpu_seconds(t):
    """ps's TIME, as m:ss.ss or h:mm:ss, in seconds."""
    parts = [float(p) for p in t.replace("-", ":").split(":")]
    s = 0.0
    for p in parts:
        s = s * 60 + p
    return s


def processes():
    """{pid: (ppid, uid, cpu seconds so far, command, terminal)} for every process."""
    out = subprocess.run(["ps", "-Ao", "pid=,ppid=,uid=,time=,tty=,comm="], capture_output=True, text=True).stdout
    procs = {}
    for line in out.splitlines():
        f = line.split(None, 5)
        if len(f) == 6:
            try:
                procs[int(f[0])] = (int(f[1]), int(f[2]), cpu_seconds(f[3]), f[5], f[4])
            except ValueError:
                pass
    return procs


def sessions(procs, spare=(), match=SESSION):
    """{root pid: [every pid in that session]}: each of my claude processes with no claude above it, and below it.
    `spare` (the governor and whatever started it) is never put in a session. A claude started in a Terminal is left
    out of its own session: it is the shell's job, and pausing it would hand the Terminal back to the shell."""
    def root(pid):
        top, seen = None, set()
        while pid in procs and pid not in seen and pid > 1:
            seen.add(pid)
            ppid, uid, _, cmd, _ = procs[pid]
            if uid == ME and match.search(cmd):
                top = pid
            pid = ppid
        return top
    groups = {}
    for pid, (_, uid, _, _, tty) in procs.items():
        if uid != ME or pid in spare:
            continue
        r = root(pid)
        if r is not None:
            group = groups.setdefault(r, [])
            if not (pid == r and tty not in ("??", "-", "")):
                group.append(pid)
    return groups


def lineage(pid, procs):
    out = set()
    while pid in procs and pid not in out and pid > 1:
        out.add(pid)
        pid = procs[pid][0]
    return out


def shares(wants, room):
    """Max-min fairness: {group: cores} from what each wants, never more than `room` in all."""
    give, left, waiting = {}, room, sorted(wants, key=wants.get)
    while waiting:
        part = left / len(waiting)
        g = waiting[0]
        if wants[g] <= part:
            give[g] = wants[g]
            left -= wants[g]
            waiting.pop(0)
        else:
            for g in waiting:
                give[g] = part
            break
    return give


def paused_fractions(wants, room):
    """{group: fraction of a cycle to pause it} so the sessions together fit in `room` cores."""
    if sum(wants.values()) <= room:
        return {}
    give = shares(wants, room)
    return {g: min(MOST_PAUSED, 1 - give[g] / w) for g, w in wants.items() if w > 0 and give[g] < w * 0.98}


def pressure():
    """The kernel's memory pressure: 1 normal, 2 warning, 4 critical."""
    try:
        return int(subprocess.run(["sysctl", "-n", "kern.memorystatus_vm_pressure_level"],
                                  capture_output=True, text=True).stdout.strip() or 1)
    except ValueError:
        return 1


class Governor:
    def __init__(self, conf, act=True):
        self.act = act
        self.ceiling = CORES * conf.get("ceiling", 85) / 100
        self.floor = CORES * conf.get("floor", 25) / 100
        self.last, self.at = {}, None            # pid -> cpu seconds at the last look, and when
        self.wants = {}                          # session root -> cores it would use unpaused (smoothed)
        self.paused = {}                         # session root -> fraction paused in the cycle just run
        self.stopped = set()
        self.over_since = self.calm_since = None
        self.holding = (HOME / "BUSY").exists()
        self.throttling = False
        self.kept = HOME / "throttle" / "stopped.json"
        self.match = re.compile(conf["match"]) if conf.get("match") else SESSION   # a test's own sessions only

    # ---- pausing, and always letting go -----------------------------------------------------------------------------
    def stop(self, pids):
        for p in pids:
            try:
                os.kill(p, signal.SIGSTOP)
                self.stopped.add(p)
            except OSError:
                pass

    def cont(self, pids):
        for p in list(pids):
            try:
                os.kill(p, signal.SIGCONT)
            except OSError:
                pass
            self.stopped.discard(p)

    def let_go(self):
        self.cont(self.stopped)
        for p in read(self.kept, []):   # a governor that died holding these
            try:
                os.kill(p, signal.SIGCONT)
            except OSError:
                pass
        self.kept.unlink(missing_ok=True)

    # ---- one look ---------------------------------------------------------------------------------------------------
    def look(self):
        """Reads what each process used since the last look. Returns (procs, sessions, {root: cores}, others)."""
        now, procs = time.monotonic(), processes()
        spare = lineage(os.getpid(), procs)
        groups = sessions(procs, spare, self.match)
        used, gap = {}, (now - self.at) if self.at else None
        if gap:
            mine = {p for ps in groups.values() for p in ps}
            others = 0.0
            for pid, (_, _, cpu, _, _) in procs.items():
                d = max(0.0, cpu - self.last.get(pid, 0.0)) / gap if pid in self.last else 0.0
                if pid in mine:
                    continue
                others += d
            for r, ps in groups.items():
                # a process born since the last look: all its time is since then
                used[r] = sum(max(0.0, procs[p][2] - self.last.get(p, 0.0)) for p in ps) / gap
        else:
            others = 0.0
        self.last = {pid: v[2] for pid, v in procs.items()}
        self.at = now
        return procs, groups, used, others

    def decide(self, groups, used, others):
        """{root: fraction to pause} for the next cycle, from what each used while it was (partly) paused."""
        for r in list(self.wants):
            if r not in groups:
                del self.wants[r]
        for r, u in used.items():
            ran = 1 - self.paused.get(r, 0.0)
            want = u / max(ran, 1 - MOST_PAUSED)
            self.wants[r] = want if r not in self.wants else 0.5 * self.wants[r] + 0.5 * want
        room = max(self.floor, self.ceiling - others)
        return paused_fractions({r: w for r, w in self.wants.items() if w > 0.05}, room), room

    def hold(self, over, now):
        """~/.daemons/BUSY while the sessions are held back a minute or memory is critical; gone after two calm."""
        critical = pressure() >= 4
        if over or critical:
            self.calm_since = None
            self.over_since = self.over_since or now
            if not self.holding and (critical or now - self.over_since >= HOLD_AFTER):
                self.holding = True
                HOME.mkdir(parents=True, exist_ok=True)
                (HOME / "BUSY").write_text(time.strftime("%Y-%m-%d %H:%M ") +
                                           ("memory is critical" if critical else "sessions held back") + "\n")
                say("BUSY: new METRONOME sessions wait", "(memory is critical)" if critical else "")
        else:
            self.over_since = None
            self.calm_since = self.calm_since or now
            if self.holding and now - self.calm_since >= CALM_AFTER:
                self.holding = False
                (HOME / "BUSY").unlink(missing_ok=True)
                say("calm again: BUSY cleared")

    def cycle(self):
        procs, groups, used, others = self.look()
        if not used:            # the first look only sets the baseline
            time.sleep(1)
            return
        pause, room = self.decide(groups, used, others)
        self.hold(bool(pause), time.time())
        if bool(pause) != self.throttling:
            self.throttling = bool(pause)
            if pause:
                say(f"throttling: {len(pause)} of {len(self.wants)} sessions held back; they want "
                    f"{sum(self.wants.values()):.1f} cores, {room:.1f} are theirs (the rest of the Mac uses "
                    f"{others:.1f} of {CORES})")
            else:
                say("calm: nothing held back")
        if not pause:
            self.paused = {}
            time.sleep(TICK if self.wants and sum(self.wants.values()) > room * 0.7 else IDLE_TICK)
            return
        start = time.monotonic()
        self.kept.parent.mkdir(parents=True, exist_ok=True)
        self.kept.write_text(json.dumps(sorted(p for r in pause for p in groups[r])))
        try:
            for r in pause:
                self.stop(groups[r])
            for r, f in sorted(pause.items(), key=lambda kv: kv[1]):
                time.sleep(max(0.0, start + f * TICK - time.monotonic()))
                self.cont(groups[r])
        finally:
            self.cont(self.stopped)
            self.kept.unlink(missing_ok=True)
        self.paused = pause
        time.sleep(max(0.0, start + TICK - time.monotonic()))


def report(conf):
    g = Governor(conf, act=False)
    g.look()
    time.sleep(2)
    procs, groups, used, others = g.look()
    pause, room = g.decide(groups, used, others)
    print(f"{CORES} cores; ceiling {g.ceiling:.1f}, floor {g.floor:.1f}; the rest of the Mac uses {others:.1f}, "
          f"so the sessions may have {room:.1f}")
    print(f"{len(groups)} sessions use {sum(used.values()):.1f} cores; memory pressure {pressure()}; "
          f"BUSY {'is' if (HOME / 'BUSY').exists() else 'is not'} set")
    for r, u in sorted(used.items(), key=lambda kv: -kv[1])[:8]:
        if u >= 0.05:
            print(f"  {r:>6}  {u:4.1f} cores  {len(groups[r]):3} processes" +
                  (f"  would be paused {pause[r]:.0%}" if r in pause else ""))
    if not pause:
        print("nothing would be held back")


# ---- launchd ---------------------------------------------------------------------------------------------------------
def install():
    label = "ca.codemusic.throttle"
    agents, log = Path.home() / "Library" / "LaunchAgents", str(Path.home() / "Library" / "Logs" / "throttle.log")
    path = agents / f"{label}.plist"
    # not Background: a governor throttled by the load it is there to hold back would never act
    path.write_bytes(plistlib.dumps({
        "Label": label, "ProgramArguments": ["/usr/bin/python3", str(Path(__file__).resolve()), "--run"],
        "RunAtLoad": True, "KeepAlive": True, "ThrottleInterval": 10, "ProcessType": "Interactive",
        "EnvironmentVariables": {"PATH": "/usr/bin:/bin:/usr/sbin:/sbin"},
        "StandardOutPath": log, "StandardErrorPath": log}))
    subprocess.run(["launchctl", "bootout", f"gui/{ME}/{label}"], capture_output=True)
    time.sleep(1)
    r = subprocess.run(["launchctl", "bootstrap", f"gui/{ME}", str(path)], capture_output=True, text=True)
    print(label, "loaded" if not r.returncode else r.stderr.strip())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--install", action="store_true")
    args = ap.parse_args()
    if args.install:
        return install()
    conf = read(HOME / "throttle.json", {})
    if not args.run:
        return report(conf)
    g = Governor(conf)
    g.let_go()

    def end(*_):
        raise SystemExit(0)
    signal.signal(signal.SIGTERM, end)
    signal.signal(signal.SIGHUP, end)
    say(f"governing: {CORES} cores, ceiling {g.ceiling:.1f}, floor {g.floor:.1f}")
    try:
        while True:
            g.cycle()
    finally:
        g.let_go()
        say("stopped: everything let go")


if __name__ == "__main__":
    main()
