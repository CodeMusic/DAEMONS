# EUDAIMONIA brief and handoff

Handoff written 2026-12-17 by a cloud session, for a local session on roverbyteseer or the laptop. Repos: CodeMusic/DAEMONS, CodeMusic/daemons-eudaimonia, CodeMusic/daemons-praxis, CodeMusic/daemons-companion, CodeMusic/daemons-server. The cloud session could not reach Redmine, the live site or the tailnet, so everything it built was tested on fakes and scratch copies only.

## 1. The vision, in plain terms

An automated company that is fully configurable, runs on the FRM, and is staffed by daemons with one person (the user) deciding.

**The chain:** MANIFOLD (the company) > BAND (a division) > FIELD (a long-standing team inside one band) > LANE (a daemon and its work harness; shown as "DAEMON (lane)") > the daemon itself.

**What each named thing is:**

| Name | What it is | Where it lives |
|---|---|---|
| **EUDAIMONIA** | The company's site: the dashboard, THE COMPANY (the org), HR, the ceremonies, the d-Suite, COMMS | daemons-eudaimonia |
| **PRAXIS** | The ticketing system the company uses to log, action and complete work. Its engine is an append-only event log with ARETE (points) on top | daemons-praxis (engine); mirrored from Redmine until the cut-over, E-11 |
| **MANIFOLD** | The company itself, made of bands | the org kept by EUDAIMONIA |
| **d-Suite** | What the workers use: documents, sheets, decks, a drive, a calendar, the workspace. Daemons have accounts and share across the company | daemons-eudaimonia: `src/docs.ts`, `sheets.ts`, `decks.ts`, `drive.ts`, `calendar.ts`, `workspace.ts` |
| **COMMS** | FIELDS (team talk) and D-MAIL (letters), inside EUDAIMONIA; there is also a separate iOS app | daemons-eudaimonia `src/fields.ts`, `fields/` |
| **THE METRONOME** | What wakes a lane to work a ticket, with no model deciding | DAEMONS `tools/metronome.py` |
| **DAEMONS Server** | Makes a computer a host: lends work, thinking and storage to the household | daemons-server |

**How work is meant to flow:** the user gives a spec to the Product band, which turns it into tickets. A ticket is assigned to a band. That band's Navigator gives it to a Field. The Field's Resolution Conductor gives it to a lane. The lane's daemon works it, with its harness.

**How the company breathes (FRM):** cycles, two Forward then one Horizon, make a Revolution. A demo follows each cycle and is recorded. Within a Field, 1:1s run between its engineers (the employed daemons) and their Conductor, and between Conductors and Navigators. PARALLAX meetings run across bands when needed, never as a reporting line.

## 2. WHAT CHANGED (merged on 2026-12-17)

1. **THE ORG** is built: MANIFOLD > band > Field > lane, on THE COMPANY page. Bands and Fields can be added, renamed, described and removed. A lane can be moved between Fields, described, given its daemon and linked to its session page. Source: daemons-eudaimonia PR 78, `src/company.ts`, `web/company.js`.
2. It starts with three bands: Engineering (holding the three existing Fields), and empty Design and Product. Existing Field names carry over. Nothing was moved; `art` is still in Worlds.
3. **THE ROUTE** is built: a ticket is sent to a band, then a Field, then a lane, with what waits at each place listed on THE ORG. Source: daemons-eudaimonia PR 78, `src/routing.ts`, `GET/POST /api/routing`.
4. The route records where a ticket was **sent**. It does not write to Redmine. A ticket Redmine already assigns to a lane counts as that lane's.
5. **The lane tools read the route.** `tickets.py mine` says what was sent to a lane; `tickets.py take --lane L` makes those tickets the lane's own in Redmine; `tickets.py route T-n --lane L --to <lane>` is a Conductor's command. The metronome takes for every lane before it decides whom to wake. Source: DAEMONS PR 110, `tools/tickets.py`, `tools/metronome.py`, `tools/test_route.py`.
6. Presence accepts a session link with a heartbeat (`POST /api/presence/<lane> {session, beat, url?}`), and an admin can paste one per lane. The hook does not send one yet.
7. A design map from 2026-12-01 is in DAEMONS `docs/plans/2026-12-01-the-whole.md`, with `docs/plans/file_tickets_the_whole.py` holding fifteen tickets that were never filed.

