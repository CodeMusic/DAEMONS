#!/usr/bin/env python3
"""T-718: what on this machine listens to more than this machine, and is it meant to?

    python3 tools/listeners.py                     every such listener this machine does not know; exit 1 if there is one
    python3 tools/listeners.py --all               the known ones too
    python3 tools/listeners.py --allow 4740 "EUDAIMONIA's player"     know this port from now on (--forget 4740)
    python3 tools/listeners.py --allow rapportd "macOS, its ports move"     or a program, whatever its port

A listener bound to loopback, 127.0.0.1 or ::1, is nobody else's business and never shown. The known ones are kept in
~/.daemons/listeners.json, on the machine, never in this public repository. It reads, and stops nothing. Without sudo it
sees this user's own programs alone, which is where a server left behind would be.
"""
import datetime, json, os, re, subprocess, sys

KNOWN = os.path.expanduser(os.environ.get("DAEMONS_LISTENERS", "~/.daemons/listeners.json"))


def parse(out):
    """lsof -F pcn -> {(pid, program, port)}, loopback left out"""
    found, pid, prog = set(), "", ""
    for line in out.splitlines():
        k, v = line[:1], line[1:]
        if k == "p":
            pid = v
        elif k == "c":
            prog = v
        elif k == "n":
            host, _, port = v.rpartition(":")
            if port.isdigit() and not re.fullmatch(r"127\.[\d.]+|\[::1\]|localhost|\[fe80:.*lo0\]", host):
                found.add((pid, prog, int(port)))
    return found


def run(*a):
    return subprocess.run(a, capture_output=True, text=True).stdout


def known():
    try:
        return json.load(open(KNOWN))
    except FileNotFoundError:
        return {}


def keep(k):
    os.makedirs(os.path.dirname(KNOWN), exist_ok=True)
    with open(KNOWN + ".new", "w") as f:
        json.dump(k, f, indent=1, sort_keys=True)
    os.replace(KNOWN + ".new", KNOWN)


def main(argv):
    k = known()
    if argv[:1] == ["--allow"] and len(argv) == 3:
        k[argv[1]] = argv[2]
        return keep(k)
    if argv[:1] == ["--forget"] and len(argv) == 2:
        k.pop(argv[1], None)
        return keep(k)
    if argv not in ([], ["--all"]):
        sys.exit(__doc__)
    out = run("lsof", "+c0", "-nP", "-iTCP", "-sTCP:LISTEN", "-FpcnT")
    if not out:
        sys.exit("listeners: lsof said nothing, so nothing is known")
    new = 0
    for pid, prog, port in sorted(parse(out), key=lambda x: x[2]):
        why = k.get(str(port)) or k.get(prog.replace("\\x20", " "))
        if why and not argv:
            continue
        new += not why
        line = run("ps", "-o", "lstart=,command=", "-p", pid).strip()
        when, cmd = " ".join(line.split()[:5]), " ".join(line.split()[5:])
        cwd = next((l[1:] for l in run("lsof", "-a", "-p", pid, "-d", "cwd", "-Fn").splitlines() if l[:1] == "n"), "")
        print(f"  {'known  ' if why else 'UNKNOWN'} :{port}  {why or f'{cmd[:110]}  (pid {pid}, in {cwd}, since {when})'}")
    print(f"listeners: {new} unknown" if new else "listeners: every one is known")
    return 1 if new else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
