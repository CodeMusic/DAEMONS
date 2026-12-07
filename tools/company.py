#!/usr/bin/env python3
"""company.py -- the company's calendar, for EUDAIMONIA's payday (T-782; FRM/COMPANY.md, section 7).

    python3 tools/company.py ended R1C2F     # the cycles that have ended, from R1C2F on: [{"name", "weeks", "end"}]

The paying itself is EUDAIMONIA's (daemons-eudaimonia src/payday.ts), which runs this; the cycles are tickets.py's.
"""
import argparse
import datetime
import json

import tickets


def ended(first, today=None):
    first, today = tickets.frm_named(first), today or datetime.date.today()
    out = []
    for c in tickets.frm_cycles():
        if c["end"] >= today:
            return out
        if c["n"] >= first["n"]:
            out.append({"name": c["name"], "weeks": c["weeks"], "end": c["end"].isoformat()})


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["ended"])
    ap.add_argument("first", help="the first cycle, R1C2F")
    print(json.dumps(ended(ap.parse_args().first)))
