#!/usr/bin/env python3
"""file_tickets_the_whole.py -- the tickets of docs/plans/2026-12-01-the-whole.md, all filed on 2026-12-07.

A record now: --write refuses, since it would file every one of them twice (T-877).

Written 2026-12-01 in a cloud session that cannot reach Redmine, in the manner of docs/review-4/file_tickets.py.
Run it from the repo root on a machine that can (it calls tools/tickets.py new, which needs ~/.redmine.env):

    python3 docs/plans/file_tickets_the_whole.py            # prints what it would file
    python3 docs/plans/file_tickets_the_whole.py --write    # files each with tools/tickets.py new
    python3 docs/plans/file_tickets_the_whole.py --write --lane docs    # file as another lane (default: ops)
    python3 docs/plans/file_tickets_the_whole.py --write --skip 5       # the rest, after a run that stopped at 5

Only JOBS are here: what the user asked for on 2026-12-01, and what they decided that day by multiple choice (D2, D3,
D4, D7). What is still a QUESTION is in QUESTIONS below and is not filed. The first demo needs no new ticket: T-648,
T-649 and E-27 exist, and CYCLE below says how they would go into a cycle (the user's pick, at refinement). The lanes
in --to are a suggestion: change any before --write. Every new word is DRAFT.
"""
import argparse
import subprocess
import sys

FROM = "the user, 2026-12-01"
PLAN = "DAEMONS docs/plans/2026-12-01-the-whole.md"

