#!/usr/bin/env python3
"""The push routine, run as a plan (T-640): tools/push_plan.json's steps in order, each result kept, so a push that
stops says where, and carries on from there.

    python3 tools/push.py start --lane game [--release]   # a new push: what changed since the last one, and its steps
    python3 tools/push.py run                             # run on from where it stopped; resume is the same word
    python3 tools/push.py run --yes                       # and through the one step it stopped at that goes out to the world
    python3 tools/push.py done sheets --note "..."        # a step done by hand
    python3 tools/push.py skip reach --note "why"         # let a step go, saying why (never in a release)
    python3 tools/push.py status                          # where it is (the same with no argument)
    python3 tools/push.py risk                            # what changed, its score, and the steps it asks for (T-641)

THE RISK (T-641): the files changed since the last push decide the checks, by the plan's `kinds` -- a save structure asks
for the guardrails and the smoke test; documents alone, no ROM builds and no generator check. A release runs everything.
The type chart is read out of both built ROMs: different between the editions, it fails (invariant 3); different from the
last push's, it stops for the user, who lets it by with `done chart --note "the user: ..."`.

THE QUESTION (T-645): when no save file was touched, the Tiiny reads each ticket's engine commit titles and says how likely
it is that what a save holds has changed. A yes adds the save's checks; nothing it says takes one away or stops a push, and
with no Tiiny the files decide alone. Measured on 850 tickets: it misses most, and most of what it flags is nothing.

The state is ~/.cache/daemons/push-state.json (the push under way, and the last twenty): the step, the result, when, and
the lane that ran it.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import noul  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
GBA = ROOT / "engineGba"
PLAN = ROOT / "tools/push_plan.json"
STATE = Path(os.environ.get("PUSH_STATE") or Path.home() / ".cache/daemons/push-state.json")
REPOS = {"DAEMONS": ROOT, "engineGba": GBA}
KEPT = 20
ASK = ("Does this change make the game remember something new in the player's save file, or move or resize anything already "
       "kept there (a new flag or variable, a field in the save, a new item, daemon or record to keep)?")
ASKED_AS = "You review changes to a Game Boy Advance game. You see only the commit titles of one ticket."
YES = 0.5
ASK_FOR = 20   # seconds, for every ticket together


def load():
    try:
        return json.loads(STATE.read_text())
    except FileNotFoundError:
        return {"now": None, "past": []}


def save(st):
    STATE.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(st, indent=1) + "\n")
    tmp.replace(STATE)


def git(repo, *args):
    r = subprocess.run(["git", "-C", str(REPOS[repo]), *args], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"git {' '.join(args)} in {repo}: {r.stderr.strip()[-200:]}")
    return r.stdout.strip()


def heads():
    return {r: git(r, "rev-parse", "HEAD") for r in REPOS}


def last_release():
    sys.path.insert(0, str(ROOT / "tools"))
    import guardrails
    d = guardrails.last_release()
    return {"engineGba": d["engine"], "DAEMONS": d["docs"]} if d else None


def base(st):
    """Where the last push left each repo, or the last release's commits."""
    for p in reversed(st["past"]):
        if p.get("to"):
            return p["to"]
    return last_release()


def changed(since):
    out = []
    for r in REPOS:
        # committed since, and not yet committed
        for args in (("diff", "--name-only", since[r], "HEAD"), ("diff", "--name-only", "HEAD"),
                     ("ls-files", "--others", "--exclude-standard")):
            out += [(r, f) for f in git(r, *args).split("\n") if f]
    return sorted(set(out))


def risk(files, plan):
    """({kind: [files]}, the score): each kind counts once."""
    found = {}
    for k in plan["kinds"]:
        its = [f for r, f in files if r == k["repo"] and re.search(k["match"], f)]
        if its:
            found[k["kind"]] = its
    return found, sum(k["score"] for k in plan["kinds"] if k["kind"] in found)


def titles(since):
    """{ticket: its engine commit titles}, newest first; a commit that names no ticket stands alone."""
    out = {}
    for l in git("engineGba", "log", "--no-merges", "--format=%h %s", f"{since['engineGba']}..HEAD").split("\n"):
        if l:
            h, _, title = l.partition(" ")
            named = re.search(r"\b[TCEB]-\d+\b", title)
            out.setdefault(named.group() if named else h, []).append(title)
    return out


