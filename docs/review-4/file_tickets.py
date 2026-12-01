#!/usr/bin/env python3
"""file_tickets.py -- The Fourth Review's open findings (at v11.422.1), as tickets for Redmine.

Written 2026-12-01 at the user's ask ("write up the open findings as tickets"), in a cloud session that cannot reach
Redmine. Run it on a machine that can (it calls tools/tickets.py new, which needs ~/.redmine.env):

    python3 docs/review-4/file_tickets.py            # prints what it would file
    python3 docs/review-4/file_tickets.py --write    # files each with tools/tickets.py new
    python3 docs/review-4/file_tickets.py --write --lane game   # file as another lane (default: ops)
    python3 docs/review-4/file_tickets.py --write --skip 16     # the rest, after the first run stopped at 16

Only JOBS are here. The findings that are still a QUESTION (the user's call) are in QUESTIONS below; per CLAUDE.md they belong in the bible's Open log, not in TODO. T-50 (play it
through) already exists and is not filed again. The lanes in --to are a suggestion: change any before --write.
Every word a ticket asks for in the game is DRAFT, as everywhere.
"""
import argparse
import subprocess
import sys

FROM = "the Fourth Review, re-checked at v11.422.1; filed at the user's ask, 2026-12-01"

# (project, to-lane, title, body, where)
TICKETS = [
    # ---- the game: fifteen-minute ROM edits first -------------------------------------------------------------
    ("daemons", "game", "PROF. CRYSTAL is CRYSTAL CLEAR at the GLOBAL INDEX",
     "The aide's two lines say PROF. CRYSTAL -- the only PROF. strings in the ROM, in the scene where her absence is "
     "the event; 1.1 says no rank anywhere. Write CRYSTAL CLEAR (Fourth Review finding 2).",
     "data/maps/PalletTown_ProfessorOaksLab/text.inc"),
    ("daemons", "game", "The warehouse Admin no longer says \"I understand now…\"",
     "A vanilla Admin says it in the room where SCORN is pointedly failing to understand; it undercuts Act 2's best "
     "beat. Rewrite in the mainland register (8.2a), never a word of understanding (finding 23).",
     "data/maps/FiveIsland_RocketWarehouse/text.inc"),
    ("daemons", "game", "DAEMON TOWER 6F loses vanilla's ghost story",
     "\"Give…me…blood…\" and a spirit \"departed to the afterlife\" stand in the town that does not know whether it "
     "may grieve. Keep the channelers; cut the blood and the afterlife; let the RESOLVER resolve a process without "
     "ruling on spirits. Settle 4.5's ORPHAN against the log and the Open list in the same pass (finding 22).",
     "data/maps/PokemonTower_6F/; docs/vision.md 4.5"),
    ("daemons", "game", "The CORPUS register pass finished, hideout first",
     "The 30 August pass left the GAME CORNER basement, HALFTONE TOWER and BRAZEN's street unfinished, with no ticket; "
     "the hideout still says \"Intruder alert!\" and MT. SMOULDER's staff \"develop amnesia conveniently\". About forty "
     "lines in 8.2a's mainland register (declares, instructs, assesses), the hideout first (findings 23, 35).",
     "the CORPUS maps; docs/vision.md 8.2a"),
    ("daemons", "game", "AL CLEAR where the record prints his name",
     "4.3's two-names device on a person: the REVIEW BOARD roster, the Hall of Fame record and the certificate print "
     "AL CLEAR; the intro's \"Do you remember his name?\" stays (T-362) (finding 21).",
     "the Review Board, Hall of Fame and certificate strings"),
    ("daemons", "game", "The Verdigris kid: craft rule 2's own example, built",
     "0.1's \"a kid in Verdigris says the town felt greener before the store went up\" is nowhere in the ROM in any "
     "wording searched. One NPC, two lines, never saying why (finding 27).",
     "the VERDIGRIS maps; docs/vision.md 0.1, 4.9"),
    ("daemons", "docs", "Say that the small hours need a real clock",
     "On a cart, flash cart or emulator with no RTC the hour never comes and nothing says so. Say it in the manual and "
     "on the USER card; whether play time gets a rare hour of its own is a separate question (finding 6).",
     "the player's manual; the USER card; src/daemons_time.c"),
    # ---- the design record ------------------------------------------------------------------------------------
    ("daemons", "docs", "The type chart PDF reprinted with its charset",
     "docs/type-chart.pdf prints every ×½ and · as mojibake -- LOGIC against CONTEXT among them. Add <meta "
     "charset=\"utf-8\"> to type-chart.html (and gbachart's template) and reprint (finding 8).",
     "docs/type-chart.html; docs/type-chart.pdf; tools/gbachart.py"),
    ("daemons", "docs", "\"Never in a room\" swept to the ruled canon",
     "8.2a's superseded ending, 4.34's \"every clause survives\" and the warehouse script's comment still say the two "
     "men were never in a room; 4.4's 2026-09-10 ruling has TY hire SCORN. Sweep the bible and the comment; no "
     "player-visible line changes (finding 1).",
     "docs/vision.md 8.2a, 4.34; data/maps/FiveIsland_RocketWarehouse/scripts.inc"),
    ("daemons", "docs", "The understandings' log entry amended to the ROM",
     "The log (T-252) and 4.36 say understandings belong to THE MARGINS; four of seven are earned on the mainland, as "
     "0.7 and the flags agree. Amend the log, not the flags (finding 3).",
     "docs/vision.md 4.36, section 10"),
    ("daemons", "docs", "The lexicon's outgrown rows",
     "Badge -> CERT is in the lexicon; the ROM says MARK and never CERT. The parcel is the CC-7, not a PACKAGE; the "
     "package CRYSTAL turns over is the ENVELOPE. Fix the rows; DAEMON LEAGUE beside REVIEW BOARD is a question "
     "(finding 26).",
     "docs/vision.md 1; tools/check_lexicon.py"),
    ("daemons", "docs", "The bible's small contradictions, batched",
     "4.7 S.T.A.R.R. \"dormant past the Review Board\" against 4.34's \"it woke when she was taken\"; 4.3 CRYSTAL "
     "\"has nothing to say\" to AL at the Hall of Fame, where the ROM's speech is better; close 4.5's open \"meet "
     "SCORN before the tower?\", which the ROM answers (finding 28).",
     "docs/vision.md 4.3, 4.5, 4.7, 4.34"),
    ("daemons", "docs", "The books agree about the books",
     "THE PROGRAMMER'S GUIDE is 28 entries in nineteen chapters (4.36), in nine (books README) and in 28 (the manual): "
     "one count everywhere. The manual turns the GUIDE's simile into a claim, which its rule 2 forbids (finding 33).",
     "docs/vision.md 4.36; docs/books/README.md; the player's manual"),
    ("daemons", "docs", "HALFTONE's colour: 3.6 and 3.7 read against 4.40",
     "The bible now restores HALFTONE's colour at DAEMON TOWER (Reversed, T-430), while 3.6 and 3.7 still say it "
     "stays grey on every holiday. Make each say what holds now -- grey only in the night's hour? -- or log why not "
     "(finding 29).",
     "docs/vision.md 3.6, 3.7, 4.40"),
    # ---- measuring ---------------------------------------------------------------------------------------------
    ("daemons", "ops", "textcensus.py: how much of FireRed's text is still FireRed's",
     "Beside the sprite census: each map's text blocks byte-identical to pret's, touched or new, a done % per town, "
     "--write to a dated docs file; ONE ISLAND's pictures (T-657) count as ours. About forty lines (finding 40).",
     "tools/textcensus.py"),
    ("daemons", "ops", "check_lexicon says the unrenamed nouns out loud",
     "GAME CORNER, S.S. ANNE, BIKE and SAFARI survive in player text. The checker lists each as kept or flags it; "
     "which to keep is the user's call (finding 41).",
     "tools/check_lexicon.py"),
    # ---- the companion -----------------------------------------------------------------------------------------
    ("companion", "hub", "One output filter in front of every mind that can answer",
     "safeLine() runs only where one daemon speaks to another player's; a daemon's own answer from any linked "
     "endpoint reaches the screen and the voice unread. One output pipeline for every provider, with a written "
     "in-character line as the fallback. The review's most urgent companion item (finding 14).",
     "server/src/meetsafe.ts; the talk path; app/platform/mind.ts"),
    ("companion", "app", "The phone's saves pruned, and written atomically",
     "Every SYNC keeps a 128 KB copy in save-backups/ and nothing prunes them; the write goes over the live file. "
     "Prune by the server's rule and write temp-then-rename (finding 15).",
     "app/platform/local.ts"),
    ("companion", "ops", "CI runs the tests",
     "C-515's Actions build the Pi programs and the site; nothing runs the server's 210 test files or tsc. One job "
     "for vitest and tsc, and the patch flow's pure parts (hash -> patch -> verify) lifted into a tested module "
     "(finding 42).",
     ".github/workflows/"),
    ("companion", "app", "The store record and privacy page describe this app",
     "APPSTORE.md answers no gambling and 4+ while THE CASINO stakes the save's money; it predates the game tab, the "
     "emulator and the microphone and says the app needs the server. PRIVACY says words stay home while a talk can "
     "reach a cloud model. Rewrite both; local-by-default, a cloud badge and children's lock are the user's call "
     "(finding 37).",
     "docs/APPSTORE.md; PRIVACY.md"),
    ("companion", "app", "patches.json pinned or signed",
     "The patch list is fetched live from main and is the trust root for every patch hash: a bad push is a bad patch "
     "on every device. Pin it to release tags, or sign it (finding 46).",
     "app/game/rom.ts; patches.json"),
    ("companion", "esp32", "DAY-mons respelled at the last two voices",
     "The LLM630's offline voice and the BOX-3's Home Assistant voice speak without sayable(); app/AGENTS.md admits "
     "both. Respell at each boundary, and at any generic speech adapter (finding 38).",
     "firmware/llm630; firmware/box3; app/AGENTS.md"),
    ("companion", "hub", "The endpoint plan's last pieces: probe, Ollama's context, tiers",
     "Registry, keys, the at-home ring, the mesh and C-480's choosing are built. Left: probe a linked endpoint "
     "(/v1/models, a test turn) before it is trusted, set Ollama's num_ctx, and the output pipeline (the filter "
     "ticket) (the endpoint spec).",
     "docs/daemons-review-4.md, Bring your own mind"),
    # ---- the playground ----------------------------------------------------------------------------------------
    ("eudaimonia", "playground", "The playground patches in the browser, and serves no ROM",
     "A tester's browser still receives the built engine, which WHERES_THE_ROMS.md says is not ours to post. The "
     "tester supplies their own ROM and the page applies the BPS, as the one app does on a phone (finding 19).",
     "server/playground.py"),
]

