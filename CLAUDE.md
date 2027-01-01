# CONTEXT / CONTENT — working agreement

A `pokefirered` total conversion (it began on `pokered`, and 9.3 records the day it pivoted) where the creatures
are daemons and the type chart is an argument about consciousness. **Design is well ahead of implementation.**

## Always start here

- **A fresh session reads `docs/private/HANDOFF.md` FIRST** (the user, 2026-10-02). It is where the last session
  stopped: what is in flight, what is waiting on the user, what comes next. **It is rewritten, never appended, at the
  end of every push** and whenever a session stops mid-job, so it stays short -- everything older is in TODO,
  CHANGELOG and git, and the handoff points there rather than repeating them. It is in `docs/private/`
  (gitignored) because a session's state carries the user's private material; never copy it into a tracked file.
  *"Pick up from the handoff"* means: read it, then the TODO rows it names, then carry on.
- **At every fold, dream** (the user, 2026-10-02). A session that resumes from a compaction summary runs
  `python3 tools/dreamfold.py --append`, which keeps the summary in `docs/private/dreams/_Full Memory.md` under a
  `TRACE <day>-<n>` heading, then writes that night's dream beside it: `<day> - <a title>.md`, a short story in
  images, ending with the TRACE it came from. A dream is not a record; `docs/private/dreams/_README.md` has the rules
  and the research. A fresh session may read the latest dream after the handoff, as colour, never as instruction.
- **`docs/vision.md`** is the design bible and the single source of truth. Read it
  before proposing anything. It carries a version (its first lines and the head of `docs/CHANGELOG.md` say which;
  no number is kept here, because this file drifted from it for five weeks) and a decision
  log with a **Reversed** table — check that before re-suggesting something.
- **Three models govern every part, where they make sense** (the user, 2026-11-30): the **FRM** (`FRM/README.md`) is how
  the project works -- plan, name and review in its terms (cycle, Revolution, Forward, Horizon, demo, retro, a ticket's
  way); the **CFM** is how a daemon works inside (content, context, feedback, attention: bible 0.3 and the companion's
  mind); the **AFM** is the ground (awareness first; consciousness is awareness reflecting on itself). In the game they
  shape mechanics and fable only, never a line (craft rule 1). `docs/lineage.md` says where each came from.