# (project, to-lane, title, body, where)
TICKETS = [
    # ---- P1: one install makes a host, and the host fills THE MACHINES (decided first, D7) ----------------------
    ("companion", "hub", "A host's ask carries its memory and disk too, and the hub keeps the newest for each host",
     "DAEMONS Server already says its name, caps, cores, speed, load and what it holds on every ask for work. Add memory "
     "and disk (it reads both for its own dashboard), keep the newest with the host's connectome entry, and add the "
     "host's switch SHOW THIS COMPUTER ON THE HOUSE'S DASHBOARD (on for the household, never sent to THE COMMONS). "
     "Numbers only. Decided first, with the first demo (D7).",
     f"{PLAN} P1; SERVER.md; daemons-server src/mesh.ts"),
    ("eudaimonia", "playground", "THE MACHINES read from the hub's hosts: what each offers, and why it rests",
     "The panel reads the hub's hosts, so a paired DAEMONS Server appears with no second login agent and no key file; "
     "each card also says which work is switched on, its HOARD offer and how full, and when it rests, why. The site "
     "still samples the machine it runs on; the old reporter (bindEudaimonia.sh machine) keeps working until each "
     "machine has moved, then is retired. The roles leave the code for a setting.",
     f"{PLAN} P1, 5; src/machines.ts"),
    # ---- P2: the Tiiny (decided, D3: a host beside it, and a connector on it) -----------------------------------
    ("eudaimonia", "playground", "THE MACHINES draws the Tiiny's own load and loaded models with its key",
     "Today the probe asks for the model list with no key and learns only that it answers. With its key one call "
     "returns its NPU, processor, memory, disk and NPU memory in use, and the models loaded (dev.tiiny.ai, the "
     "hardware reference). The key stays on the server, never shown back.",
     f"{PLAN} P2, 6; src/machines.ts probeTiiny"),
    ("companion", "hub", "A host beside the Tiiny that speaks for it",
     "The Tiiny's SDK (v0.0.7) manages the device and runs models; it is no way to put a program on it. So a host on "
     "the computer the Tiiny is plugged into speaks for it: its load and loaded models, the hot model kept loaded (a "
     "call loads and unloads), its thinking and its voices offered to THE MESH as a node, one request at a time. "
     "Decided by the user, by multiple choice (D3).",
     f"{PLAN} P2, 6; TIINY.md; C-388"),
    ("companion", "hub", "The hub's bridge added to the Tiiny as a custom MCP connector",
     "The one documented door onto the Tiiny is a custom MCP connector (HTTP, stdio or SSE), run on the computer or on "
     "the Tiiny; its tools are offered inside the Tiiny's own Task Mode. C-699's bridge is already a stdio MCP server. "
     "Try it both ways and say what a connector run on the Tiiny may reach and whether it stays running. Decided (D3).",
     f"{PLAN} P2, 6; seer/hermes/daemons_mcp.py"),
    # ---- P3: the house's own agent (decided, D2: a plugin on a pinned fork) -------------------------------------
    ("companion", "ops", "The house's agent as a Hermes plugin on a fork pinned at upstream's tag: one seat, a spike",
     "Hermes is MIT and made to be extended by plugins (tools, hooks, a platform, memory, skills, MCP) and ships over a "
     "thousand commits a release. So: a fork kept exactly at upstream's tag, as CodeMusic/redmine and CodeMusic/n8n "
     "are, and everything of ours in a plugin repository beside it (DRAFT name daemons-hermes); installers for the Mac "
     "and Windows carry both under our name. The spike gives it one seat in one tenancy: it reads its lane's items, "
     "holds WORKING MEMORY, proposes, and waits in WAITING ON YOU. It names the hot model and no other. The texting "
     "forwarder (TEXTING.md 4.4) lives in the same plugin. Decided by the user, by multiple choice (D2).",
     f"{PLAN} P3, 6; C-699; TEXTING.md"),
    # ---- P4 to P8: asked for on 2026-12-01; each is designed before it is built ---------------------------------
    ("eudaimonia", "playground", "THE BREATH as a tenancy's setting: a cycle's length, cycles to a Revolution, when the demo falls",
     "Three numbers on a tenancy, inherited down its levels as words and run mode are: how long a cycle is, how many "
     "Forward cycles before a Horizon, and whether the demo follows every cycle or every Revolution. A cycle becomes an "
     "object of the tenancy. DAEMONS is the first to carry it and nothing changes for it (one week, two Forward and a "
     "Horizon, a demo each cycle).",
     f"{PLAN} P4; E-40; daemons-praxis"),
    ("eudaimonia", "playground", "Two components more on a type, pages and discussion; two starter types more, SALES and MARKETING",
     "A wiki (the engine has PAGE as a kind) and discussion beside board, calendar, points, breath, parallax and "
     "reviews; SALES and MARKETING beside the starter types, their words the user's to write (DRAFT).",
     f"{PLAN} P4; E-35"),
    ("eudaimonia", "playground", "The demo's agenda and clips; the live showing, its chat kept in the demo where it happened",
     "On FRM/README.md's demo page (T-648, T-649, E-27, E-28): an agenda made before the demo from the cycle's closed "
     "items; clips beside the screenshots; and LIVE -- the first showing has a chat beside it, a comment or a question "
     "pauses the presenter, the presenting daemon answers in words and then in its voice, and the exchange is kept in "
     "the demo at that moment for every later showing.",
     f"{PLAN} P5; DAEMONS FRM/README.md"),
    ("eudaimonia", "playground", "The MANAGER seat, and the tree link that keeps its 1:1s",
     "A MANAGER seat on a tenancy, a person's or a daemon's. The tree link keeps its 1:1s as a PARALLAX link keeps its "
     "meetings: one for each worker in each cycle. A daemon's is written from its WORKING MEMORY, what it closed, what "
     "waits and its lane's health; the manager answers with what to unblock, reorder or ask. A 1:1 makes commitments "
     "inside the tenancy; anything outward waits for a person. Whose notes an admin reads is OPEN (D6).",
     f"{PLAN} P6, 7; PROJECTS.md 14"),
    ("eudaimonia", "playground", "Making a company: the CEO seat, named seats linked to tenancies, and the org chart drawn from them",
     "On E-40: choose tenancies already running or make them on the way; a CEO seat, required, and any others (CTO, "
     "COO, CFO, a VP) each linked to the tenancy it heads; an org chart drawn from the seats and the tree, a change to "
     "it being a change to the seats; one Revolution for the company over its functions' own cycles. Between functions "
     "a PARALLAX, never a 1:1; between two daemon seats it is marked as its own and is never a person's (decided, D4). "
     "Whether a daemon may hold the CEO seat is OPEN (D5).",
     f"{PLAN} P7, 7; E-40"),
    ("eudaimonia", "playground", "The roster of lanes and who holds each now; letting an agent go; lanes retired at a project's end",
     "On E-42: one act makes a lane, its user and its daemon in the management system and on the dashboard, on "
     "request. THE ROSTER lists every lane with its daemon, its user, what it holds and who holds it now (the agent or "
     "session, and its machine): on 2026-12-01 that took reading every session's record, two lanes with work in hand "
     "had no live session and one had no account and no daemon. Letting one go returns its open items to the Cycle "
     "Backlog, folds its WORKING MEMORY into the record, revokes its key and frees its daemon; at a project's end its "
     "lanes are retired together. A lane whose queue outgrows its pace may propose a hire, which a person or a "
     "manager takes or declines.",
     f"{PLAN} P8; E-42, E-36"),
    # ---- from a handover of 2026-11-28, attached by the user on 2026-12-01 --------------------------------------
    ("daemons", "ops", "CLAUDE.md: opening a folder with GitHub Desktop raises a dialog, it does not add the repository",
     "The line that says to add a new repository to GitHub Desktop with `open -a` is half true (read from Desktop "
     "3.6.6's source): it raises ADD LOCAL REPOSITORY and waits for a click, a second dialog of the kind is dropped, "
     "and the only bulk add is two or more folders dropped on the window. Correct the line; propose it to the user.",
     "CLAUDE.md, Layout"),
    ("daemons", "ops", "T-639: every repository is defined from the folders or a kept list, never from GitHub Desktop's list",
     "Desktop's list is the least durable link: a real clone has a .git directory, a worktree a .git file. Define "
     "EVERY REPO from the folders or from a list file kept in a repository; Desktop's list is then something to "
     "rebuild. Never open or script against Desktop's own database. A wording change to T-639, for the user to rule on.",
     "T-639"),
    ("daemons", "docs", "The method's design repository linked in as context, once the user has ruled on its name and its reach",
     "As the siblings are linked: a sibling clone and a gitignored symlink, a stanza in setup.sh, a line in .gitignore "
     "and two in CLAUDE.md, all written out in that repository's own linking page and none applied. The link's name "
     "and whether the repository stays private are the user's; while it is private a machine with no sign-in needs a "
     "read-only deploy key.",
     "setup.sh; .gitignore; CLAUDE.md"),
]

