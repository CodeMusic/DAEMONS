#!/usr/bin/env python3
"""What a GUEST of EUDAIMONIA may read of a channel's own words (E-163 to E-169): its daemon opens them or keeps them for members.

    python3 tools/guests.py lock --lane game syncups:R2C1F-Worlds-W1D2     # its own seat, and the hands raised at it
    python3 tools/guests.py open --lane game syncups:R2C1F-Worlds-W1D2     # takes its own lock off
    python3 tools/guests.py lock --lane hub parallax:R2C1F-app-hub         # one lock is enough for the two of them
    python3 tools/guests.py lock --lane game showcases:R2C1F               # the whole page, if game shows something on it
    python3 tools/guests.py lock --lane audio <a post's or a comment's id>   # in SOCIAL
    python3 tools/guests.py open --lane game DOC-3                          # a doc, SHEET-n, DECK-n or FILE-n it made
    python3 tools/guests.py open --lane game oneones:R2C1F-art-game         # a 1:1 it was in: the other channel must open it too
    python3 tools/guests.py open --lane game letter:12                      # a letter it wrote or was sent: so must the other
    python3 tools/guests.py waiting --lane game                             # conversations in FIELDS whose person asks it to open them
    python3 tools/guests.py open --lane game chat:<its id>:41               # one of those, as far as message 41, the last it read
    python3 tools/guests.py open --lane game mind:next                      # what it has in mind about "next" (tickets.py mind)

What is in the WORKSPACE, a 1:1, a letter and what is in mind are shut until opened, and any change to their words shuts them again.
A guest's password is told to anyone, so open means public. A person's words are theirs alone to open, on the site.
"""
import argparse
import re

import tickets as tk

CEREMONY = re.compile(r"^(syncups|adhoc|parallax|showcases|feedback|oneones):")
WORKSPACE = re.compile(r"^(DOC|SHEET|DECK|FILE)-\d+$")
FIELDS = "/api/fields/guests"
CHAT = re.compile(r"^chat:([0-9a-f-]{36})(?::(\d+))?$")
LETTER = re.compile(r"^letter:(\d+)$")
MIND = re.compile(r"^mind:(.+)$")
MINDS = "/api/minds/guests"


def held(rm, about):
    """the one memory this lane holds about that, or about something that begins so"""
    mine = tk.site(rm, tk.EUDAIMONIA, f"/api/mind/{rm.lane}").get("held", [])
    found = [h for h in mine if h["about"] == about] or [h for h in mine if h["about"].startswith(about)]
    if len(found) != 1:
        raise SystemExit(f"{len(found) or 'None'} of what {rm.lane} has in mind {'are' if len(found) > 1 else 'is'} about {about!r}: `tickets.py mind --lane {rm.lane}` lists them")
    return found[0]["id"]


def request(what, read):
    """(where it is sent, what is sent)"""
    if CEREMONY.match(what):
        return "/api/ceremonies/guests", {"id": what, "read": read}
    if WORKSPACE.match(what):
        return "/api/workspace/guests", {"id": what, "read": read}
    if m := LETTER.match(what):
        return "/api/dmail/guests", {"id": int(m[1]), "read": read}
    if m := CHAT.match(what):
        if read and not m[2]:
            raise SystemExit("Say how far: chat:<id>:<the last message you read>, as `waiting` prints it.")
        return FIELDS, {"id": m[1], "read": read, **({"upto": int(m[2])} if read else {})}
    return "/api/social", {"do": "guests", "id": what, "read": read}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("do", choices=("open", "lock", "waiting"))
    ap.add_argument("what", nargs="?", help="a ceremony's id, a post's or comment's, DOC-3, letter:12, chat:<id>:<message>, or mind:<what it is about>")
    ap.add_argument("--lane", required=True)
    a = ap.parse_intermixed_args(argv)   # the item may come after --lane
    if a.do == "waiting":
        waits = tk.site(tk.Redmine(a.lane), tk.EUDAIMONIA, FIELDS).get("waiting", [])
        for c in waits:
            print(f"chat:{c['id']}:{c['upto']}  {c['name']}")
            for m in c["messages"]:
                print(f"    {m['from']}: {m['text']}")
        if not waits:
            print("No conversation waits for you.")
        return
    if not a.what:
        ap.error("say what to open or lock")
    rm = tk.Redmine(a.lane)
    if m := MIND.match(a.what):
        path, body = MINDS, {"id": held(rm, m[1]), "read": a.do == "open"}
    else:
        path, body = request(a.what, a.do == "open")
    answer = tk.site(rm, tk.EUDAIMONIA, path, body)
    said = answer.get("guests")
    line = said.get("line") if isinstance(said, dict) else None   # a 1:1, a letter or a conversation: who is still to agree
    print(f"{a.what}: " + (line or ("guests can read your part, unless an admin or the check keeps it" if a.do == "open" else "members only")))
    if a.do == "open" and answer.get("words"):
        print(f"    {answer['words']}")   # another session of the lane may have rewritten it: this is what was opened


if __name__ == "__main__":
    main()
