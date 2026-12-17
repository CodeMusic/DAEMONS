#!/usr/bin/env python3
"""file_decision_tickets.py -- the jobs the user's answers to the Fourth Review's fourteen questions made.

The user answered all fourteen by multiple choice on 2026-12-17 (bible v11.426, section 10, "The Fourth Review's
fourteen questions"). This cloud session cannot reach Redmine, so the tickets are filed from a machine that can:

    python3 docs/review-4/file_decision_tickets.py            # prints what it would file
    python3 docs/review-4/file_decision_tickets.py --write    # files each with tools/tickets.py new
    python3 docs/review-4/file_decision_tickets.py --write --skip N   # resume after N were filed

Answers 6 (the real clock: already T-698) and 14 (the chart said first: done in the press kit, 2026-12-17) make no new
ticket. 13 adds to C-703 (the store record) rather than opening one. Every word a ticket asks for in the game is DRAFT.
"""
import argparse
import subprocess
import sys

FROM = "the user, 2026-12-17, answering the Fourth Review's fourteen questions by multiple choice (bible v11.426)"

# (project, to-lane, title, body, where)
TICKETS = [
    ("daemons", "story", "The mended book bound as facing pages, with no third voice",
     "Decided (answer 1): the night page left, the dawn page right; no attestation, no balance section, no \"most "
     "honest\". Rewrite what the mended book says to that binding, and amend 4.39 and 4.40 to it.",
     "the third book's pages; docs/vision.md 4.37, 4.39, 4.40"),
    ("daemons", "game", "The mended book's thesis pages open only after the envelope",
     "Decided (answer 11): its thesis pages stay closed until CRYSTAL has read the envelope at THE ANNEX, so the "
     "exception comes after the silence. One flag check in the reader.",
     "the book reader; the ANNEX flag"),
    ("daemons", "story", "SUBSTRATE and FEELING attributed, as THE SUBTLE LAYER does",
     "Decided (answer 2): the pages say \"some trainers say…\" and leave the answer to the player; 4.33 stands -- "
     "nothing in the game agrees with him.",
     "the SUBSTRATE and FEELING pages; docs/vision.md 4.33"),
    ("daemons", "game", "A silent TY in the QUICKSILVER ruins",
     "Decided (answer 3): 4.3's man in the burned lab, \"not doing anything in particular\" -- no line, or one that "
     "says nothing. Placed so most players pass him.",
     "the QUICKSILVER maps; docs/vision.md 4.3"),
    ("daemons", "game", "TY seen once on the pier, at the first crossing",
     "Decided (answers 8 and 10): at the first ferry to ONE ISLAND, a figure from behind, gone before the player "
     "reaches him; unspoken. The bible owns the trip as a first crossing (0.6, 8.2a, 9.17).",
     "the first crossing's pier; docs/vision.md 0.6, 8.2a"),
    ("daemons", "story", "SCORN's CALLOW speech stops at noticing",
     "Decided (answer 4): cut \"…It could not have.\" so the warehouse's \"No. Still correct.\" reads as a step.",
     "data/maps/ViridianCity_Gym/text.inc"),
    ("daemons", "story", "The REVIEW BOARD everywhere the player reads DAEMON LEAGUE",
     "Decided (answer 5): one body, one name. Sweep the DAEMON LEAGUE strings (about 35) to REVIEW BOARD, the "
     "champion's included, within the 208px line; check_lexicon to refuse the old name.",
     "engine text; docs/vision.md 1; tools/check_lexicon.py"),
    ("daemons", "story", "CRYSTAL's Hall of Fame line points past the ending",
     "Decided (answer 7): one line from her at the Hall of Fame that leaves the door open toward the islands, without "
     "saying why. The payload stays post-game; the hook does not.",
     "the Hall of Fame script"),
    ("daemons", "story", "THE CASINO's near-miss made CORPUS's: an easy number, optimised",
     "Decided (answer 12), with the user's note: SCORN is not a villain in the traditional sense -- he isn't aware "
     "until he is; he is optimising a metric that is easy to measure. The staff say the near-miss sideways, as a "
     "number that went up; never malice, and never on a sign.",
     "the CASINO's maps; docs/vision.md 3.9, 4.31"),
    ("daemons", "ops", "First appearances counted, the first two hours",
     "Decided (answer 9): count each new noun per screen from a new game to two hours in (the Third Review's "
     "vocabulary finding), with a route or a script; the ruling waits on the numbers.",
     "tools/; tools/routes/"),
    ("companion", "app", "One app: the store's path through the server handshake",
     "Decided (answer 13; the review's companion-only build refused): the companion opens on the server handshake, "
     "and the game's emulator says plainly that it makes DAEMONS from carts the player has legally backed up. Write "
     "it into C-703's store record and the app's game screen.",
     "docs/APPSTORE.md; app/game; C-703"),
]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true", help="file each ticket with tools/tickets.py new")
    ap.add_argument("--lane", default="ops", help="the lane filing them (default: ops)")
    ap.add_argument("--skip", type=int, default=0, help="leave out the first N (already filed)")
    a = ap.parse_args()
    for project, to, title, body, where in TICKETS[a.skip:]:
        cmd = [sys.executable, "tools/tickets.py", "new", "--lane", a.lane, "--project", project,
               "--title", title, "--body", body, "--where", where, "--from", FROM, "--to", to]
        print(f"[{project} -> {to}] {title}")
        if a.write:
            r = subprocess.run(cmd)
            if r.returncode:
                sys.exit(f"stopped at: {title}")
    print(f"\n{len(TICKETS) - a.skip} tickets{' filed' if a.write else ' (dry run; --write to file)'}")


if __name__ == "__main__":
    main()