# what is still the user's to rule (the Open log, not TODO)
QUESTIONS = [
    "D1. One core or two? Proposed: one, EUDAIMONIA on PRAXIS, as ruled on 2026-11-29.",
    "D5. May a daemon hold the CEO seat? Proposed: yes; one named person still wears the hat.",
    "D6. Whose 1:1 notes may an admin read? Proposed: a daemon's in full; two people's, their commitments only.",
    "Does every ceremony carry DONE WHEN and WATCHED BY, and is one nobody read let go at the tuning? Proposed: yes.",
    "Does a review or a meeting between two seats show which mind each used? Proposed: yes.",
]

CYCLE = "python3 tools/tickets.py cycle --lane ops --name R1C2F --add T-648 T-649 E-27    # the first demo (D7)"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true", help="file each ticket with tools/tickets.py new")
    ap.add_argument("--lane", default="ops", help="the lane filing them (default: ops)")
    ap.add_argument("--skip", type=int, default=0, help="leave out the first N (already filed by a run that stopped)")
    a = ap.parse_args()
    if a.write:
        raise SystemExit("all of these were filed on 2026-12-07 (T-722): nothing filed")
    for project, to, title, body, where in TICKETS[a.skip:]:
        cmd = [sys.executable, "tools/tickets.py", "new", "--lane", a.lane, "--project", project,
               "--title", title, "--body", body, "--where", where, "--from", FROM, "--to", to]
        print(f"[{project} -> {to}] {title}")
        if a.write:
            r = subprocess.run(cmd)
            if r.returncode:
                sys.exit(f"stopped at: {title}")
    print(f"\n{len(TICKETS) - a.skip} tickets{' filed' if a.write else ' (dry run; --write to file)'}; "
          f"{len(QUESTIONS)} questions for the user (not filed):")
    for q in QUESTIONS:
        print(" -", q)
    print("\nThe first demo's tickets exist already. Into a cycle, at the user's pick:\n  " + CYCLE)


if __name__ == "__main__":
    main()
