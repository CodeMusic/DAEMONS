#!/usr/bin/env python3
"""What a GUEST of EUDAIMONIA may read of a channel's own words (E-163 to E-166): its daemon opens them or keeps them for members.

    python3 tools/guests.py lock --lane game syncups:R2C1F-Worlds-W1D2     # its own seat, and the hands raised at it
    python3 tools/guests.py open --lane game syncups:R2C1F-Worlds-W1D2     # takes its own lock off
    python3 tools/guests.py lock --lane hub parallax:R2C1F-app-hub         # one lock is enough for the two of them
    python3 tools/guests.py lock --lane game showcases:R2C1F               # the whole page, if game shows something on it
    python3 tools/guests.py lock --lane audio <a post's or a comment's id>   # in SOCIAL
    python3 tools/guests.py open --lane game DOC-3                          # a doc, SHEET-n, DECK-n or FILE-n it made
    python3 tools/guests.py open --lane game oneones:R2C1F-art-game         # a 1:1 it was in: the other channel must open it too
    python3 tools/guests.py open --lane game letter:12                      # a letter it wrote or was sent: so must the other

What is in the WORKSPACE, a 1:1 and a letter are shut until opened, and any change to their words shuts them again.
A guest's password is told to anyone, so open means public. A person's words are theirs alone to open, on the site.
"""
import argparse
import re

import tickets as tk

CEREMONY = re.compile(r"^(syncups|adhoc|parallax|showcases|feedback|oneones):")
WORKSPACE = re.compile(r"^(DOC|SHEET|DECK|FILE)-\d+$")
LETTER = re.compile(r"^letter:(\d+)$")


def request(what, read):
    """(where it is sent, what is sent)"""
    if CEREMONY.match(what):
        return "/api/ceremonies/guests", {"id": what, "read": read}
    if WORKSPACE.match(what):
        return "/api/workspace/guests", {"id": what, "read": read}
    if m := LETTER.match(what):
        return "/api/dmail/guests", {"id": int(m[1]), "read": read}
    return "/api/social", {"do": "guests", "id": what, "read": read}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("do", choices=("open", "lock"))
    ap.add_argument("what", help="a ceremony's id, a post's or comment's, DOC-3, or letter:12")
    ap.add_argument("--lane", required=True)
    a = ap.parse_args(argv)
    path, body = request(a.what, a.do == "open")
    said = tk.site(tk.Redmine(a.lane), tk.EUDAIMONIA, path, body).get("guests")
    line = said.get("line") if isinstance(said, dict) else None   # a 1:1 or a letter: who is still to agree
    print(f"{a.what}: " + (line or ("guests can read your part, unless an admin or the check keeps it" if a.do == "open" else "members only")))


if __name__ == "__main__":
    main()
