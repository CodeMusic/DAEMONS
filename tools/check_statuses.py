#!/usr/bin/env python3
"""T-757: FRM/statuses.json is the one list of a ticket's statuses. Fails if Redmine's own statuses differ from it (a
name on one side only, or closed on one side only), or EUDAIMONIA's copy (its src/statuses.json) does. Off the tailnet
it says Redmine was not asked.

    python3 tools/check_statuses.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tickets as tk  # noqa: E402

# beside the main checkout; a worktree has no eudaimonia symlink, so the usual clone is tried too
COPIES = [tk.ROOT / "eudaimonia" / "src" / "statuses.json",
          Path.home() / "Projects" / "daemons-eudaimonia" / "src" / "statuses.json"]


def differences(have, redmine):
    """have: the file's statuses; redmine: /issue_statuses.json's."""
    ours = {s["name"]: s["group"] == "closed" for s in have}
    theirs = {s["name"]: bool(s["is_closed"]) for s in redmine}
    out = [f"{n!r} is in FRM/statuses.json, not in Redmine" for n in ours if n not in theirs]
    out += [f"{n!r} is in Redmine, not in FRM/statuses.json" for n in theirs if n not in ours]
    out += [f"{n!r} is {'closed' if ours[n] else 'open'} in FRM/statuses.json and not so in Redmine"
            for n in ours if n in theirs and ours[n] != theirs[n]]
    names = [s["name"] for s in have]
    return out + [f"{n!r} is listed twice" for n in sorted({n for n in names if names.count(n) > 1})]


def main():
    bad, said = [], []
    try:
        redmine = tk.Redmine("ops").call("GET", "/issue_statuses.json")["issue_statuses"]
    except (Exception, SystemExit) as e:   # no key, no tailnet
        redmine = None
        said.append(f"Redmine not asked ({e})")
    if redmine is not None:
        bad += differences(tk.STATUSES, redmine)
        said.append("Redmine")
    copy = next((p for p in COPIES if p.exists()), None)
    if copy:
        if json.loads(copy.read_text(encoding="utf-8"))["statuses"] != tk.STATUSES:
            bad.append(f"EUDAIMONIA's copy differs: cp FRM/statuses.json {copy}")
        said.append("EUDAIMONIA's copy")
    for b in bad:
        print("  " + b)
    print(f"statuses: {len(tk.STATUSES)} in FRM/statuses.json; against {', '.join(said) or 'nothing'}: "
          + (f"{len(bad)} differences" if bad else "the same"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
