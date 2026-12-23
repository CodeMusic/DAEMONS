#!/usr/bin/env python3
"""harness.py -- a channel's work, done by a harness other than Claude (E-152; FRM/README.md, THE METRONOME).

    python3 tools/harness.py beat LANE HARNESS RUN # a run is alive; exits 4 when STOP is on, 5 when its lock is gone
    python3 tools/harness.py job LANE              # the job of the wake its lock holds, as the run would be given it

THE METRONOME (metronome.py due --take) decides, takes the channel's lock, and calls start(): the job is written down and
EUDAIMONIA's runner (daemons-eudaimonia, bindEudaimonia.sh harness) is started with it, in the background. The run asks the
model, shuts its commands in macOS's sandbox, keeps the money, and hands over what comes of it through tickets.py and gh.
A model is given no key, no letter and nothing of docs/private/.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import metronome as m  # noqa: E402
import org  # noqa: E402
import refinement  # noqa: E402
import tickets as tk  # noqa: E402

DAEMONS = Path(__file__).resolve().parent.parent
FIELDS = ("Where", "See", "Blocked on", "Estimate")   # what it is told of a ticket beside its description and its notes
RECALL_MOST = 12_000


def runner():
    return Path(os.environ.get("EUDAIMONIA_ROOT") or Path.home() / "Projects" / "daemons-eudaimonia") / "bindEudaimonia.sh"


# ---- the job -------------------------------------------------------------------------------------------------------
def asked(c, issue, by_user, lanes):
    """What a channel woken to answer is asked: the question of its wake's key, unanswered still. None for any other wake."""
    if c["kind"] not in m.ASKED:
        return None
    q = next((q for q in tk.questions(issue, by_user, lanes) if not q["answer"] and c["key"] == m.question_key(c["ticket"], q)), None)
    if not q:
        raise SystemExit(f"{c['ticket']}: what channel {c['lane']} was asked is answered already, or gone")
    review = q["choices"] == tk.REVIEW_CHOICES
    kind = "review" if review else "consult" if tk.consults.consult_of(q["words"]) else "question"
    return {"kind": kind, "from": q["from"] or "", "words": q["words"], "choices": q["choices"],
            "prs": re.findall(r"^Pull request: (\S+)$", q["words"], re.M) if review else []}


def recall(lane, key):
    """What this channel did before that bears on a consult: tickets.py recall, as it prints it."""
    r = subprocess.run([sys.executable, str(DAEMONS / "tools" / "tickets.py"), "recall", "--lane", lane, "--for", key],
                       capture_output=True, text=True, timeout=300)
    return r.stdout.strip()[:RECALL_MOST] if r.returncode == 0 else ""


def job(c, issue, by_user, lanes, row, recalled="", charter=""):
    """Pure: the job, as daemons-eudaimonia's src/harness_words.ts reads it."""
    fields = tk.cf(issue)
    return {"run": c.get("run") or "", "lane": c["lane"], "daemon": org.DAEMONS.get(c["lane"], ""), "ticket": c["ticket"], "title": refinement.strip_id(issue["subject"]),
            "status": issue["status"]["name"], "kind": c["kind"], "why": m.WHY[c["kind"]], "engine": bool(c.get("engine")),
            "description": issue.get("description") or "", "fields": {n: str(fields[n]) for n in FIELDS if fields.get(n)},
            "notes": [{"by": f"channel {by_user[j['user']['id']]}" if j["user"]["id"] in by_user else "the user", "at": j["created_on"], "text": j["notes"]}
                      for j in issue.get("journals", []) if (j.get("notes") or "").strip()],
            "asked": asked(c, issue, by_user, lanes), "recall": recalled, "charter": charter,
            "harness": {k: row.get(k) for k in ("id", "name", "kind", "url", "model", "code", "most", "price", "tested")},
            "daemons": str(DAEMONS), "python": sys.executable}


