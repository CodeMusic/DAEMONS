# roverbyteseer as a second Claude environment (T-638)

The report T-638 asks for before the user adds the connection. Written by lane ops, 2026-12-14, from a metronome
session that was itself running on roverbyteseer.

## What the ticket wants

Lanes can be sent to either machine from the Claude desktop app's environment picker: the laptop stays the free dev
instance, and roverbyteseer is added as an SSH connection and runs under limits, because it is the main server.

The limits already agreed (the user, 2026-11-25):

| Rule | Why |
|---|---|
| Builds in `~/Projects/game-build`, never the live checkouts the servers read | a build can't break a running service |
| `make -j6` at most | leaves cores for Redmine, the EUDAIMONIA replica, n8n and Hermes |
| 1-2 GB of memory for a session's work | the same |
| No `brew` relinks, upgrades or new launch agents | the always-on services depend on what is installed today |

## What is already true

- **roverbyteseer already runs Claude Code sessions.** The desktop app (19.9903.1) is installed and signed in. The
  metronome's two scheduled tasks (`daemons-metronome-a` and `-b`) start lane sessions there every quarter hour
  (FRM/README.md, THE METRONOME). Half of T-638's aim, lanes doing work on roverbyteseer, already works.
- **What a lane needs is there**: the DAEMONS checkout with `docs/private/`, agbcc in the engine fork, every lane's key in
  `~/.redmine.env`, and GitHub signed in.
- **The laptop reaches it over ssh** as `roverbyte@roverbyteseer` on the tailnet, the same way the push routine's
  `docshelf.py` step does, so an SSH connection from the laptop's app has a known-good route and key.
- **The machine**: macOS 27.2.1, 10 cores, 32 GB of memory (87% free when this was written, load about 2).

## What is missing

1. **The laptop's app has no roverbyteseer entry yet.** Only the user can add it (the ticket says so, and adding a
   connection changes an app setting). How to add one: in the laptop's desktop app, open the Code tab's environment
   picker, choose to add an SSH connection, and give it host `roverbyteseer`, user `roverbyte`, and the laptop's
   existing ssh key. *Not verified from here*: the exact menu names, and whether the app needs its own copy of the
   Claude Code CLI on the remote. roverbyteseer has no `claude` on its `PATH` (only the desktop app's bundled one), so
   if the app asks for the CLI, that is the first thing to install. It goes in `~/.local/bin`, not via brew, so the
   no-brew rule holds.
2. **Nothing enforces the limits.** They are agreed rules, and a session obeys them only if it is told them. A session
   arriving over SSH reads `~/.claude/CLAUDE.md` and the project's `CLAUDE.md`, and neither names them. Proposed: a
   short **"On roverbyteseer"** section in the project `CLAUDE.md` with the four rules above, so every session on that
   machine reads them, whether it came by SSH or from the metronome. This report does not add it: the rules are the
   user's, and the wording should be approved first (asked on the ticket).
3. **The metronome's lanes do not follow the game-build rule today.** They work in worktrees under
   `~/Projects/DAEMONS/.claude/worktrees/` (and of the engine forks), which FRM/README.md decided, rather than in
   `~/Projects/game-build`. That fits the rule's purpose, since a worktree never moves a live checkout, but not its
   letter. The CLAUDE.md section should say which it is.

## A risk to fix first

**roverbyteseer's data volume is 91% full: 40 GB free of 460 GB.** Every lane worktree of an engine fork plus its
build output takes about a gigabyte, and `~/Projects` already holds about twenty worktree-style copies
(`daemons-companion-*`, `daemons-eudaimonia-*`, `daemons-fields-*`, `pokefirered-daemons-T-748`, ...). A second way to
start sessions there will fill it faster. Before adding the connection, worth a look at what in `~/Projects` and in
`.claude/worktrees/` is finished. That clean-up is the user's to approve, because it deletes work trees. It needs its
own ticket.

## Recommendation

1. The user adds the SSH connection in the laptop's app (step 1 above), installing the CLI on roverbyteseer if asked.
2. The "On roverbyteseer" section goes into CLAUDE.md once its wording is approved.
3. A clean-up ticket for roverbyteseer's disk, before it matters.

Then T-638 can close: from the laptop the user can start a session on either machine, and every session on
roverbyteseer reads the same limits.

## Decided (the user, 2026-12-21)

"Add the CLAUDE.md section and open a disk clean-up ticket." The section is CLAUDE.md's **On roverbyteseer**: a lane
worktree counts as keeping to the build rule (point 3 above), since it never moves a live checkout. The clean-up is
T-914. The SSH connection itself is still the user's to add in the laptop's app (step 1).