def question(found, since):
    """What the file rules may miss: {"flagged": {ticket: p}, "asked": n, "of": n, "why": what cut it short}, or None."""
    if "save" in found or "engine" not in found:
        return None
    its, flagged, asked, why, end = titles(since), {}, 0, "", time.monotonic() + ASK_FOR
    for t, said in its.items():
        left = end - time.monotonic()
        if left <= 0:
            why = f"{ASK_FOR} s were up"
            break
        try:
            p = noul.noul(ASK, "Commit titles:\n" + "\n".join("- " + x[:300] for x in said[:12]), ASKED_AS, left)
        except noul.Away as e:
            why = str(e)
            break
        asked += 1
        if p >= YES:
            flagged[t] = round(p, 2)
    return {"flagged": flagged, "asked": asked, "of": len(its), "why": why}


def with_question(found, q):
    return {**found, "save": []} if q and q["flagged"] else found


def say_question(q):
    if not q:
        return
    print(f"the Tiiny read {q['asked']} of {q['of']} ticket(s)' titles" + (f" ({q['why']})" if q["why"] else ""))
    for t, p in sorted(q["flagged"].items(), key=lambda x: -x[1]):
        print(f"  {t} may change what a save holds ({p:.0%})")
    if q["flagged"]:
        print("  so the save's checks are in. It is often wrong: look at each one")


def wanted(plan, kinds, release):
    return [s for s in plan["steps"]
            if release or (not s.get("release") and ("if" not in s or set(s["if"]) & set(kinds)))]


def say_risk(found, score, plan):
    print(f"risk {score} ({'low' if score < 3 else 'middling' if score < 6 else 'high'})")
    for k in plan["kinds"]:
        if k["kind"] in found:
            its = found[k["kind"]]
            print(f"  +{k['score']} {k['why']}: {len(its)} file(s), {its[0]}" + (" ..." if len(its) > 1 else ""))
    if not found:
        print("  documents only: no ROM builds, no generator check")


def status(st):
    p = st["now"]
    if not p:
        print("no push under way" + (f"; the last ended {st['past'][-1]['ended']} (channel {st['past'][-1]['lane']})" if st["past"] else ""))
        return
    print(f"push {p['id']}, channel {p['lane']}{', a release' if p['release'] else ''}, risk {p['risk']}")
    mark = {"passed": "x", "done": "x", "skipped": "-", "failed": "!"}
    for s in p["steps"]:
        d = p["did"].get(s["id"]) or {}
        print(f"  [{mark.get(d.get('result'), ' ')}] {s['part']} {s['id']}"
              + (f"  {d['result']} {d['at']}, channel {d['lane']}" if d else "") + (f"  ({d['note']})" if d.get("note") else ""))
    s = at(p)
    print(f"next: {s['id']}" + (f" -- {s['hand']}" if "hand" in s else "") if s else "every step is done")


def at(p):
    return next((s for s in p["steps"] if (p["did"].get(s["id"]) or {}).get("result") not in ("passed", "done", "skipped")), None)


def mark(st, step, result, note="", took=None):
    p = st["now"]
    p["did"][step] = {"result": result, "at": datetime.datetime.now().isoformat(timespec="seconds"), "lane": p["lane"],
                      **({"note": note} if note else {}), **({"took": round(took)} if took is not None else {})}
    if not at(p):
        p["to"], p["ended"] = heads(), p["did"][step]["at"]
        st["past"] = (st["past"] + [p])[-KEPT:]
        st["now"] = None
        print(f"push {p['id']}: every step is done")
    save(st)


def start(st, a):
    if st["now"]:
        raise SystemExit(f"push {st['now']['id']} (channel {st['now']['lane']}) is under way: push.py status; run carries on, "
                         f"and drop --note lets it go")
    plan, since = json.loads(PLAN.read_text()), base(st)
    if not since:
        raise SystemExit("no push or release to count from")
    found, score = risk(changed(since), plan)
    q = None if a.release else question(found, since)
    st["now"] = {"id": datetime.datetime.now().strftime("%Y-%m-%d-%H%M"), "lane": a.lane, "release": a.release, "risk": score,
                 "kinds": {k: len(v) for k, v in found.items()}, "from": since, "steps": wanted(plan, with_question(found, q), a.release), "did": {},
                 **({"question": q} if q else {})}
    save(st)
    say_risk(found, score, plan)
    say_question(q)
    status(st)


def run(st, yes):
    while st["now"] and (s := at(st["now"])):
        if "run" not in s:
            print(f"{s['id']}: by hand -- {s['hand']}\n  then: python3 tools/push.py done {s['id']}")
            return 0
        if s.get("asks") and not yes:
            print(f"{s['id']} goes out to the world ({s['run']}): python3 tools/push.py run --yes")
            return 0
        yes = yes and not s.get("asks")   # one yes, one step
        print(f"{s['id']} ...", flush=True)
        t = time.time()
        r = subprocess.run(["bash", "-c", s["run"]], cwd=ROOT, capture_output=True, text=True,
                           env={**os.environ, "PUSH_STATE": str(STATE)})
        st = load()   # `chart` keeps its own note there
        words = (r.stdout + r.stderr).strip()
        if r.returncode:
            mark(st, s["id"], "failed", (words.split("\n") or [""])[-1][:200], time.time() - t)
            print("\n".join(words.split("\n")[-25:]))
            print(f"{s['id']} FAILED: the push stops here" + (f" -- {s['hand']}" if "hand" in s else "")
                  + ". Then: python3 tools/push.py run")
            return 1
        mark(st, s["id"], "passed", took=time.time() - t)
    return 0