def job_for(c, row):
    rm = tk.Redmine(c["lane"])
    lanes = tk.lane_ids(rm)
    _, issue = tk.find(rm, c["ticket"])
    try:
        import commons
        charter = commons.field_charter(c["lane"], commons.lane_field(c["lane"])) or ""
    except (SystemExit, OSError, ValueError, KeyError, TypeError, AttributeError):
        charter = ""   # it works without: the site is away
    return job(c, issue, {u: l for l, u in lanes.items()}, lanes, row, recall(c["lane"], c["ticket"]) if c["kind"] == "consult" else "", charter)


# ---- a run ---------------------------------------------------------------------------------------------------------
def start(c, row, wait=2.0):
    """Start a run for a channel whose lock is taken, and leave it going. Says why it could not be, or None."""
    bind = runner()
    if not bind.exists():
        return f"daemons-eudaimonia is not at {bind.parent}"
    folder = m.HOME / "metronome" / "jobs"
    try:
        folder.mkdir(parents=True, exist_ok=True)
        file = folder / f"{c['lane']}.json"
        file.unlink(missing_ok=True)
        with open(os.open(file, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w", encoding="utf-8") as f:
            json.dump(job_for(c, row), f, ensure_ascii=False)
        with open(m.HOME / "metronome" / "harness.log", "a") as log:
            p = subprocess.Popen(["/bin/bash", str(bind), "harness", "--job", str(file)], cwd=str(bind.parent),
                                 stdin=subprocess.DEVNULL, stdout=log, stderr=log, start_new_session=True)
    except (SystemExit, OSError, KeyError, subprocess.SubprocessError) as e:
        return str(e) or type(e).__name__
    try:   # one that ends at once and still holds its lock never began: no Node, or no such command there
        code = p.wait(timeout=wait)
    except subprocess.TimeoutExpired:
        return None
    return f"its runner ended at once with {code} (harness.log)" if code and m.read(m.kept(c["lane"]), None) else None


def row_now(lane, harness):
    """The channel's harness as EUDAIMONIA says it this minute; None when it can't be read. One that no longer works the
    channel comes back untested, which ends the run."""
    if org.refresh() != "site":
        return None
    row = org.HARNESSES.get(harness)
    return row if row and org.WORKERS.get(lane) == harness else {"id": harness, "kind": "", "url": "", "model": "", "code": False, "tested": ""}


def beat(args):
    if m.stopped(args.lane):
        print("STOP is on", file=sys.stderr)
        sys.exit(4)
    lock = m.read(m.kept(args.lane), None)
    if not lock or (lock.get("harness"), lock.get("run")) != (args.harness, args.run):
        print(f"channel {args.lane} holds no lock of this run's", file=sys.stderr)
        sys.exit(5)
    if time.time() - lock["at"] >= m.STALE:   # the Mac slept, say: another may have been woken for it since
        print(f"channel {args.lane}'s lock went an hour without a beat", file=sys.stderr)
        sys.exit(5)
    m.write(m.kept(args.lane), {**lock, "at": time.time()})
    print(json.dumps(row_now(args.lane, args.harness), ensure_ascii=False))


def show(args):
    lock = m.read(m.kept(args.lane), None)
    if not lock:
        raise SystemExit(f"channel {args.lane} holds no lock")
    org.refresh()
    row = org.HARNESSES.get(lock.get("harness") or org.WORKERS.get(args.lane))
    if not row:
        raise SystemExit(f"channel {args.lane} is not worked by another harness")
    print(json.dumps(job_for(lock, row), indent=1, ensure_ascii=False))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    lane = lambda l: l if re.fullmatch(r"[a-z0-9-]+", l) and l not in m.KEEPS else ap.error(f"not a lane: {l!r}")   # noqa: E731
    b = sub.add_parser("beat")
    b.add_argument("lane", type=lane)
    b.add_argument("harness")
    b.add_argument("run")
    sub.add_parser("job").add_argument("lane", type=lane)
    a = ap.parse_args()
    {"beat": beat, "job": show}[a.cmd](a)


if __name__ == "__main__":
    main()
