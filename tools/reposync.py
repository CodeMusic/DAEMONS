#!/usr/bin/env python3
"""reposync.py -- keeps every repository in ~/Projects in step with GitHub, on roverbyteseer and the laptop (T-639).

    python3 tools/reposync.py              # fetch, and say what it would do (no checkout, branch or remote is changed)
    python3 tools/reposync.py --act        # do it
    python3 tools/reposync.py --only NAME  # one repository (repeatable)
    python3 tools/reposync.py --install    # write and load this Mac's launch agent, every half hour (--uninstall)

    behind             fast-forwarded; git itself refuses where uncommitted work is in the way, and that is reported
    ahead              pushed, once the newest commit is QUIET minutes old and check_secrets.py has read what
                       those commits add, and their messages
    both               the local-only commits are rebased in a throwaway worktree. Only if that is clean are they pushed
                       and the checkout moved, the old tip kept as refs/reposync/<branch>/<time>
    conflicts, or anything unusual   left exactly as it is, and reported once for a person

It never stashes, forces, merges, deletes a branch or commits. It leaves alone: linked worktrees, second copies of a repository
(a folder not named after it), any branch but the project's own, a merge or rebase in progress, and everything while
a release, a ROM build or check_generators runs. Only the `daemons` repositories are changed; CodeMusic's others are
fetched and reported, and anyone else's are not touched at all.

This Mac's choices are in ~/.daemons/reposync.json: {"also": ["PulseEntrain"], "skip": ["daemons-x"], "push": false}
-- "also" treats more of CodeMusic's repositories as ours, "push": false only ever pulls here.
"""
import argparse
import fcntl
import json
import os
import plistlib
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import caretaker

PROJECTS = Path.home() / "Projects"
HOME = caretaker.HOME
CHECK = Path(__file__).resolve().with_name("check_secrets.py")
LABEL = "ca.codemusic.reposync"
OWNER = "CodeMusic"
OURS = re.compile(r"^(DAEMONS|daemons-.+|.+-daemons)$")
BRANCHES = {"main", "context-content"}
QUIET = 30                                  # minutes a commit rests before it is pushed: its session may still be amending
HOLDS = Path.home() / ".cache" / "daemons"  # the release holds tickets_nightly.sh reads (T-603)
# [Pp]: macOS shows a running script as .../Python.app/Contents/MacOS/Python
BUILDS = (r"^[^ ]*[Pp]ython[0-9.]*( -[^ ]+)* [^ ]*(romrelease|check_fresh_clone|ghrelease|releasedocs|check_generators)\.py"
          r"|^[^ ]*make .*(firered|leafgreen)")
ENV = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_SSH_COMMAND": "ssh -o BatchMode=yes -o ConnectTimeout=10", "LC_ALL": "C"}


class Person(Exception):
    """Something a person has to settle; nothing was changed."""


def git(repo, *args, ok=True):
    try:
        r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, env=ENV, timeout=600)
    except subprocess.TimeoutExpired:
        raise Person(f"git {args[0]} took over ten minutes")
    if ok and r.returncode:
        lines = (r.stderr or r.stdout).strip().splitlines()
        if re.search(r"-25308|could not read Username|Authentication failed", r.stderr):   # -25308: a keychain closed to ssh
            raise Person("GitHub's sign-in is not available to this session")
        raise Person(f"git {args[0]} failed: {lines[0] if lines else r.returncode}")
    return r.stdout.strip() if ok else r


def building():
    if (HOLDS / "release.hold").exists() or any((HOLDS / "release.hold.d").glob("*")):
        return "a release hold is on"
    return "a release, a ROM build or check_generators is running" if subprocess.run(["pgrep", "-f", BUILDS], capture_output=True).stdout else ""


def origin(repo):
    """(owner, name) on GitHub, or None."""
    m = re.search(r"github\.com[:/]([^/]+)/(.+?)(?:\.git)?/?$", git(repo, "remote", "get-url", "origin", ok=False).stdout.strip())
    return m.groups() if m else None


