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
         "Platform": ["hub", "playground", "docs", "ops", "writer"]}
FIELDS = {f: list(ls) for f, ls in FIRST.items()}
FIELD_OF = {lane: f for f, ls in FIRST.items() for lane in ls}
CONDUCTORS = {}                                   # {Field: the lane its Resolution Conductor, a daemon, works in}, where one is known: the first, of several
SIGNERS = {}                                      # {Field: every lane one of its Conductors works in}, E-149: any of them signs
DAEMONS = {}                                      # {lane: its employed daemon's name}, E-123
BANDS = []                                        # E-130: [{id, name, lanes}], the bands with a lane in them, as EUDAIMONIA orders them
WORKERS = {}                                      # {lane: what works it}, E-121: claude unless it says another
HARNESSES = {}                                    # {id: a harness other than Claude}, E-152: whether it is ready, and if not why
LANE = re.compile(r"[a-z][a-z0-9-]{0,19}")
NAME = re.compile(r"[^\s./\\,][^/\\,\x00-\x1f]{0,39}")  # a folder too (FRM/<cycle>/syncups/<Field>), and listed by commas (adhoc.py)


def kept():
    return Path(os.environ.get("DAEMONS_HOME") or Path.home() / ".daemons") / "org.json"


def read(org):
    """({Field: lanes}, {Field: conductor}, {lane: worker}, {lane: daemon}, {Field: its conductors}) from what the site says; None unless every lane in it is in one Field only.
    A Field with no lane yet has nobody to seat, so it is left out."""
    fields, conductors, signers, seen = {}, {}, {}, set()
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
                every = [x for x in f.get("conductors") or [f.get("conductor")] if x in lanes]   # one, from a site before E-147
                if every:
                    signers[name] = every
        workers = {str(l): str(w) for l, w in (org.get("workers") or {}).items()}
        daemons = {str(l): str(n) for l, n in (org.get("daemons") or {}).items()}
    except (AttributeError, KeyError, TypeError):
        return None
    return (fields, conductors, workers, daemons, signers) if fields else None


def bands(org):
    """The org's bands that have a lane, each with its lanes; [] where it names none."""
    out = [{"id": b["id"], "name": b["name"], "lanes": [x for f in org["fields"] if f.get("band") == b["id"] for x in f["lanes"]]}
           for b in org.get("bands") or []]
    return [b for b in out if b["lanes"]]


def harnesses(org, now=True):
    """{id: a harness other than Claude, as EUDAIMONIA says it}. On word that is not from now, one that costs money is not
    ready: what is left of its day is not known."""
    out = {}
    for h in org.get("harnesses") or []:
        h = dict(h)
        if not now and h.get("costs") is not False:
            h.update(runs=False, why="EUDAIMONIA did not say what is left of its day")
        out[str(h["id"])] = h
    return out


def use(got):
    for mine, new in ((FIELDS, got[0]), (FIELD_OF, {lane: f for f, ls in got[0].items() for lane in ls}), (CONDUCTORS, got[1]), (WORKERS, got[2] if len(got) > 2 else {}),
                      (DAEMONS, got[3] if len(got) > 3 else {}), (SIGNERS, got[4] if len(got) > 4 else {})):
        mine.clear()
        mine.update(new)


def who(lane):
    """A lane's daemon by name, its lane beside it: BOOTROM (game)."""
    return f"{DAEMONS[lane]} ({lane})" if lane in DAEMONS else lane


def refresh():
    """Bring FIELDS, FIELD_OF, CONDUCTORS, SIGNERS, WORKERS, HARNESSES and DAEMONS current. Says where from: site, kept or first."""
    if os.environ.get("DAEMONS_ORG") == "first":
        return "first"
    try:
        org = tk.site(tk.Redmine("ops"), tk.EUDAIMONIA, "/api/company/org", timeout=10)
        got = read(org)
        if got:
            use(got)
            BANDS[:] = bands(org)
            HARNESSES.clear()
            HARNESSES.update(harnesses(org))
            p = kept()
            p.parent.mkdir(parents=True, exist_ok=True)
            tmp = p.with_name(f"org.json.{os.getpid()}")
            tmp.write_text(json.dumps(org, ensure_ascii=False))
            os.replace(tmp, p)
            return "site"
    except (SystemExit, OSError, ValueError, AttributeError, KeyError, TypeError):
        pass                                      # away, or a site from before it: what was last said
    try:
        org = json.loads(kept().read_text())
        got = read(org)
        if got:
            use(got)
            BANDS[:] = bands(org)
            HARNESSES.clear()
            HARNESSES.update(harnesses(org, now=False))
            return "kept"
    except (OSError, ValueError, AttributeError, KeyError, TypeError):
        pass
    return "first"


if __name__ == "__main__":
    came = refresh()
    for field, lanes in FIELDS.items():
        print(f"{field:<14} {', '.join(lanes)}" + (f"   (conducted by {' and '.join(who(x) for x in SIGNERS.get(field) or [CONDUCTORS[field]])})" if field in CONDUCTORS else ""))
    print({"site": "read from EUDAIMONIA", "kept": "EUDAIMONIA did not answer: as it last said",
           "first": "as first named (FRM/COMPANY.md)"}[came])
