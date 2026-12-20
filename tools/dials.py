#!/usr/bin/env python3
"""T-786: what a dial is set to now (FRM/DIALS.md), for a script to read.

    python3 tools/dials.py            every dial, its value, and where the value came from
    python3 tools/dials.py at-once    one

EUDAIMONIA keeps the values. Away from it, the last value this machine read there (~/.daemons/dials.json); before any,
where the dial starts in FRM/dials.json (rule 4).
"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tickets as tk  # noqa: E402

LIST = Path(__file__).resolve().parent.parent / "FRM" / "dials.json"
LAST = Path(os.path.expanduser(os.environ.get("DAEMONS_DIALS", "~/.daemons/dials.json")))


def asked():
    """{id: value} as the site has them now, read as the ops lane"""
    return {d["id"]: d["value"] for d in tk.site(tk.Redmine("ops"), tk.EUDAIMONIA, "/api/dials", timeout=10)["dials"]}


def values():
    """({id: value}, where they came from). A dial the source does not name is where it starts."""
    starts = {d["id"]: d["start"] for d in json.loads(LIST.read_text())["dials"]}
    try:
        got, where = asked(), "EUDAIMONIA"
        try:
            LAST.parent.mkdir(parents=True, exist_ok=True)
            new = LAST.with_name(f"{LAST.name}.{os.getpid()}")
            new.write_text(json.dumps(got, indent=1, sort_keys=True))
            os.replace(new, LAST)
        except OSError:
            pass
    except (SystemExit, OSError, KeyError, TypeError, ValueError):
        try:
            got, where = dict(json.loads(LAST.read_text())), "the last value read"
        except (OSError, TypeError, ValueError):
            got, where = {}, "where it starts"
    return {**starts, **{k: v for k, v in got.items() if k in starts}}, where


def value(name):
    return values()[0][name]


def main(argv):
    vs, where = values()
    if [a for a in argv if a not in vs]:
        sys.exit(__doc__)
    for k in argv or vs:
        print(f"{k}: {vs[k]}  ({where})")


if __name__ == "__main__":
    main(sys.argv[1:])