def chart_of(name):
    elf = GBA / f"{name}.elf"
    if not elf.exists():
        raise SystemExit(f"chart: no {elf.name}: build first")
    line = next((l.split() for l in subprocess.run(["arm-none-eabi-nm", "-S", str(elf)], capture_output=True, text=True).stdout.split("\n")
                 if l.endswith(" gTypeEffectiveness")), None)
    if not line:
        raise SystemExit(f"chart: {elf.name} has no gTypeEffectiveness")
    addr, size = int(line[0], 16) - 0x08000000, int(line[1], 16)
    return (GBA / f"{name}.gba").read_bytes()[addr:addr + size]


def chart(st):
    a, b = chart_of("daemonsContent"), chart_of("daemonsContext")
    if a != b:
        raise SystemExit("chart: CONTENT's and CONTEXT's type charts differ (invariant 3)")
    h = hashlib.sha256(a).hexdigest()
    before = next((p["chart"] for p in reversed(st["past"]) if p.get("chart")), None)
    if st["now"]:
        st["now"]["chart"] = h
        save(st)
    if before and before != h:
        raise SystemExit("chart: the type chart is not the last push's. It is the argument, so ask the user; then "
                         "push.py done chart --note \"the user: ...\"")
    print(f"chart: the same in both editions, {len(a)} bytes" + ("" if before else " (the first one kept)"))


def pushed():
    bad = []
    for r in REPOS:
        # the mirror and others' files may be open; what is tracked and changed here is not pushed
        dirty = [l for l in git(r, "status", "--porcelain", "--untracked-files=no").split("\n") if l]
        if dirty:
            bad.append(f"{r}: {len(dirty)} file(s) not committed")
        git(r, "fetch", "-q", "origin")
        to = "origin/main" if r == "DAEMONS" else "origin/context-content"
        ahead = git(r, "rev-list", "--count", f"{to}..HEAD")
        if ahead != "0":
            bad.append(f"{r}: {ahead} commit(s) not pushed")
    if bad:
        raise SystemExit("\n".join(bad))
    print("both pushed")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd")
    s = sub.add_parser("start")
    s.add_argument("--lane", required=True)
    s.add_argument("--release", action="store_true")
    for n in ("run", "resume"):
        sub.add_parser(n).add_argument("--yes", action="store_true", help="run the step it stopped at that goes out to the world")
    for n in ("done", "skip"):
        x = sub.add_parser(n)
        x.add_argument("step")
        x.add_argument("--note", default="", required=n == "skip")
    sub.add_parser("drop").add_argument("--note", required=True, help="why this push is let go")
    for n in ("status", "risk", "chart", "pushed"):
        sub.add_parser(n)
    a = ap.parse_args()
    st = load()
    if a.cmd in (None, "status"):
        return status(st)
    if a.cmd == "risk":
        plan, since = json.loads(PLAN.read_text()), base(st)
        if not since:
            raise SystemExit("no push or release to count from")
        found, score = risk(changed(since), plan)
        say_risk(found, score, plan)
        q = question(found, since)
        say_question(q)
        print("steps: " + ", ".join(x["id"] for x in wanted(plan, with_question(found, q), False)))
        return
    if a.cmd == "chart":
        return chart(st)
    if a.cmd == "pushed":
        return pushed()
    if a.cmd == "start":
        return start(st, a)
    if not st["now"]:
        raise SystemExit("no push under way: push.py start --lane CHANNEL")
    if a.cmd in ("run", "resume"):
        sys.exit(run(st, a.yes))
    if a.cmd == "drop":
        p = st["now"]
        p["ended"], p["dropped"] = datetime.datetime.now().isoformat(timespec="seconds"), a.note
        st["past"], st["now"] = (st["past"] + [p])[-KEPT:], None
        save(st)
        print(f"push {p['id']} let go")
        return
    if a.step not in [x["id"] for x in st["now"]["steps"]]:
        raise SystemExit(f"no step {a.step!r} in this push")
    if a.cmd == "skip" and st["now"]["release"]:
        raise SystemExit("a release runs everything")
    mark(st, a.step, "done" if a.cmd == "done" else "skipped", a.note)


if __name__ == "__main__":
    main()
