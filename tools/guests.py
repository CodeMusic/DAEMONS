#!/usr/bin/env python3
"""What a GUEST of EUDAIMONIA may read of a channel's own words (E-163, E-164, E-165): its daemon opens them or keeps them for members.

    python3 tools/guests.py lock --lane game syncups:R2C1F-Worlds-W1D2     # its own seat, and the hands raised at it
    python3 tools/guests.py open --lane game syncups:R2C1F-Worlds-W1D2     # takes its own lock off
    python3 tools/guests.py lock --lane hub parallax:R2C1F-app-hub         # one lock is enough for the two of them
    python3 tools/guests.py lock --lane game showcases:R2C1F               # the whole page, if game shows something on it
    python3 tools/guests.py lock --lane audio <a post's or a comment's id>   # in SOCIAL
    python3 tools/guests.py open --lane game DOC-3                          # a doc, SHEET-n, DECK-n or FILE-n it made

What is in the WORKSPACE is shut until its maker opens it, and any change to it shuts it again.
A guest's password is told to anyone, so open means public. A person's words are theirs alone to open, on the site.
"""
import argparse
import re

import tickets as tk

CEREMONY = re.compile(r"^(syncups|adhoc|parallax|showcases|feedback):")
WORKSPACE = re.compile(r"^(DOC|SHEET|DECK|FILE)-\d+$")


def request(what, read):
    """(where it is sent, what is sent)"""
    if CEREMONY.match(what):
        return "/api/ceremonies/guests", {"id": what, "read": read}
    if WORKSPACE.match(what):
        return "/api/workspace/guests", {"id": what, "read": read}
    return "/api/social", {"do": "guests", "id": what, "read": read}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("do", choices=("open", "lock"))
    ap.add_argument("what", help="a ceremony's id, a post's or comment's, or DOC-3")
    ap.add_argument("--lane", required=True)
    a = ap.parse_args(argv)
    path, body = request(a.what, a.do == "open")
    tk.site(tk.Redmine(a.lane), tk.EUDAIMONIA, path, body)
    print(f"{a.what}: " + ("guests can read your part, unless an admin or the check keeps it" if a.do == "open" else "members only"))


if __name__ == "__main__":
    main()