def busy(repo):
    d = Path(git(repo, "rev-parse", "--absolute-git-dir"))
    for name in ("index.lock", "MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "BISECT_LOG", "rebase-merge", "rebase-apply"):
        if (d / name).exists():
            return name
    return ""


def secrets_ok(repo, base, tip):
    """The commits themselves, not the files on disk: a line corrected since, or removed by a later commit, still goes out."""
    return not subprocess.run([sys.executable, str(CHECK), "--outgoing", str(repo), base, tip], capture_output=True, env=ENV).returncode


def in_the_way(repo, old, new):
    """Files the new commits bring in that are already on disk untracked or ignored: moving there would overwrite them."""
    added = git(repo, "diff", "--name-only", "--no-renames", "--diff-filter=A", "-z", old, new).split("\0")
    return [f for f in added if f and os.path.lexists(repo / f)]


def rebased(repo, old, up):
    """The local-only commits on top of `up`, made in a throwaway worktree; the checkout is not touched."""
    with tempfile.TemporaryDirectory(prefix="reposync-") as t:
        tree = Path(t) / "tree"
        quiet = ("-c", "core.hooksPath=/dev/null", "-c", "rebase.autoStash=false", "-c", "rebase.updateRefs=false")
        try:
            git(repo, *quiet, "worktree", "add", "-q", "--detach", str(tree), old)
            r = git(tree, *quiet, "rebase", "-q", up, ok=False)
            if r.returncode:
                files = git(tree, "diff", "--name-only", "--diff-filter=U", ok=False).stdout.split()
                raise Person("its local commits conflict with GitHub's" + (f" in {', '.join(files[:5])}" if files else ""))
            return git(tree, "rev-parse", "HEAD")
        finally:
            git(repo, "worktree", "remove", "--force", str(tree), ok=False)


def push(repo, sha, branch):
    r = git(repo, "push", "-q", "origin", f"{sha}:refs/heads/{branch}", ok=False)
    if r.returncode:
        why = [x for x in r.stderr.splitlines() if "rejected" in x or "fatal" in x or "error" in x]
        raise Person(f"the push was refused: {why[0].strip() if why else r.stderr.strip()[:160]}")


def sync(repo, ours, act, may_push=True, secrets=secrets_ok, now=None):
    """One repository: what was done, or would be. Raises Person, having changed nothing, where one is needed."""
    branch = git(repo, "branch", "--show-current")
    stuck = busy(repo)
    if stuck:
        return f"left alone: {stuck} is there, someone is in the middle of something"
    if branch not in BRANCHES:
        return f"left alone: on {branch or 'no branch'}"
    up = f"refs/remotes/origin/{branch}"
    git(repo, "fetch", "-q", "origin")
    if git(repo, "rev-parse", "-q", "--verify", up, ok=False).returncode:
        raise Person(f"{branch} is not on GitHub")
    if git(repo, "rev-parse", "-q", "--verify", "HEAD", ok=False).returncode:
        raise Person("nothing is checked out here: it was cloned without its first checkout")
    old, new = git(repo, "rev-parse", "HEAD"), git(repo, "rev-parse", up)
    behind, ahead = map(int, git(repo, "rev-list", "--left-right", "--count", f"{new}...{old}").split())
    if not (ahead or behind):
        return "in step"
    if not ours:
        return f"{ahead} to push, {behind} to pull (not a daemons repository: only reported)"

    if not ahead:
        if not act:
            return f"fast-forward {behind}"
        # --no-overwrite-ignore: git otherwise writes over an ignored file that a commit now tracks
        r = git(repo, "-c", "merge.autoStash=false", "merge", "-q", "--ff-only", "--no-overwrite-ignore", new, ok=False)
        if r.returncode:
            files = [x.strip() for x in r.stderr.splitlines() if x.startswith("\t")]
            raise Person(f"{behind} to pull, but uncommitted work is in the way" + (f": {', '.join(files[:5])}" if files else ""))
        return f"fast-forwarded {behind}"

    if not may_push:
        raise Person(f"{ahead} to push, and this Mac only pulls")
    age = ((now or time.time()) - int(git(repo, "log", "-1", "--format=%ct", old))) / 60
    if age < QUIET:
        return f"{ahead} to push, waiting: the newest commit is {max(0, age):.0f} minutes old"
    if behind:
        if git(repo, "rev-list", "--merges", f"{new}..{old}"):
            raise Person(f"{ahead} to push, {behind} to pull, and the local commits include a merge")
        if int(git(repo, "rev-list", "--count", old, "--not", "--remotes")) != ahead:
            raise Person(f"{ahead} to push, {behind} to pull, and some local commits are on another GitHub branch too")
        first = git(repo, "rev-list", "--reverse", f"{new}..{old}").split()[0]
        others = set(git(repo, "for-each-ref", "--contains", first, "--format=%(refname:short)", "refs/heads").split()) - {branch}
        if others:
            raise Person(f"{ahead} to push, {behind} to pull, and {', '.join(sorted(others))} is built on the local commits")
        if git(repo, "status", "--porcelain", "--untracked-files=no"):
            raise Person(f"{ahead} to push, {behind} to pull, and there is uncommitted work")
    if not act:
        return f"rebase {ahead} onto {behind} new, then push" if behind else f"push {ahead}"
    tip = rebased(repo, old, new) if behind else old
    if not secrets(repo, new, tip):
        raise Person(f"{ahead} to push, but check_secrets.py --outgoing does not pass them")
    if not behind:
        push(repo, tip, branch)
        return f"pushed {ahead}"

    way = in_the_way(repo, old, tip)
    if way:
        raise Person(f"{behind} to pull, but untracked files are in the way: {', '.join(way[:5])}")
    if git(repo, "rev-parse", "HEAD") != old or git(repo, "status", "--porcelain", "--untracked-files=no"):
        return "left alone: someone began working in it"
    kept = f"refs/reposync/{branch}/{time.strftime('%Y%m%d-%H%M%S')}"
    git(repo, "update-ref", kept, old)
    try:
        push(repo, tip, branch)
    except Person:
        git(repo, "update-ref", "-d", kept, ok=False)   # the checkout still has it; one more each half hour otherwise
        raise
    if git(repo, "rev-parse", "HEAD") != old or git(repo, "reset", "-q", "--keep", tip, ok=False).returncode:
        raise Person(f"its {ahead} commits were rebased and pushed, but the checkout changed meanwhile and was not moved")
    return f"rebased {ahead} onto {behind} new, and pushed"


def repos(conf, only=()):
    """(path, ours) for every repository's own checkout: not a linked worktree, not a second copy, not anyone else's."""
    for d in sorted(PROJECTS.iterdir()):
        if d.is_symlink() or not (d / ".git").is_dir() or (only and d.name not in only):
            continue
        o = origin(d)
        if not o or o[0].lower() != OWNER.lower() or o[1].lower() != d.name.lower() or d.name in conf.get("skip", []):
            continue
        yield d, bool(OURS.match(d.name)) or d.name in conf.get("also", [])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for flag in ("--act", "--install", "--uninstall"):
        ap.add_argument(flag, action="store_true")
    ap.add_argument("--only", action="append", default=[])
    a = ap.parse_args()
    if a.install or a.uninstall:
        return install(a.uninstall)
    HOME.mkdir(parents=True, exist_ok=True)
    with open(HOME / "reposync.lock", "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            print("reposync: already running")
            return 0
        return every(a)


def every(a):
    conf_file, state_file = HOME / "reposync.json", HOME / "reposync-state.json"
    conf = json.loads(conf_file.read_text()) if conf_file.exists() else {}
    told = json.loads(state_file.read_text()) if state_file.exists() else {}
    print(time.strftime("%Y-%m-%d %H:%M"), "" if a.act else "(would)", flush=True)
    need = {}
    for repo, ours in repos(conf, a.only):
        why = building()
        if why:
            print(f"  stopped: {why}")
            return 0
        try:
            said = sync(repo, ours, a.act, conf.get("push", True))
        except Person as e:
            said = f"NEEDS A PERSON: {e}" if ours else f"could not be read: {e}"
            if ours:
                need[repo.name] = str(e)
        if said != "in step" or a.only:
            print(f"  {repo.name}: {said}", flush=True)
    # A network that is down is not a person's job: what was last told stands, so it is not told again when it returns
    down = {k for k, v in need.items() if re.search(r"resolve host|timed out|unable to access|ten minutes", v, re.I)}
    need = {k: told.get(k) if k in down else v for k, v in need.items() if k not in down or k in told}
    if a.act and not a.only:
        # counts go up by themselves; only a different problem is news
        fresh = {k: v for k, v in need.items() if re.sub(r"\d+", "", told.get(k, "")) != re.sub(r"\d+", "", v)}
        if fresh:
            caretaker.ACT = True
            cf = HOME / "caretaker.json"
            caretaker.warn(json.loads(cf.read_text()) if cf.exists() else {},
                           f"Repositories on {os.uname().nodename.split('.')[0]} need you: "
                           + "; ".join(f"{k}: {v}" for k, v in fresh.items()))
        state_file.write_text(json.dumps(need, indent=1))
    return 0


def install(remove=False):
    if not remove and Path(__file__).resolve().parent.parent != (PROJECTS / "DAEMONS").resolve():
        print(f"reposync: install it from {PROJECTS / 'DAEMONS'}; a worktree's copy goes when the worktree does")
        return 1
    path = Path.home() / "Library/LaunchAgents" / f"{LABEL}.plist"
    caretaker.run("launchctl", "bootout", f"gui/{os.getuid()}/{LABEL}")
    if remove:
        path.unlink(missing_ok=True)
        print(LABEL, "removed")
        return 0
    log = str(Path.home() / "Library/Logs/reposync.log")
    path.write_bytes(plistlib.dumps({
        "Label": LABEL, "ProgramArguments": ["/usr/bin/python3", str(Path(__file__).resolve()), "--act"],
        "StartInterval": 1800, "EnvironmentVariables": {"PATH": "/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin"},
        "ProcessType": "Background", "LowPriorityIO": True, "StandardOutPath": log, "StandardErrorPath": log}))
    time.sleep(1)
    r = caretaker.run("launchctl", "bootstrap", f"gui/{os.getuid()}", str(path))
    print(LABEL, "loaded" if not r.returncode else r.stderr.strip())
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
