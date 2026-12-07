#!/usr/bin/env python3
"""The clean-up list after a release (T-644; the user, 2026-11-25): listed, never deleted by itself.

    python3 tools/cleanup.py            # print the list
    python3 tools/cleanup.py --drift    # and ask check_generators.py --writes which drift has gone (about 3 minutes)
    python3 tools/cleanup.py --ticket   # open it as one ticket for lane ops (after a release: --drift --ticket)

    DRAFT    marks in the engine, by the ticket beside them, where that ticket is closed: the user may have signed off
    DEBUG    the DEBUG build's trial rows (a draft shown beside what it would replace): the trial may be over
    drift    generator_drift.json's entries whose tools no longer drift
    holds    THE METRONOME's locks nobody has beaten for six hours, worktrees whose folder is gone, and branches on
             GitHub already in main
"""
import collections, glob, json, os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GBA = os.path.join(ROOT, "engineGba")


def run(*cmd, cwd=ROOT):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True).stdout


def closed_tickets():
    """The ids struck out in the mirror, docs/TODO.md."""
    return set(re.findall(r"^\|\s*~~\*\*(T-\d+)\*\*~~", open(os.path.join(ROOT, "docs", "TODO.md"), encoding="utf-8").read(), re.M))


def drafts(closed):
    marks = collections.Counter()
    for line in run("git", "grep", "-hw", "DRAFT", "--", "src", "data", "include", cwd=GBA).splitlines():
        for t in set(re.findall(r"\bT-\d+\b", line)):
            marks[t] += 1
    rows = [(n, t) for t, n in marks.items() if t in closed]
    if not rows:
        return []
    rows.sort(key=lambda r: (-r[0], int(r[1][2:])))
    shown = ", ".join("%s %d" % (t, n) for n, t in rows[:15])
    return ["DRAFT marks beside closed tickets, if the user has signed them off: %s%s" % (
        shown, ", and %d tickets more" % (len(rows) - 15) if len(rows) > 15 else "")]


def debug_rows():
    out = []
    for f in sorted(glob.glob(os.path.join(GBA, "src", "daemons_debug*.c"))):
        for i, line in enumerate(open(f, encoding="utf-8"), 1):
            m = re.search(r'_\("([^"]+)"\).*//.*\b(T-\d+)\b.*\btrial\b', line)
            if m:
                out.append("DEBUG row \"%s\" (%s, %s:%d): is its trial over?" % (m[1], m[2], os.path.basename(f), i))
    return out


def drift():
    said = run(sys.executable, os.path.join(HERE, "check_generators.py"), "--writes")
    return ["generator_drift.json: %s no longer drifts" % n for n in re.findall(r"^\s*(\S+) no longer drifts", said, re.M)]


def holds():
    out = []
    for f in glob.glob(os.path.expanduser("~/.daemons/metronome/*.json")):
        if os.path.basename(f) in ("state.json", "settings.json"):
            continue
        hours = (time.time() - os.path.getmtime(f)) / 3600
        if hours > 6:
            out.append("THE METRONOME's lock %s, untouched for %d hours" % (os.path.basename(f), hours))
    for name, repo in (("DAEMONS", ROOT), ("engineGba", GBA)):
        gone = re.findall(r"^worktree (.+)\n(?:(?!\n\n).)*?^prunable", run("git", "worktree", "list", "--porcelain", cwd=repo), re.M | re.S)
        if gone:
            out.append("%s: %d worktree(s) whose folder is gone (git worktree prune)" % (name, len(gone)))
    for name, repo, main in (("DAEMONS", ROOT, "origin/main"), ("engineGba", GBA, "origin/context-content")):
        merged = [b.strip() for b in run("git", "branch", "-r", "--merged", main, cwd=repo).splitlines()
                  if b.strip().startswith("origin/") and "->" not in b and b.strip() not in (main, "origin/master", "origin/main")]
        if merged:
            out.append("%s: %d branch(es) on GitHub already in %s" % (name, len(merged), main))
    return out


def main():
    found = drafts(closed_tickets()) + debug_rows() + (drift() if "--drift" in sys.argv else []) + holds()
    for line in found:
        print("  - " + line)
    if not found:
        print("  nothing to clean up")
    elif "--ticket" in sys.argv:
        return subprocess.run([sys.executable, os.path.join(HERE, "tickets.py"), "new", "--lane", "ops", "--project", "daemons",
                               "--title", "The clean-up list after the release", "--body", "; ".join(found),
                               "--where", "tools/cleanup.py", "--from", "T-644, after a release"]).returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())