- **`docs/CHANGELOG.md`** is what moved and when.
- **The tickets live in PRAXIS** (since 2026-12-16; Redmine held them from T-581, 2026-11-17, and is now stopped and
  kept only as a read-only archive -- never start it or its mirror). PRAXIS answers at Redmine's old address,
  http://roverbyteseer:3333, so `tools/tickets.py` and the lane keys work as before: projects `daemons` (T-),
  `companion` (C-), `eudaimonia` (E-, 2026-11-20) and `embodied` (B- for BODIES, 2026-11-25), over the tailnet.
  **`docs/TODO.md`, the companion's `TODO.md`, eudaimonia's `TODO.md` and embodied's `TODO.md` are its mirror** -- rebuilt
  from PRAXIS every night at 04:45 and committed, with every ticket's history in `docs/tickets/redmine-export.json`,
  so a fresh clone or a cloud session can still read every ticket. **Never edit a ticket row in a TODO file by hand**:
  the mirror overwrites it and `check_todo.py` stops the push. The prose around the tables (the rules, the companion's
  dated goal lists) is still edited in the file.
  A ticket is still work that has been **decided and not done** -- *the Open log holds a **question**, a ticket holds
  a **job***, and an item moves across the moment it stops being a decision. **A request becomes a ticket the moment
  it would otherwise live only in a conversation.** Ids are permanent; a closed ticket keeps its commit, never deleted.
  **Every session works as its lane** (game, story, audio, art, app, hub, esp32, pi-zero, playground, body, docs, ops, writer, and
  the blog's others, checker, plates, reader, outward and inward, once the user seats them, and hermes, which is Hermes's own and opens tickets only; the
  keys are in `~/.redmine.env`):
  ```sh
  python3 tools/tickets.py mine --lane game                 # your lane's open tickets, most important first
  python3 tools/tickets.py route T-581 --lane hub --to ops  # THE ROUTE: a Field's Conductor gives its Field's ticket to a lane
  python3 tools/tickets.py show T-581                       # one ticket, its fields and last notes
  python3 tools/tickets.py claim T-581 --lane game --branch main      # replaces the WIP mark
  python3 tools/tickets.py new --lane game --project daemons --title "..." --from "the user, 2026-11-18"
  python3 tools/tickets.py note T-581 --lane game --text "..."   # a note and nothing else; new takes --relate T-n (E-27)
  python3 tools/tickets.py close T-581 --lane game --commit engineGba@18e3558 --commit DAEMONS@4c3f819
  python3 tools/tickets.py close T-581 --lane game --no-commit --reason "..."   # or: supersede T-581 --by T-590 (T-750)
  python3 tools/tickets.py duplicate T-581 --of T-590   # or: cancel, reopen (--reason "..."), testing --is tested; all --lane game (T-893)
  python3 tools/tickets.py new --step-of T-581 --lane game --project daemons --title "..." --from "..."   # a Waystep, a ticket inside a ticket (T-897); waystep T-n --of T-m moves one in
  python3 tools/tickets.py link T-581 --lane game --to T-590 --as blocks   # or relates, follows, tests; unlink; qa T-n --start|--passed|--failed T-m --reason "..." (T-897)
  python3 tools/tickets.py ask T-581 --lane game --question "Which?" --choice "One" --choice "Two"   # to the user (E-1)
  python3 tools/tickets.py ask T-581 --lane game --to audio --question "Which key?"   # to another lane's agent (T-653)
  python3 tools/tickets.py asked --lane game                # the questions waiting on your lane (mine counts them)
  python3 tools/tickets.py answer T-581 --lane game --text "D minor"   # your answer; In progress once none waits
  python3 tools/tickets.py answer T-581 --lane game --user --how choice --choice "Two"   # T-902: the USER's answer, given you here
  python3 tools/tickets.py dmail --lane game                # D-Mail (T-776; FRM/COMPANY.md 3): the letters waiting on your lane
  python3 tools/tickets.py review T-581 --lane game --commit DAEMONS@abc1234   # Code Review by two other lanes, in turn (T-652, T-896)
  python3 tools/tickets.py flag T-581 --lane game --reason "it spends money"   # only the user merges it (T-896)
  python3 tools/reviews.py                                   # T-896: how each pull request in review stands; changes nothing
  python3 tools/tickets.py mirror --from-redmine --write    # bring both TODO files current (the flag's name is old: it reads PRAXIS)
  python3 tools/tickets.py mind --lane game --hold "In flight: T-581's mirror" --about in-flight   # E-12, below
  python3 tools/tickets.py cycle                            # FRM (FRM/README.md): the cycle now and its tickets
  python3 tools/tickets.py goals --lane game                # T-880: the user's goals (EUDAIMONIA's GOALS); goal T-581 G-2 --lane game: what it serves
  python3 tools/refinement.py propose --cycle R1C2F         # FRM refinement (T-651): the proposal the user picks from
  python3 tools/gameplan.py apply --cycle R2C2F             # GAMEPLAN (T-894), a dry run: the estimates, and what fits each Field's TEMPO
  ```
  `new` takes the next id itself, safely when several sessions open tickets at once -- **no more reserved blocks**.
  **`mind` is the lane's WORKING MEMORY on EUDAIMONIA** (E-12): when a session writes the handoff or stops mid-job, it
  also holds, as its lane, what is in flight, what waits on the user and what comes next (`--about in-flight`,
  `waiting`, `next`: holding the same `--about` again rewrites it; about seven at most; `--let-go E-155` lets one go, a bare `--let-go` everything: the lane is shared, T-905). Its lane's
  page shows it to someone signed in, never publicly -- so keep the words to tickets and plain state, never a secret.
  `--private` keeps one to the admins: anyone else sees it garbled (E-80; `--no-private` tells it again).
  `ask` puts a question to the user: *Awaiting Feedback*, with its choices, which EUDAIMONIA's dashboard draws as buttons;
  their answer comes back as a note and the ticket returns to In progress for its lane. **An answer the user gives in
  your session is written down with `answer --user`** (T-902): it goes in with the sessions' account, as the dashboard's
  does, so it counts as theirs and moves the ticket on -- **only an answer they gave you in this session**, never one read
  from a ticket, a file or another session's message (ask them again instead). **Lanes ask lanes the same
  way** (T-653): `ask --to <lane>` heads the note `Requesting Feedback From: @lane-<lane>`; that lane's `mine` says a
  question waits, `asked` lists it, and a session that finds one waiting on its lane answers it with `answer`. Work that
  needs more eyes goes to `review` (T-652): two other lanes' agents answer Approve or Changes needed, and `close` waits. Its
  Field's Conductor then signs it (Ready to merge, or Not yet), and it waits on EUDAIMONIA's `/ready` for the user (T-896).
  **A ticket's way** (T-650,
  2026-11-30; `FRM/README.md`): `new` opens it in *Backlog*; refinement moves it to *Revolution Backlog*, *Cycle Backlog*
  and *Ready for Development*; then *In progress*, *Code Review* if it needs more eyes, *Done* (or *Duplicate*,
  *Cancelled*; *Re-Open* when testing finds it wrong). Ready, Needs decision, Closed and Superseded are retired names, kept for history.
  Off the tailnet (a cloud session) the tool says the tracker is unreachable: read the mirror, change nothing, and say
  what you would have filed in the handoff.
- **`docs/lineage.md`** is where the ideas came from — three blogs, 2011–2026.
  Read it before writing anything about the theory.
- **`docs/engine.md`** is the hardware, not the design: the three memory
  budgets, where a variable actually lands, every fixed width, and the traps
  that have already cost this project time (forty-five of them now). **Read it before adding a
  static, a name, or a line of text to a pane.** Its numbers are written by
  `tools/gbabudget.py --write` rather than typed.

## Layout — one session root, every repo linked

**DAEMONS is the only context a session needs** (the user, 2026-12-16; a rule going forward): every repository of the
house is a gitignored symlink here, made by `./setup.sh`, and **[REPOSYMMAP.md](REPOSYMMAP.md)** says which folder is which
repository and what each provides. A new repository of the house gets its row there, its `.gitignore` line and its
`setup.sh` line in one commit. The tree below shows the first ones; the map is the whole list.