## 3. DECISIONS

| | Decision | State |
|---|---|---|
| D1 | One core: EUDAIMONIA on PRAXIS. Redmine stays until the cut-over (E-11), n8n is called through an adapter | agreed, the user, 2026-11-29 |
| D2 | The house's agent is a Hermes plugin on a fork pinned at upstream's tag | agreed, the user, 2026-12-01 |
| D3 | The Tiiny: a host beside it that speaks for it, plus the hub's bridge on it as a custom MCP connector | agreed, the user, 2026-12-01 |
| D4 | Two daemon-headed functions may hold a Parallax, marked as its own thing, never counted as a person's | agreed, the user, 2026-12-01 |
| D5 | The chain is MANIFOLD > band > Field > lane, and a lane is a daemon plus its harness | agreed, the user, 2026-12-17 |
| D6 | The org is kept in the site's own file (`fields.json`, version 2), not in PRAXIS | proposed by the cloud session; the user has not ruled |
| D7 | Routing is a layer beside the org until the cut-over, then should become the ticket's own fields | proposed; the user has not ruled |
| D8 | May a daemon hold the CEO seat; whose 1:1 notes an admin reads | open, the user |
| D9 | The name for the all-hands meeting | open, the user |

## 4. How the metronome works, and how to set it up on a new machine

**What it does.** `tools/metronome.py` decides, with no model, which lane is due. A lane is due, in this order, for: an answer to a question it asked, a consult opened with it, a question or review put to it, its own ticket left In progress by a session that died, then a ticket Ready for Development in the current cycle. One ticket per wake, one wake per run.

**How it runs.** Two scheduled tasks in the Claude desktop app on roverbyteseer (`daemons-metronome-a` and `-b`), each every half hour, a quarter hour apart, follow `tools/metronome_task.md`. A run cannot start another session, so the run itself becomes the lane's session: it takes the lane's lock, makes its own worktree, and works the ticket.

**What stops it.** STOP (`~/.daemons/STOP` or `STOP-<lane>`), THE COMPANY's working days and hours (set on EUDAIMONIA; FERMATA lifts the clock only), the plan's usage caps, low disk space, and the throttle's BUSY flag.

**What it also starts,** on the first wake of a working day: each Field's SyncUp, the week's 1:1s, the day's Parallax, the RESONANCE numbers, and a finished cycle's liner notes.

**To set it up for someone new** (check each step against the repo; this list was read from the code, not run):

1. Clone DAEMONS and run `./setup.sh`.
2. Have a Redmine with a user and API key for each lane, kept in `~/.redmine.env` (never in a repo).
3. Run EUDAIMONIA (`eudaimonia/bindEudaimonia.sh`) so the tools can reach it; `EUDAIMONIA_URL` overrides the default of this machine's port 4741.
4. On EUDAIMONIA, set WORKING HOURS and the usage caps on THE COMPANY, and the metronome's choice in SETTINGS (desk, every, or manual).
5. Try it dry: `python3 tools/metronome.py due --usage-week 50` prints who would be woken and why, and changes nothing.
6. Create the two scheduled tasks in the Claude desktop app, each running `tools/metronome_task.md`.
7. To stop everything at once: create `~/.daemons/STOP`.

## 5. WHAT I NEED FROM YOU (the local session)

A. Pull `main` in daemons-eudaimonia and DAEMONS, restart the site, and confirm THE ORG appears on THE COMPANY with three bands and the existing Field names intact.
B. Send one real ticket from the company down to a lane on THE ORG, then run `python3 tools/tickets.py mine --lane <that lane>` and `take`. Confirm the ticket becomes that lane's in Redmine with its status unchanged. This is the first run against the real Redmine.
C. Run `python3 tools/metronome.py due --usage-week 50` (no `--take`) and confirm it still decides as before.
D. Find what "recent changes broke" in the automated company. The user reported this on 2026-12-17; the cloud session found all 604 site tests green before it changed anything, so the fault is somewhere the tests do not reach. Ask the user what they saw fail, then check the live logs.
E. Check the real tickets for anything the cloud session's work duplicates or contradicts, and say so. It could not see tickets filed after the nightly mirror.
F. File the tickets for what was built without one (the org, the route, the lane tools) and review `docs/plans/file_tickets_the_whole.py` against the real tracker before running it with `--write`; several of its fifteen may already exist.
G. Add a Field under Design and move `art` into it, once the user confirms the Field's name.