QUESTIONS = [
    "The third book's exception has lost both warrants 4.39 gave it (finding 4): restore one, or narrow what the "
    "mended book may say?",
    "4.33 says nothing may adjudicate; the SUBSTRATE page does, in the book's own voice (finding 5): attribute it as "
    "THE SUBTLE LAYER does, or amend 4.33?",
    "TY at Quicksilver in four places, in the ROM only after the Review Board (finding 20): stage a silent TY in the "
    "ruins, or sweep 4.3?",
    "SCORN's CALLOW line \"…It could not have.\" speaks his understanding an act early (finding 24): keep CALLOW at "
    "noticing?",
    "DAEMON LEAGUE and REVIEW BOARD, one body with two names (finding 26): which does the ROM say?",
    "No RTC, no small hours (finding 6): give play time a short, rare hour of its own?",
    "The emotional payload is post-game (finding 16): pull one hook forward to the Hall of Fame or AL's exit?",
    "TY a stranger to most players (finding 17): one unmissable, unspoken sighting -- the pier at the first crossing?",
    "Thirteen systems around a four-person story (finding 18): rule on the Third Review's vocabulary BREAK, even if "
    "refused, after counting first appearances in the first two hours?",
    "The first ferry is in Act 1 (finding 25): own it as a first crossing, and decide what is seeded there?",
    "Open the exception's thesis pages only after CRYSTAL has read the envelope (finding 43)?",
    "THE CASINO's near-miss (finding 44): make it CORPUS's, said sideways, or take the weighting out?",
    "Distribution (findings 12, 13): a companion-only build with a demo daemon for the store, the game kept to "
    "TestFlight, sideloading and the playground?",
    "Lead with the chart being vanilla's cells renamed, before a critic calls it a reskin (finding 45)?",
]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true", help="file each ticket with tools/tickets.py new")
    ap.add_argument("--lane", default="ops", help="the lane filing them (default: ops)")
    ap.add_argument("--skip", type=int, default=0,
                    help="leave out the first N (already filed: the first run on 2026-12-01 filed 16, T-692 to T-707)")
    a = ap.parse_args()
    for project, to, title, body, where in TICKETS[a.skip:]:
        cmd = [sys.executable, "tools/tickets.py", "new", "--lane", a.lane, "--project", project,
               "--title", title, "--body", body, "--where", where, "--from", FROM, "--to", to]
        print(f"[{project} -> {to}] {title}")
        if a.write:
            r = subprocess.run(cmd)
            if r.returncode:
                sys.exit(f"stopped at: {title}")
    print(f"\n{len(TICKETS) - a.skip} tickets{' filed' if a.write else ' (dry run; --write to file)'}; "
          f"{len(QUESTIONS)} questions for the Open log (not filed):")
    for q in QUESTIONS:
        print(" -", q)


if __name__ == "__main__":
    main()