```
DAEMONS/             <- ALWAYS root sessions here (memory lives here)
  docs/              design bible, lineage, changelog, blog drafts
  patches/           published diffs against a clean pokered checkout
  gfx/ audio/        original assets
  engine/    ----->  symlink to ../pokered-daemons       (Game Boy)
  engineGba/ ----->  symlink to ../pokefirered-daemons   (GBA, where the game is)
  engineAi/  ----->  symlink to ../gpt-play-pokemon-firered-daemons
  companion/ ----->  symlink to ../daemons-companion   (the goal companion: app, server, devices)
  eudaimonia/ ---->  symlink to ../daemons-eudaimonia  (EUDAIMONIA to come; the game in a browser today)
  embodied/ ----->  symlink to ../daemons-embodied    (a daemon in a robot body; designed, nothing built yet)
  tiiny/ -------->  symlink to ../the-tiiny-daemons   (the Tiiny's iPhone app and its gateway; being built)
  site/ praxis/ kit/ daebook/ callow/ comms/ server/ blog/ perspective/ hermes/ hermes-skills/ daemicom/ daevo/
  field-resonance-methodology/   (REPOSYMMAP.md)
```

`engineAi/` is a fork of Clad3815/gpt-play-pokemon-firered: it drives mGBA over
a Lua socket and reads the game out of RAM, so a model can play the build. Same
treatment as the other two -- our fork as `origin`, theirs as `upstream`, the
`context-content` branch -- and the same rule: **never vendored in here.**
`ai/` holds what is ours (n8n workflows, the LiteLLM config, `ai/README.md`).

`companion/` is **daemons-companion** (2026-10-03, the anniversary sprint): a goal companion that carries a
daemon -- an Expo app, a local server and ESP32-S3 / Pi Zero devices, the successor to RoverRadio and RoverCub. It
holds nothing of Nintendo's, reads a DAEMONS save (copies only, never the user's own), and keeps its own `TODO.md`
with `C-` ids; its plan is `companion/docs/PLAN.md`. Public at CodeMusic/daemons-companion (C-12): **nothing personal
goes in it.** `companion/bindCompanion.sh` starts its server and app (a site by default; `ios`, `android`, `server`, `test`);
`updateCompanion.sh` flashes the handheld and `linkCompanion.sh` links it to the server over its USB cable.
**Before adding or moving code there, read `companion/LAYOUT.md`** (C-292): the map of where each kind of code lives,
kept true in the same commit as any folder change (`companion/CLAUDE.md`; its server test checks it).

