#!/usr/bin/env python3
"""The guardrails a release passes (T-642; the user's picks, 2026-11-25): this build beside the last release.

    python3 tools/guardrails.py            # report; exit 1 if a HALT was found
    python3 tools/guardrails.py --ticket   # and put a HALT's lines in a ticket for lane game

HALT     a memory budget overrun, read from the four builds' .map files (tools/gbabudget.py's own reader): ROM past the
         16 MB image, EWRAM or IWRAM past what the GBA has, or IWRAM leaving the stack less than STACK_LEAST.
         The other HALT, the smoke test, is tools/smoketest.mjs, which romrelease.py runs right after this.
notify   the save structs differ from the last release's (older saves may not open: check_lexicon.py watches the
         numbering, this the structs); a part of the save past what its sectors hold is a HALT.
notify   how many DRAFT marks the engine carries, then and now.
Not here: the scripted route's frame count (10% slower: notify) needs the theatre, which needs mGBA's window.

romrelease.py runs this before it files anything, and keeps the numbers in .release.json so the next release has them.
"""
import glob, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GBA = os.path.join(ROOT, "engineGba")
sys.path.insert(0, HERE)
import gbabudget as B                                                                                      # noqa: E402

BUILDS = ["daemonsContent", "daemonsContext", "daemonsContent_debug", "daemonsContext_debug"]
MOST = {"ROM": B.ROM_FILE, "EWRAM": 256 * 1024, "IWRAM": 32 * 1024}
STACK_LEAST = 1024          # IWRAM's top is the stack: less than this left over and a deep call writes over a variable
SAVE_STRUCTS = [("include/global.h", "SaveBlock1"), ("include/global.h", "SaveBlock2"),
                ("include/pokemon_storage_system.h", "PokemonStorage")]


def git(*args):
    return subprocess.run(["git", "-C", GBA, *args], capture_output=True, text=True).stdout


def budget():
    """{build: {ROM, EWRAM, IWRAM}} for each build whose .map is here."""
    out = {}
    for b in BUILDS:
        m = B.memory(b + ".map")
        if m:
            out[b] = m
    return out


def last_release():
    """The newest release's .release.json, or None."""
    best = None
    for f in glob.glob(os.path.join(ROOT, "ROM RELEASE", "**", ".release.json"), recursive=True):
        d = json.load(open(f))
        key = tuple(int(n) for n in d["version"].split("."))
        if best is None or key > best[0]:
            best = (key, d)
    return best and best[1]


def struct(text, name):
    """A struct's body, its comments out and its spaces made one."""
    m = re.search(r"struct %s\s*\{(.*?)\n\}" % name, text, re.S)
    if not m:
        return None
    body = re.sub(r"//[^\n]*|/\*.*?\*/", "", m.group(1), flags=re.S)
    return " ".join(body.split())


def drafts(rev):
    """How many lines of the engine's source are marked DRAFT at a commit."""
    out = git("grep", "-cw", "DRAFT", rev, "--", "src", "data", "include")
    return sum(int(l.rsplit(":", 1)[1]) for l in out.splitlines() if ":" in l)


def look():
    """(halts, notes): what stops a release, and what only says so."""
    halts, notes, now, last = [], [], budget(), last_release()
    then = (last or {}).get("budget", {})
    for b in BUILDS:
        if b not in now:
            halts.append("%s.map is not here: build all four ROMs first" % b)
            continue
        parts = []
        for k, most in MOST.items():
            if k not in now[b]:
                halts.append("%s: no %s in its .map" % (b, k))
                continue
            used, was = now[b][k], then.get(b, {}).get(k)
            parts.append("%s %d of %d%s" % (k, used, most, " (%+d)" % (used - was) if was is not None else ""))
            if used > most:
                halts.append("%s: %s is %d bytes over (%d of %d)" % (b, k, used - most, used, most))
            elif k == "IWRAM" and most - used < STACK_LEAST:
                halts.append("%s: IWRAM leaves the stack %d bytes, under %d" % (b, most - used, STACK_LEAST))
        notes.append("%s: %s" % (b, ", ".join(parts)))
    if not last:
        notes.append("no release to compare with")
        return halts, notes
    rev = last["engine"]
    if not git("rev-parse", "-q", "--verify", rev + "^{commit}"):
        notes.append("v%s's engine commit %s is not here: fetch to compare with it" % (last["version"], rev))
        return halts, notes
    for path, name in SAVE_STRUCTS:
        a, b = struct(git("show", "%s:%s" % (rev, path)), name), struct(open(os.path.join(GBA, path), encoding="utf-8").read(), name)
        if a is None or b is None:
            halts.append("struct %s was not found in %s" % (name, path))
        elif a != b:
            notes.append("!! SAVE: struct %s differs from v%s's -- does an older save still open?" % (name, last["version"]))
    sizes = B.save_sizes(GBA)
    if sizes:
        for (part, *_), size, cap in zip(B.SAVE_PARTS, sizes, B.save_caps(GBA)):
            if size > cap:
                halts.append("SAVE: %s is %d bytes, past the %d its sectors hold" % (part, size, cap))
    else:
        notes.append("the save's sizes were not measured (no agbcc here)")
    a, b = drafts(rev), drafts("HEAD")
    notes.append("DRAFT marks: %d, from %d at v%s (%+d)" % (b, a, last["version"], b - a))
    return halts, notes


def main():
    halts, notes = look()
    for n in notes:
        print("  " + n)
    for h in halts:
        print("  HALT  " + h)
    if halts and "--ticket" in sys.argv:
        subprocess.run([sys.executable, os.path.join(HERE, "tickets.py"), "new", "--lane", "game", "--project", "daemons",
                        "--title", "A guardrail stopped a release", "--body", "; ".join(halts),
                        "--where", "tools/guardrails.py", "--from", "T-642's guardrails"])
    print("  guardrails: " + ("HALT" if halts else "clear"))
    return 1 if halts else 0


if __name__ == "__main__":
    sys.exit(main())
