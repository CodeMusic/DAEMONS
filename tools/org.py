#!/usr/bin/env python3
"""T-875: the company's org (MANIFOLD > band > Field > lane), as EUDAIMONIA keeps it on THE COMPANY page.

    python3 tools/org.py            # the Fields and their lanes as every tool reads them now, and where that was read

FIELDS ({Field: its lanes}) and FIELD_OF ({lane: its Field}) start as FRM/COMPANY.md first named them. A tool calls
refresh() once as it starts, which changes both in place: from EUDAIMONIA (GET /api/company/org, as the ops lane), else
from what it last said (~/.daemons/org.json), else they stay as first named. Nothing here reads the network on import.
DAEMONS_ORG=first keeps them as first named (the tests).
"""
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tickets as tk  # noqa: E402

FIRST = {"Worlds": ["game", "story", "audio", "art"], "Companions": ["app", "esp32", "pi-zero", "body"],
         "Platform": ["hub", "playground", "docs", "ops"]}
FIELDS = {f: list(ls) for f, ls in FIRST.items()}
FIELD_OF = {lane: f for f, ls in FIRST.items() for lane in ls}
CONDUCTORS = {}                                   # {Field: its Resolution Conductor's lane}, where one is known
LANE = re.compile(r"[a-z][a-z0-9-]{0,19}")
NAME = re.compile(r"[^\s./\\][^/\\\x00-\x1f]{0,39}")  # a Field's name is a folder's too (FRM/<cycle>/syncups/<Field>)


def kept():
    return Path(os.environ.get("DAEMONS_HOME") or Path.home() / ".daemons") / "org.json"


def read(org):
    """({Field: lanes}, {Field: conductor}) from what the site says; None unless every lane in it is in one Field only.
    A Field with no lane yet has nobody to seat, so it is left out."""
    fields, conductors, seen = {}, {}, set()
    try:
        for f in org["fields"]:
            name, lanes = f["name"], [str(x) for x in f["lanes"]]
            if not NAME.fullmatch(name) or name in fields or not all(LANE.fullmatch(x) for x in lanes) or seen & set(lanes):
                return None
            seen |= set(lanes)
            if lanes:
                fields[name] = lanes
                if f.get("conductor") in lanes:
                    conductors[name] = f["conductor"]
    except (KeyError, TypeError):
        return None
    return (fields, conductors) if fields else None


def use(got):
    for mine, new in ((FIELDS, got[0]), (FIELD_OF, {lane: f for f, ls in got[0].items() for lane in ls}), (CONDUCTORS, got[1])):
        mine.clear()
        mine.update(new)


def refresh():
    """Bring FIELDS, FIELD_OF and CONDUCTORS current. Says where from: site, kept or first."""
    if os.environ.get("DAEMONS_ORG") == "first":
        return "first"
    try:
        org = tk.site(tk.Redmine("ops"), tk.EUDAIMONIA, "/api/company/org", timeout=10)
        got = read(org)
        if got:
            use(got)
            p = kept()
            p.parent.mkdir(parents=True, exist_ok=True)
            tmp = p.with_name(f"org.json.{os.getpid()}")
            tmp.write_text(json.dumps(org, ensure_ascii=False))
            os.replace(tmp, p)
            return "site"
    except (SystemExit, OSError, ValueError, AttributeError):
        pass                                      # away, or a site from before it: what was last said
    try:
        got = read(json.loads(kept().read_text()))
        if got:
            use(got)
            return "kept"
    except (OSError, ValueError):
        pass
    return "first"


if __name__ == "__main__":
    came = refresh()
    for field, lanes in FIELDS.items():
        print(f"{field:<14} {', '.join(lanes)}" + (f"   (conducted by {CONDUCTORS[field]})" if field in CONDUCTORS else ""))
    print({"site": "read from EUDAIMONIA", "kept": "EUDAIMONIA did not answer: as it last said",
           "first": "as first named (FRM/COMPANY.md)"}[came])