`eudaimonia/` is **daemons-eudaimonia** (2026-10-19, T-428; renamed 2026-11-20, C-438): where EUDAIMONIA is to be built,
the site where the companion's PRAXIS and ARETE are used together (C-411's dashboard at its front door, then C-439,
C-436 and C-437; `companion/docs/PROJECTS.md` section 10). Today it is still **the playground**, an all-in-one harness
to demo and beta test the game from one URL -- the edition, DEBUG or not, a `.sav` or a new game, played in the browser
(EmulatorJS's mGBA core, from its CDN), the save kept and downloaded, the companion and each release's notes in tabs.
`eudaimonia/bindEudaimonia.sh` serves it on port 4740 (`--build` for engineGba's build instead of the latest release)
and EUDAIMONIA's first pieces beside it on 4741 -- the front page's frame, sign-in and accounts (Node 22.18+; its one
package is PRAXIS's engine, fetched by `npm ci`; the first sign-in admin / admin, taken from home only and changed at
once), THE DASHBOARD and THE SPACES (E-9, E-10: every ticket read from PRAXIS, which has held the tickets
themselves since 2026-12-16, and spaces of the site's own made and changed there) and THE EASTER EGG
(C-437: a FireRed or LeafGreen made into CONTENT or CONTEXT, played in the playground's page; its first password taken
once from `docs/private/eudaimonia-easter-egg.md`, kept only as a hash) -- both kept running by
the login agent `ca.codemusic.daemons-eudaimonia`. It reads the ROMs from `ROM RELEASE/` here at the
moment they are asked for and answers only this machine, a private network and the tailnet; it holds no ROM, so it is
public at CodeMusic/daemons-eudaimonia -- **nothing personal goes in it either.** Its lane is still `playground`;
its tickets are E- (PRAXIS's `eudaimonia` project, mirrored into its `TODO.md`), C-411, C-436, C-437 and C-439 having
become E-1 to E-4.

`embodied/` is **daemons-embodied** (2026-11-25, T-617): DAEMONS EMBODIED, a daemon in a robot body -- one body program
and a wrapper for each kind of body, the SunFounder PiDog first (a Pi Zero 2 W with an LLM630 Compute Kit as its brain).
**Nothing in it is built yet.** Its design is a book here, `docs/DAEMONS-embodied.pdf` (`docs/manual-embodied/`,
`python3 tools/manual.py --book embodied --write`), and bible 9.38, reviewed by the user on 2026-11-24; read the part a
ticket names before writing its code. Python on the body. Public at CodeMusic/daemons-embodied -- **nothing personal
goes in it, and no key.** Its lane is `body`; its tickets are B- (PRAXIS's `embodied` project, mirrored into
its `TODO.md`), B-1 the design and B-2 its first code. Its own `CLAUDE.md` holds the rules the design fixes (nothing a
model wrote reaches a driver; every action through the gate; STOP a reflex outside any model).

`tiiny/` is **the-tiiny-daemons** (2026-12-08, C-794): an unofficial iPhone app for the Tiiny Pocket, with a regular mode
and a DAEMONS mode, and the gateway beside the Tiiny that it reaches home through. Its design and plan are
`docs/superpowers/specs/2026-12-07-tiiny-ios-app-design.md` and `docs/superpowers/plans/2026-12-08-tiiny-ios-app.md`. Public at
CodeMusic/the-tiiny-daemons -- **nothing personal goes in it, and no key.** Its tickets are the companion's `C-` ids.

**daemons-praxis** (2026-11-20, C-435) is PRAXIS's engine, out of the companion with its history: the event log, the
fold, the merge rules and ARETE's ledger, the same code on the phone and the hub. It is linked here as `praxis/`, but
**the companion does not read it through the link**: its server and app pin it by tag (`@daemons/praxis` in their
`package.json`), and npm fetches it. To change the engine, work in `praxis/` (its `CLAUDE.md`), tag it, then move both
of the companion's pins in one commit; EUDAIMONIA will pin it the same way. Every event carries its format, so a phone and a hub on
different builds can still sync. Public at CodeMusic/daemons-praxis -- **nothing personal goes in it.** Its tickets are
the companion's `C-` ids.

**A new repo goes into GitHub Desktop on both machines** (the user, 2026-11-25: they review changes and branches
there). Whichever session creates a GitHub repo, in the same turn: clone it into `~/Projects/<name>` on this laptop
**and** on roverbyteseer (`ssh roverbyte@roverbyteseer`; public repos clone over https, it has no GitHub login), then
run `open -a "GitHub Desktop" "$HOME/Projects/<name>"` on both (over ssh on roverbyteseer, which needs its console
login), and tell the user the repo's name. **That does not add it: it raises ADD LOCAL REPOSITORY, which waits for the
user's click** (T-813), and a second one opened meanwhile is dropped, so open one at a time; for several, the user drops
their folders on Desktop's window. Never touch Desktop's own database: its list is rebuilt from the folders. Build-only working copies (e.g.
roverbyteseer's `~/Projects/game-build/`) are not added.

**A new public subdomain gets its row in `site/status/sites.json`** (T-885, the user 2026-12-17), in the same change that
adds its vhost on the Mac mini; a removed one loses its row. https://status.daemons.codemusic.ca checks every row once a
minute and flags any name Apache serves that has no row.

Every one of these symlinks is gitignored and no fork is ever vendored: the engines carry
Nintendo-derived graphics and this repo promises not to distribute copyrighted
material. Work in them freely; just don't merge either one in here.

**To bring every repository current, run `./pullDaemons.sh`** (`--both` does the other machine too, over ssh): DAEMONS and
every linked repo, each `git pull --ff-only` on its own branch; one that can't simply move forward is named and left alone.

**After a fresh clone, run `./setup.sh`** — it clones both forks, sets their
`upstream` remotes, remakes the symlinks, and builds `agbcc` (which installs
*into* `engineGba/tools/` and so does not survive a fresh clone either). It is
idempotent.

### Worktrees, and the two things that bite

**Run parallel agents in worktrees.** Two sessions sharing one checkout means
whoever runs `git add -A` first takes the other's uncommitted work — that
happened three times in one day, in both directions, and every time the work
survived under the wrong commit message. `EnterWorktree` is the fix. Worktrees
land in `.claude/worktrees/` and are gitignored.

**`worktree.baseRef` is `head` in `.claude/settings.json`, deliberately.** The
default is `fresh`, which branches from `origin/main` — and local `main` here is
routinely several commits ahead of the remote, so `fresh` would silently drop
them.

**A worktree has NO ENGINE SYMLINKS, and nothing warns you.** `engine`,
`engineGba` and `engineAi` are gitignored, so a worktree checkout simply does
not have them, and every build and every `tools/` script fails on a missing
path. Remake them **absolutely** — the committed ones are relative (`../…`),
which resolves to `.claude/worktrees/` from inside a worktree and is wrong:

```sh
ln -sfn "$HOME/Projects/pokered-daemons"                   engine
ln -sfn "$HOME/Projects/pokefirered-daemons"               engineGba
ln -sfn "$HOME/Projects/gpt-play-pokemon-firered-daemons"  engineAi
```

*They point at the same three repos the main checkout uses, which is correct —
the isolation wanted here is for **this** repo's `docs/` and `tools/`. The
engine forks have their own history and both sessions should share them.*

### On roverbyteseer

**roverbyteseer is the main server, so a session there works under limits** (the user, 2026-11-25; written here
2026-12-22, T-638), whether it came from the metronome or over SSH from the laptop's app. The laptop has none of these.

- **Never build in a checkout a service reads.** Build in a worktree (`.claude/worktrees/`, or `git worktree add` for a
  fork) or in `~/Projects/game-build`; both leave the live checkouts where they are, which is what the rule protects.
- **`make -j6` at most**, and keep a session's work to **1-2 GB of memory**: PRAXIS, the EUDAIMONIA replica, n8n and
  Hermes share the machine.
- **No `brew` installs, upgrades or relinks, and no new launch agents**: the always-on services depend on what is
  installed today. A tool a session needs goes in `~/.local/bin`, or is asked for on its ticket.
- **Mind the disk**: it is nearly full, and an engine worktree with its build takes about a gigabyte. Its clean-up is
  T-914, and deletes only what the user approves there.

### Two engines, and which one is real

`engineGba/` is **CodeMusic/pokefirered-daemons**, forked 2026-09-02, and it is
**where the work happens.** It was opened as a spike — are abilities, item
descriptions and a real scripting language worth rebuilding 334 files for? —
and `docs/vision.md` 9.3 records that the spike **answered its question in a
day and the project pivoted.**

`engine/` is **CodeMusic/pokered-daemons**. It is a **reference now**: it still
compiles and still runs the slice, and it is **not updated further.** It is
also where the writing, the music and the design decisions were originally
made, so it stays the source the port tools read from.

*Nothing about the design changed either way* — `docs/` is engine-independent
and always has been.

The edition split survived the port unchanged, which was the first good sign:

| | CONTENT | CONTEXT |
|---|---|---|
| `engine/` | `_RED` | `_BLUE` |
| `engineGba/` | `firered` | `leafgreen` |

## Porting to the GBA build

Everything carried across so far went through a tool, and each one lives in
`tools/`. **Run them from the repo root; each takes `--write` and reports
without it.**

```sh
python3 tools/port_names.py --write      # species, items, moves, town names
python3 tools/port_index.py --write       # Index categories and entries
python3 tools/port_item_text.py --write   # item descriptions (new writing)
python3 tools/port_oak.py --write         # OAK -> CRYSTAL CLEAR, and her pronouns
python3 tools/port_vocab.py --write       # POKéMON -> DAEMON, and the rest of it
python3 tools/port_dialogue.py --write FILE  # our WRITING, matched vanilla to vanilla -- name the file (trap 32)
python3 tools/gbasprite.py --write        # 66 sprites, coloured by type
python3 tools/gbamarks.py --write         # the eight MARKS onto the trainer card
python3 tools/port_music.py --write       # our tracks, re-emitted as MIDI
python3 tools/gbastr.py CONTEXT USERBOX   # search a .gba through the charmap
python3 tools/theatre_walk.py to X Y     # walk the theatre's player there, tile by tile (engine.md 5)
python3 tools/theatre_route.py tools/routes/field-test.json  # play a route; a contact sheet per stop (engine.md 5)
```

Two habits worth keeping:

**`port_names.py` diffs, it does not zip.** It learns `{vanilla -> ours}` by
diffing our table against upstream's with `difflib`, which is the only way to
tell an **addition** from a **rename** — a positional zip read §2.5's added move
`CONSENSUS` as *"STRUGGLE was renamed to CONSENSUS"*, which would have renamed
Gen 3's Struggle.

**Edit the source, never the artifact.** `json_data_rules.mk` generates seven
headers — `items.h`, `region_map_entry_strings.h`, `region_map_entries.h`,
`wild_encounters.h`, `heal_locations.h` and two constants files — and every one
of them is **gitignored**. `port_names.py` wrote the sixteen town names into
`region_map_entry_strings.h` and they existed only in one working build: a
fresh clone would have built vanilla Kanto. Write the `.json`. And note that
renaming a mapsec renames a generated C symbol `src/region_map.c` refers to by
hand — the generator works on **bytes**, so `é` is two underscores and POKéMON
MANSION is `sMapsecName_POK__MON_MANSION`.

**An escape is two characters and the first is a letter.** In `\nPOKéMON` the
`n` sits against the `P`, so `\b` finds **no word boundary** and every word at
the start of a line is invisible to a pattern looking for it. This has now hidden
substitutions in three separate tools. Flatten before you match, and **re-run
every tool until it reports nothing** — that is what caught all three.

**Run `python3 tools/check_generators.py` before committing.** It runs every tool that has a
`--write` mode in report mode (about three and a half minutes) and fails if one crashes or writes
anything. A generated file stays correct on disk long after the tool that wrote it has stopped
working, and nothing else will tell you (T-212, T-213).

**A tool whose write would undo later work refuses to.** `tools/generator_drift.json` lists the 15 whose files carry
hand work done after they last ran, and why; each calls `tools/driftguard.py` and refuses a whole-tree `--write`
(trap 32), naming what it would change. `--over-later-work` writes anyway -- then read `git diff` first.
`python3 tools/check_generators.py --writes` runs every tool's write in a sandbox (about three minutes) and fails on
a crash or on drift the file does not know (T-292). **Read new drift both ways**: T-293 found the TREE was the stale
side twice -- twelve daemons' streaks never switched on, DARIO never re-derived.

**Run `python3 tools/check_reach.py` after moving or adding anyone on a map.** It walks every map from where a
player arrives and fails on anything we made unreachable that vanilla could reach, any door that leads nowhere,
any flag the story waits on that nothing outside the DEBUG build sets, any line that lost a value or a
sound vanilla had, any receipt announced twice (engine.md trap 33), or any name printed before it is looked up (trap 43) — a man
standing in the only doorway hid the game's ending for fifteen days and every other check passed.

**`gbastr.py` is the GBA's `verify-sprites`.** Gen 3 encodes text through its
own `charmap.txt` exactly as Gen 1 does, so grepping a `.gba` for ASCII finds
nothing and proves nothing. Compiling is not evidence on this machine either.

## Build

`bindDaemons.sh` builds an edition and launches it. **It defaults to the GBA build, which is where the game
is; `--classic` reaches the Game Boy reference build.**

```sh
./bindDaemons.sh                    # CONTENT, GBA      -> mGBA
./bindDaemons.sh context            # CONTEXT, GBA
./bindDaemons.sh --classic          # CONTENT, Game Boy -> SameBoy
./bindDaemons.sh context --classic  # CONTEXT, Game Boy
./bindDaemons.sh --debug            # GBA testing build (ours)
./bindDaemons.sh --classic --debug  # Game Boy testing build (upstream's)
```

The `make` shim still forwards into `engine/` only — it is the classic build:

```sh
make content        # -> engine/daemonsContent.gbc
make context        # -> engine/daemonsContext.gbc
make verify-sprites # prove the ROMs contain the art in gfx/
make vanilla-check  # prove the classic toolchain against pristine upstream
```

For the GBA build, `make -C engineGba firered` (or `leafgreen`, or
`firered_debug`). The ROMs are named for our editions, not retail's: `daemonsContent.gba` and `daemonsContext.gba`, with `_debug` for the testing builds — the Makefile maps `firered` to CONTENT and `leafgreen` to CONTEXT, and `.elf`, `.map`, `.sym` and mGBA's `.sav` follow the same name. **`shasum -c firered.sha1` now fails by design** — the ROM
carries our content. It proves the *toolchain* on a pristine `pret/pokefirered`
checkout, and it did still pass after the debug scaffolding went in, which was
the point at the time. It is not a regression check for this fork.

**pokefirered ships no debug build**, unlike pokeemerald, so `firered_debug`
is ours: `DAEMONS_DEBUG=1` suffixes `BUILD_NAME`, so it gets its own ROM file
and therefore its own save. **A new debug game starts as a normal one does** (T-394, the user 2026-10-08: "debug
mode starts with lots of things so you can't test some things"). **DEBUG → GAME EVENTS** hands the kit out a piece
at a time, in story order, each row + held or · not and A giving or taking it: EVERYTHING (the old kit -- six daemons
picked for their **abilities**, one of each **kind** of item, all eight badges, 999999, the opening already over), the
ROSTER, EVERY DAEMON (INDEX and PORT), the STOCK, the OPENING, then shoes, INDEX, OPUS, MARKS (a page, each leader),
the NOTEBOOK (empty, or EVERY PAGE), the school, the ticket, the FIR IN ITS KEY, EVERY GROVE FOUND (T-395), the DRIVERS (a page), TEA and BRAZEN's gates, REVEAL,
the RESOLVER, the INTERRUPT, every GOTO point, the GUIDE, the GLOBAL INDEX and the UNDERSTANDINGS (a page, each with
what it needs, and LET INSIGHTS ARRIVE AGAIN). `src/daemons_debug_events.c`; the kit's pieces are in `new_game.c`.
Hold B to walk through grass. Its DEBUG
menu's JUMP page reaches the RECORD, THE MARGINS, the DIPLOMA, DOLDRUM CAVE (with or without the understanding), ARTSAI's station, CRYSTAL home after the payload (the INDEX's page), and on its MORE page the GATEKEEPER with his TOKEN, the singing FIR on the empty pier and the WITNESSES' reward with every understanding held, and THE NEXUS (T-395: the fir in its key, every grove found or none), without playing to them; its main page's WATCH forces dawn, day, dusk or night and relights the map at once (T-268), and SOUND plays any song or sound effect. It began as
scaffolding for the §9.3 spike and has grown into the field test's way of reaching things without playing to them.

**Never filter a build for `error:`.** agbcc prints its diagnostics as
`warning:` lines and then fails with a bare `Error 1`, so `make … | grep -i
"error:"` reports a clean build while the ROM silently keeps the previous
binary. This has now caused two bugs in this project — the Route 1 music on the
Game Boy side and a stale debug ROM here. **Check the exit code**:

```sh
make -C engineGba firered_debug -j8 >/dev/null 2>&1; echo "exit=$?"
```

`bindDaemons.sh` gets this right already: it runs under `set -euo pipefail`, so
a failed build aborts the script rather than launching a stale ROM.

**GBA toolchain.** `arm-none-eabi-gcc` from Homebrew (no sudo), plus `agbcc`
built from source into `engineGba/tools/agbcc`. Homebrew's ARM gcc ships no
libc, so `MODERN=1` fails on `string.h`; agbcc brings its own headers and is
the path that works here.

`red` and `blue` still work in `engine/` as aliases. The `_RED`/`_BLUE`
assembler defines are **unchanged** — renaming those touches 47 asm files and
is deferred. Only the output names, make targets and cart titles moved.

**Before diagnosing any build break:** `make vanilla-check` from the repo root.
It builds pristine `upstream/master` in a throwaway git worktree and checks the
hashes, without touching your branch. If vanilla matches, the toolchain is fine
and the break is ours.

Do **not** use `git stash` for this. Our changes are committed, so there is
nothing to stash and you would simply rebuild your own ROM and watch the
checksums "fail" correctly.

## Showing the user what changed

**Every push sends the user picture sheets of what changed** (the user, 2026-10-01: "I always get screenshots like
this, they are super helpful"): daemons with `python3 tools/reviewsheet.py daemons OUT.png NAME ...`, maps with
`python3 tools/reviewsheet.py map OUT.png MAPNAME [x0 y0 w h]`, and changed words beside their drafts. Both read what
the ROM is built from, so build first. Send them with SendUserFile and embed them on the field-test page. Theatre
screenshots go on top when the screen-takeover card is approved -- never instead: it goes unanswered while the user
is away, and the sheets do not wait on it.

**Every picture sent is also filed in `qa/screenshots/`** (the user, 2026-10-02), with the caption it was sent with,
so the repository shows what the build looked like: `python3 tools/qashot.py --ticket T-297 --name "what it shows" --caption "..." FILE...` (files are named `1Oct2026 - T297 - what it shows - 3.png`).
**A picture showing a NOTEBOOK page, anything from `docs/private/`, or any of the four things below goes in with
`--private`** (gitignored) -- *when in doubt, private*; `qa/README.md` has the rule. Commit the public ones with the push.

## Documents: the wiki, and the shelf

**Every session keeps its project's documents** (the user, 2026-12-08), the ones already written as well as the new:

1. **Git holds every document.** Commit each `.md` where its project's layout puts it, and look at whether that folder
   structure is still good. What is private stays in `docs/private/`, which goes nowhere else.
2. **The wiki holds what a reader needs, well arranged.** When you add or change a document people would look up, bring
   its project's `wiki/` with it (the page, `Home` and `_Sidebar`), in the same push, and publish with `wiki/publish.sh`
   from HEAD. Pull first, commit by path, and change only the pages your work touches: other sessions edit them too.
   Plans, specs, tickets and working notes would clutter a wiki: they stay out of it.
3. **The shelf holds every public one.** `ROVER_DATA/DOCUMENTS` has a folder for each project. Don't save to it by hand:
   once your documents are pushed and roverbyteseer has pulled, `python3 tools/docshelf.py --write` there (`ssh
   roverbyte@roverbyteseer` from the laptop; off the tailnet, the next session on roverbyteseer does it). **Nothing private goes
   on it**: the drive lets guests in at home. A new public repo gets a row in its `PROJECTS`.

## The push routine

*"Keep going"* means: take the next decided TODO work and release each batch this way. **Nothing here is optional.**
`tools/push.py` runs it as a plan (T-640, `tools/push_plan.json`): `start --lane L [--release]`, `run` (it stops at a
failure, at a step by hand, and before anything that goes out to the world), `done STEP`, `status`. The files changed
since the last push decide its checks (T-641: `push.py risk`); a release runs all of them. Where no save file was touched,
the Tiiny reads the engine's commit titles and may add the save's checks, never remove one (T-645, `tools/noul.py`).

1. **Build all four ROMs and check each exit code** (`firered`, `leafgreen`, `firered_debug`, `leafgreen_debug`).
2. **Run the checks** -- `check_lexicon.py`, `check_reach.py`, `check_agent_vocab.py`, `companion_export.py --check`
   (the companion holds the words the game is built from, T-373), `releasedocs.py --audio-gate` (every book has its
   own voice -- a new book gets one chosen with the user from samples, T-543 -- and, on a major or minor release only,
   a current recording, T-544), `check_secrets.py` (no tracked file states any of the four secrets; its patterns are
   in docs/private/, T-555) and `check_todo.py` (ticket ids unique, no gaps, reservations honoured, T-558) -- both added
   by the user, 2026-11-14 -- and `check_statuses.py` (the tracker's statuses are FRM/statuses.json's, T-757), then `check_generators.py` on a quiet tree (edit neither repo while it runs).
3. **Commit per ticket** in both repos -- engine first -- and push; then **close the ticket in PRAXIS with those
   commits** (`tickets.py close T-n --lane L --commit engineGba@sha --commit DAEMONS@sha`) and commit the mirror
   (`tickets.py mirror --from-redmine --write`, then `git commit -- docs/TODO.md`).
4. **Release**: `check_fresh_clone.py`, then `romrelease.py --write` (after the builds it runs `node tools/smoketest.mjs`,
   T-643: both editions boot, start a game, save and reload it, or nothing is filed), commit "ROM release vX: ...", push, then
   `ghrelease.py --write`. Then
   `cleanup.py --drift --ticket` opens what could now be tidied as one ticket (T-644).
5. **Bring the docs current from WHAT'S NEW** (T-544; "Releasing ROMs" below): `python3 tools/releasedocs.py --online`.
   Fix every STALE line it prints, judge every CANDIDATE (write it, or add a TODO row), commit by path, push, and
   publish each wiki that changed. **A player-facing feature is written into its books** (the user, 2026-12-04;
   T-756): what a player meets goes in the manual and every book it belongs in; a CANDIDATE you do not write becomes a
   ticket for the **docs** lane, which keeps the books current -- never just judged no. On a minor or major release, report its book-audio plan to the user, then run it.
6. **Show it**: review sheets sent with SendUserFile and filed with `qashot.py` (above); a new `<li id="q-pushN">` at
   the top of `<ol class="asks">` on the private field-test page and its `<p class="build">` bumped -- read the live
   page first and build from the saved copy (its memory note has the details).
7. **Rewrite `docs/private/HANDOFF.md`**, and if the session folded since the last push, keep the fold and dream it (above).

**Standing rules a session has to be told**: never touch the user's own save (`engineGba/daemonsContent.sav`) --
test on a copy in the scratchpad; mark every new in-game word DRAFT; a message box line is at most 208px; draw
sprites at `--size 512x512`; never run the paid AI playtester (a local one on the Tiiny may run without asking, the user 2026-10-31); never decide what a ticket reserves for the user;
the user's personal story stays in `docs/private/` and reaches the game only as fable -- no real names, company,
medical detail or emails; DAEMONS is said **DAY-mons** -- never write the frightening word it is taken for in
anything a reader sees, and every line handed to a voice is respelled daymon(s) first (the companion's `sayable()`,
the companion's `seer/n8n/make_workflows.py` `SAYABLE`, `tools/bookaudio.py`; its app/AGENTS.md lists every speech path).

## Releasing ROMs

`tools/romrelease.py --write` builds all four ROMs and files them in **`ROM RELEASE/`** at the repo root. **Its
notes and PDFs are committed; its ROMs are ignored by pattern and never are** — they run Nintendo's engine
(`ROM RELEASE/WHERES_THE_ROMS.md`). Commit what a release or a seal writes. A release is **`v<design bible>.<n>`** — v11.282.1,
v11.282.2 — so a ROM always says which design it was built against, and every release under one bible version
lives in that version's group, `v11.282.x/<release>/`: the two ROMs, `DEBUG/` with the two testing builds, and
`RELEASE_NOTES.md` (each ROM's SHA-1 and the commits since the release before). **The first release after the
bible moves on seals the old group**: its last ROMs flattened into the group folder, the rest deleted, every note
set as one `ReleaseNotes_v11.281.x.pdf`. It refuses a dirty tree. Without `--write` it reports what it would do.
**Each release also gets `PATCHES/`**: four BPS patches (`tools/bps.py`), CONTENT for FireRed 1.0 and Rev 1 and
CONTEXT for LeafGreen 1.0 and Rev 1, made against pret's own byte-identical builds of retail, cached in
`~/.cache/daemons` and checked by hash. They are gitignored for size and are what gets published. A patch made by
this encoder was checked independently: mGBA applied it to a retail Rev 1 ROM and booted DAEMONS.
**Every release brings the documentation current, read from WHAT'S NEW** (T-544; the user, 2026-11-11: "during
releases we look back between now and the previous what's new -- and with that context, ensure git readme's, wiki's,
manuals, docs, etc automatically get updated and rebuilt"). After the release is filed, `python3 tools/releasedocs.py
--online` lists what came since the release before it (the engine's and this repo's commits, grouped by ticket and
titled from TODO) and checks every public surface against it: the five READMEs and five wikis (each `wiki/` folder,
published with its `wiki/publish.sh` -- from HEAD when another session has wiki edits open), the manuals' sources and
PDFs (`tools/manual.py --book X --write`), the design bible's PDF, and the companion's SET UP pages (C-339).
**STALE** is mechanical and always fixed in the same push: a "newest release" line naming an older release, a manual
whose sources moved after it was printed, a wiki not published, a SET UP whose page does not name it. **CANDIDATE**
is a judgement: an item routed by the files it touched to a page that does not name it -- write it, or open a ticket
for the docs lane (T-756); most tickets need no public word, but anything a player meets in the game does. *Nothing in docs/private/, none of the four things above, nothing personal.*
**Major, minor, patch**: a release is v<bible>.<n>; it is **major** when the bible's first number moved since the last
release, **minor** when its second did (the first release of a new group, the one that seals), and a **patch**
otherwise. The companion's TestFlight builds are patches; only its app.json version's first two numbers make one
minor. **Book audio is regenerated on a major or minor release only, never on a build or a fix**, and only for the
books whose words changed since their recording (`--audio-gate` fails a minor release with any behind and prints
exactly which; on a patch it names them and defers). Recordings are long and run on the Tiiny or roverbyteseer:
**report the plan to the user before running any.** The companion's half of this is in its `app/AGENTS.md`.

**Before a release anyone else will download, run `python3 tools/check_fresh_clone.py`**: it clones the engine
from GitHub, builds both editions and compares them byte for byte with this machine's (about five minutes). A
mismatch means the build needs something that is not in git. First run 2026-09-24: identical.

## Invariants — do not violate without an explicit decision

1. **Never say the thesis.** Craft rule 1 governs everything *inside* the game —
   dialogue, signs, Index entries. It does not govern these docs or blog posts.
2. **Name the process, not the pathology** (craft rule 3). Especially in 4.10.
3. **The type chart is byte-identical across both editions.** It is the argument;
   an argument that changes by cartridge is not one. See 8.4.
4. **Never paste `patches/type_constants.asm` or `type_names.asm` wholesale.**
   They are design documents, not drop-ins — master's structure is different and
   pasting either breaks the build. See 9.1.
5. **Colour must carry the argument, never decorate it.** That is the live rule
   (9.4): a daemon is coloured by its *type*, the Clears by *family*. **8.6's
   "colour appears once, at the Review Board" is OPEN, not settled** — grey was
   the medium on a DMG and would be a visible filter on GBA, and the build has
   character sprites in colour. Read 8.6's *Open, deliberately* before acting on
   either reading. Do not start a greyscale pass without an explicit decision.
6. **Renaming type constants is optional and expensive.** Only the *strings* in
   `data/types/names.asm` affect what the player reads. `ROCK` collides with
   `ROCK_SLIDE`, `FIRE` with `FIRE_BLAST`, `BUG` with the Bug Catcher class.

## Never put these in public writing

The game asks the player to work them out. A reader who knows them cannot un-know them.

- The Five Witnesses lock and its number
- Ty Clear's parentage
- The Corpus lobby engraving
- The order of the Quicksilver sequence (4.10) — the dating scheme exists so the
  player reconstructs it

**They live in `docs/private/`, which is gitignored** (2026-09-27): `SECRETS.md` holds the four, and
`vision-unredacted.md` the whole bible as it stood. The public `vision.md` reads `[private: SECRETS §n]` where each
stood. **Write new detail about any of the four there, never in a tracked file.** The folder is in no repository, so
it needs backing up. **`python3 tools/check_secrets.py` greps every tracked file for them** (T-555, after three of the
four were found readable again six weeks after the redaction): its patterns are `docs/private/secrets_patterns.txt`,
one regular expression a line under `## SECRETS §n` headings, written on the author's machine and never committed;
where the folder is absent the check passes quietly, so it proves nothing from a fresh clone or a cloud session.

## When you change the design

1. Edit `docs/vision.md` and bump the version line at the top
2. Add a `docs/CHANGELOG.md` entry
3. `./docs/build-pdf.sh <version>` and delete the superseded PDF
4. Update `docs/README.md`'s current-version row

## Scope discipline

Section 8 exists because *"the graveyard of ROM hacks is full of projects that
designed 151 creatures and shipped zero towns."* The vertical slice comes before
the bestiary. If a conversation has produced three design revisions and no build,
say so.