## 6. Still to build

1. **Product band intake:** a spec from the user becomes tickets. Not started.
2. **One Navigator per band.** The page marks it "Later"; the user is Navigator for every band today.
3. **Creating a working lane from the site:** today "PLAN A LANE" keeps only a name; the Redmine user and key are made by hand. Retiring a lane with a harness is also not built.
4. **The heartbeat sending its session link** (`tools/presence_beat.py`), so the link on each lane is automatic.
5. **The ceremonies, RESONANCE and each Field's own COMMONS** still know the first three Fields by name (`FIELDS` constants in `src/ceremonies.ts`, `src/resonance.ts`, `src/commons.ts`, `web/adhoc.js`). They should read the org.
6. **Routing after the cut-over** should be the ticket's own band and Field, not a side file.
7. From the 2026-12-01 map: DAEMONS Server filling THE MACHINES, the Tiiny host, the Hermes plugin, cycle length as a tenancy setting, the live demo.

## 7. Future roadmap

**Who works a lane (per lane, configurable).** Today every lane is worked by Claude, woken by the metronome. The roadmap is a setting on each lane for what does the work:

- Claude, through the metronome (today).
- The Tiiny, the house's own models.
- Any other configured provider.

This needs a PROVIDERS section in SETTINGS: a list of providers, each with its address, its model and its key (keys held on the server, never shown back), a test button, and a default for the site that a lane may override. E-37 already plans the site-wide part ("SETTINGS > MIND"); the per-lane choice of who works the lane is new. Build the provider list as data, not code.

**The all-hands meeting** (name open, D9). A motivating company presentation that every daemon and the user attend, showing how the MANIFOLD and its quests are progressing. The cloud session found no all-hands ceremony in `FRM/`; check whether RESONANCE or the liner notes already cover part of it before building.

**Also asked for and not yet built:** the org chart drawn from the seats, a required CEO seat with named seats linked to bands, and Parallax across bands on demand.

## 8. NOT VERIFIED

- Nothing in sections 2.1 to 2.6 has run on the live site or against the real Redmine.
- The setup steps in section 4 were read from code and `tools/metronome_task.md`, not performed.
- The cloud session read the dashboard code as of 2026-12-16 and DAEMONS `main` as of 2026-12-17. Work on other branches or uncommitted on a machine was invisible to it.
- "The d-Suite files listed" is from file names in `src/`; their behaviour was not read in depth.
- Whether an all-hands ceremony already exists under another name.

## 9. RULES

- The user decides; an agent proposes. Mark every new word DRAFT.
- No em dashes in anything the user sends.
- Claude opens pull requests; the user reviews and merges. Deploying merged work follows the project's standing go-ahead.
- No secrets, keys or personal data in repos, tickets, wikis or handoffs.
- Tickets are never deleted: close or supersede them.
- Work as a lane, in a worktree, never in the shared checkout. Read DAEMONS `CLAUDE.md` and `docs/private/HANDOFF.md` first; where this brief and they disagree, they win and you say so.
- DAEMONS is said DAY-mons; never write the word it is mistaken for.
- Do not touch: the user's own save, `docs/private/`, the four secrets, Redmine's data except through `tools/tickets.py`, and the live n8n without a rehearsal.
- Do not regenerate `docs/plans/2026-12-01-the-whole.md`; it is a dated record. This brief supersedes its "what is built" sections only.

## 10. How to start

Read this whole brief, then DAEMONS `CLAUDE.md` and the handoff. Reply first with what you would do and in what order, and what in this brief conflicts with the tickets you can see. Change nothing until the user confirms.
