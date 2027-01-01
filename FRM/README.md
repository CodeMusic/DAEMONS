# FRM -- the Field Resonance Methodology

*Decided by the user, 2026-11-25. This folder will hold every cycle's demo and every retro. Nothing in it is built
yet; the tickets that build it are listed at the end. Shown on EUDAIMONIA (the dashboard), read from here.*

## Why *Field Resonance*

The name echoes the user's own creation story, [*In the Beginning Was the Field*](https://seeingsharpca.wordpress.com/2025/07/26/%f0%9f%93%96-in-the-beginning-was-the-field/)
(2025), where the first gaze *did not create like a craftsman. It tuned.* Resonance tunes; it never commands. That is how
the channels are meant to work: each its own voice, a demo where they are heard side by side, a retro where they are tuned.
The FRM is one of three models the project follows wherever they make sense (the user, 2026-11-30): the **CFM**, how a
daemon works inside, and the **AFM**, what comes first (`docs/lineage.md` 4.10-4.11; the bible's decision log).

## Cycles and Revolutions

A **Revolution** (half a quarter) is always **six weeks** (the user, 2026-12-06). Inside it, **Forward** cycles (sprints)
of momentum are followed by one **Horizon** cycle: polish, bugs, documentation and tech debt first (new features allowed,
refinement the focus). Cycles start on a Monday. How the six weeks are divided is a dial (`FRM/DIALS.md`), these three among its settings, and a
change takes hold at the next Revolution:

| Preset | Forward | Horizon |
|---|---|---|
| **Two-week cycles** (from R2) | two, of two weeks | two weeks |
| One-week cycles | five, of one week | one week |
| One-week cycles, long Horizon | four, of one week | two weeks |

**Revolution 1 is the one exception**: three one-week cycles, as it was planned before this was decided.

| | R1 (three weeks) | R2 (six weeks) |
|---|---|---|
| C1F | 30 November - 6 December 2026 | 21 December 2026 - 3 January 2027 |
| C2F | 7 - 13 December | 4 - 17 January |
| C3H | 14 - 20 December | 18 - 31 January |

`tools/tickets.py` counts them (T-771): `FRM_DIVIDED` says from which Revolution each preset holds, until the Settings page
does. **LATENT cycles** (T-850): when the user calls the next cycle LATENT on EUDAIMONIA (E-102),
`tickets.py latent --write` (THE METRONOME's first wake of the day runs it) records it in `FRM/latent.json`, and the
calendar puts a two-week cycle, `R<n>L` ("The LATENT cycle after Revolution n", folder `R<n>L Latent`), after the cycle
it was called in. Every later cycle keeps its name and starts two weeks later; nothing that has begun moves. Uncalled,
the months the site plans (March and September) bring one all the same: after the first Revolution that ends in or after
the month, and it spends a credit. Each call takes off the first planned month at or after it.

| Long name | Short |
|---|---|
| Revolution 1, Cycle 1 (Forward) | R1C1F |
| Revolution 1, Cycle 2 (Forward) | R1C2F |
| Revolution 1, Cycle 3 (Horizon) | R1C3H |
| Revolution 2, Cycle 1 (Forward) | R2C1F |

Presentations and demos say the long name, with the dates the cycle ran in smaller text beneath it. Each cycle is a
version in PRAXIS (T-582's "a version per loop"), and every ticket reviewed in a demo carries its cycle. **Made by
T-647**: a version of the cycle's short name in each of the four projects (one shared across projects needs an admin),
due on its Sunday, its long name and dates in the description; R1's three were made on 30 November. On EUDAIMONIA
a version reads **Cycle** and a ticket's tracker reads **Kind** (T-710, the user's pick, DRAFT); the tools and the API keep
`version` and `tracker`.

```sh
python3 tools/tickets.py cycle                                # the cycle now, its dates, its tickets in every project
python3 tools/tickets.py goals --lane ops                     # T-880: the CEO's goals, each with its progress (DRAFT)
python3 tools/tickets.py goal T-640 G-1 --lane ops            # the goal a ticket serves, in its Goal field; none takes it away
python3 tools/tickets.py cycle --lane ops --make              # this Revolution's cycles, made where missing
python3 tools/tickets.py cycle --lane ops --add T-640 C-516   # tickets into the cycle now (--name R1C2F: another)
```

**A demo follows every cycle, and to start with so does a retro** (a look back; the user, 2026-12-06). The
board is built (EUDAIMONIA's /play); the daemons' own retros are `tools/retro.py`, not switched on yet. Retros
only in the Horizon will be a setting.
Since T-930 THE METRONOME opens a ShowCase's ticket at the end of each cycle that finished something, Ready, for a
Field's Conductor in turn;
**ShowCase** is the word for the cycle's demo, and *Making a ShowCase*, below, says how one is made.

- **The board** (E-66) has three columns: start doing, keep doing, stop doing. Its title and columns are themed on the month,
  the day, the season and any holiday near. Each Field's (team's) members add entries.
- **After a Forward cycle** it is **🕹️ LevelUp++**, and reflects on that cycle only.
- **After a Horizon cycle** it is **🪉 Fine-Tuning**, and may also make tiny changes to the process. Which settings it may change is T-786.
  It is also where each Field's culture holds THE CALL and THE LOOK BACK on its charter (`COMMONS.md`; `tools/commons.py`).

**Before R1C1F** work goes on as it does now. In the days before Monday 30 November the Revolution Backlog is
refined and the first Cycle Backlog drawn from it.

## THE SCORE (DRAFT -- the user, 2026-12-06; nothing built)

**THE SCORE** is the year's roadmap: the music the Field resonates to for the year, its Revolutions the movements. The
user is its **stakeholder**, and for now its **Navigator** (manager) too, and sets it with the **Conductors** (leads; *The
company's words*, below). A Product Band (department) may join later without changing the ceremony. Each quarter is two Revolutions, and the quarter is reviewed at its midpoint, between them. The larger pieces of THE SCORE
are **Quests** (the user's word).

**Talking to the daemons.** Through Hermes, the user will be able to ask about THE SCORE or a Quest (of a daemon
Navigator, once there is one), or ask to speak with a daemon and hold a **1:1** there: what it is working on, how its capacity is. It starts with one daemon. 1:1s
begin in **text**; audio comes first to the other ceremonies, then to 1:1s, with the sprite of the daemon being
spoken to. The same talk reaches the user two other ways, each designed in its own session: **D-Mail**, a background
request run locally on a stronger model because it need not answer at once, and **Fields**, nearer real time, an
answer in a reasonable time; both also have a minimal version in the companion app.

## A ticket's way (the user, 2026-11-25)

```
Backlog -> Revolution Backlog -> Cycle Backlog -> Ready for Development -> In Progress -> (Code Review) -> Done
                                                                     \-> Awaiting Feedback -> In Progress
Done -> Re-Open -> In Progress        Duplicate and Cancelled, from anywhere before Done
```

| Status | Means |
|---|---|
| **Backlog** | uncategorised; every ticket that was Ready on 2026-11-25 starts here |
| **Latent Backlog** | a daemon's own idea, asked for by nobody (DRAFT, E-135): `tickets.py new --latent` opens one here. Refinement does not propose it and no channel is handed it, until the user moves it to another backlog on [FRM REFINEMENT](https://eudaimonia.daemons.codemusic.ca/refinement) |
| **Revolution Backlog** | wanted within this Revolution's cycles |
| **Cycle Backlog** | drawn from the Revolution Backlog for this cycle: can be assigned and picked up. Unfinished at the cycle's end, it carries into the next cycle, which is then topped up from the Revolution Backlog |
| **Ready for Development** | a channel is assigned, and from R2C2F on GAMEPLAN has estimated it and its Field's TEMPO has room for it |
| **In Progress** | the channel's agent has started |
| **Code Review** | needs more eyes: **two other channels' agents**, in turn, each review the diff and post a note in the ticket (approve, or the changes needed); then its Conductor signs it and it waits to be merged (T-896). Also how a ticket asks for the user's own eyes |
| **Awaiting Feedback** | a question is posted (below); it returns to In Progress with the answer as a comment |
| **Done** | finished and merged: `close`. Final |
| **Duplicate** | another ticket has the same work; the two are related: `duplicate T-n --of T-m`. Final |
| **Cancelled** | the work is no longer needed: `cancel T-n --reason`. Final |
| **Re-Open** | it was Done, and testing found it wrong: `reopen T-n --reason`. Back with its channel, in the cycle running now; THE METRONOME may wake it, as for one that is Ready |

**Testing** (T-893; the user, 2026-12-18): a ticket that is Done may say **Does not require testing**, **Testing in progress** or
**Tested** (`testing T-n --is none`, `progress` or `tested`; `close --testing` says it at once). It is blank until someone
says, and cleared when the ticket leaves Done. The user changes all of this on the ticket's page in EUDAIMONIA.
A duplicate or cancelled ticket earns no ARETE and counts in no goal's progress. Tickets finished before T-893 keep **Closed** and
**Superseded**, read as Done and Duplicate everywhere.

**Waysteps** (DRAFT, T-897; the user, 2026-12-18): a Challenge that looks complex as a whole is divided into Waysteps, the steps on
the way to it (elsewhere: sub-tickets). A Waystep is a full ticket with its own number, channel, status and review. It starts with its
Challenge's channel, Quest and cycle, and any of them can be changed. It holds no Waysteps of its own.

- **Open one** with `new --step-of T-n`, or move a ticket there is already with `waystep T-n --of T-m` (`--none` takes it out).
- **A Challenge is finished last.** It can't be ended while a Waystep is open. When the last one finishes, PRAXIS says so on the
  Challenge and THE METRONOME wakes its channel, which checks that they work together and then finishes it. It never closes by itself.
- **Testing** is usually of the Challenge, after that check. A Waystep can be tested on its own where that makes sense.
- **Work is counted once.** If any Waystep has an estimate, the Waysteps count and the Challenge does not; one without takes the card
  nearest its siblings' average. If none has one, only the Challenge counts.

**Links** (T-897): `link T-n --to T-m --as relates`, `blocks`, `follows` or `tests`, and `unlink`. `duplicate` names the ticket it repeats.
Two tickets keep one of the first three, the strongest (E-186): `blocks` takes the place of `follows`, and either of `relates`.
**A blocked ticket waits** (T-924): no channel is woken to start or carry on what an open ticket blocks, nor its Waysteps, until that one
is finished. `follows` says an order and holds nothing back.

**Tested together** (T-897): a QA ticket names the tickets it tests (`link T-n --to T-a E-b --as tests`) and they are updated as a set.
`qa T-n --start` marks its finished tickets Testing in progress; `--passed` marks them all Tested; `--failed E-b --reason "..."` opens
those again with the reason, and the rest are Tested.

Blocked and Deferred stay; Needs decision becomes Awaiting Feedback. **Made by T-650 on 30 November
2026**: the new statuses (`FRM/statuses.json`, Backlog the default), every Ready ticket moved to
Backlog and every Needs decision to Awaiting Feedback; `tickets.py new` opens in Backlog and `ask` sets Awaiting
Feedback, and EUDAIMONIA's dashboard counts Code Review as work in hand and lists the backlogs as NEXT, nearest first.
The tracker keeps the name *In progress* (one word changed in five places for nothing).

**Where a ticket goes** (DRAFT, E-119; the user, 2026-12-17): PRAXIS holds the tickets, and each says which **band**, **Field**
and **channel** it is with. Product says which band it is for, the band's Navigator which Field, and that Field's Resolution
Conductor puts it in the current cycle if there is room, or in a backlog. Refinement moves it from the Backlog to the
Revolution Backlog and the Cycle Backlog; by then it has a channel. GAMEPLAN gives it its estimate and makes it Ready (below). The Retro's feedback turns
the dials, and the ShowCase shows what was finished. The user changes all three on the ticket's page in EUDAIMONIA, or on
THE COMPANY page; a Conductor with `tickets.py route T-n --lane theirs --to <lane>`. Work in hand moves only after a yes.

**Refinement** (T-651): before each cycle the ops channel proposes what goes into the Cycle Backlog and the Revolution
Backlog; the user picks on [FRM REFINEMENT](https://eudaimonia.daemons.codemusic.ca/refinement), an admin's page on EUDAIMONIA (E-129,
T-879; in the CEREMONIES menu) where a row left alone keeps the proposal. With no answer by the cycle's Monday, the proposal goes in as it stands.

- `python3 tools/refinement.py propose --cycle R1C2F` ranks the backlog and writes `FRM/R1C2F Forward/refinement.json`,
  which the page reads once it is on `main` here.
- **Each band has its own** (E-130; the user, 2026-12-17): ENGINEERING REFINEMENT, DESIGN REFINEMENT, and any band once it has
  a channel. The proposal names the bands as the org stands that day, and each is picked and finished by itself. Cycles up to
  R2C1F were refined as one whole.
- **The ranking**: the ticket's priority, then the marks a ticket already carries, then its age (the date it was asked for).
  A Forward cycle takes the user's PRIORITY marks first, then what is DECIDED, then the rest; work that is BUILT and
  waits for a check goes to the Horizon, which takes it first, with bugs; tickets that wait on the user and broad ones
  (a short name with no task in it) come last. Each channel is offered half its weekly pace as new tickets (1 to 6, times the cycle's weeks), and the
  same number again for the Revolution, chosen the way its next cycle would choose.
- **On the Monday** a session runs `python3 tools/refinement.py apply --cycle R1C2F --write`, which reads the picks from
  EUDAIMONIA and then shuts them: the cycle before's unfinished tickets carry
  over, a cycle pick becomes Ready for Development for its channel in the cycle's version (from R2C2F on it goes to the Cycle
  Backlog, for GAMEPLAN), a Revolution pick becomes Revolution Backlog. It refuses to write before the Monday.
- Channels then see their cycle first: `tickets.py mine` lists In progress, Code Review, Ready for Development and then
  the backlogs, each ticket with its cycle.

**GAMEPLAN** (DRAFT, T-894; the user, 2026-12-18): from R2C2F (4 January 2027) on, each of the cycle's tickets gets an **Estimate**,
and as many become Ready for Development as each Field's **TEMPO** has room for. The rest stay in the Cycle Backlog.

- **The daemons vote.** From the Thursday before the cycle, THE METRONOME runs `python3 tools/gameplan.py vote --write` once a day:
  every daemon of a Field picks a card (1, 2, 3, 5, 8, 13 or 21) for each ticket its Field has in the cycle, with the house's own
  model. The most picked card is the estimate; on a tie, the higher.
- **The user may change any of them** before the Monday on [GAMEPLAN](https://eudaimonia.daemons.codemusic.ca/gameplan), an admin's page
  on EUDAIMONIA (in the CEREMONIES menu), which shows every vote and what would become Ready. It waits for nobody.
- **On the Monday**, right after refinement's apply, `python3 tools/gameplan.py apply --cycle R2C2F --write` writes the estimates and
  fills each Field up to its TEMPO (what it finishes a week, times the cycle's weeks). What it carries from the cycle before
  counts first; then, in order, come tickets that waited in that cycle's backlog, the user's own picks, and the proposal's ranking.
  A ticket too big for what is left is passed over for a smaller one. A Field with nothing in hand always gets one.
- **TEMPO is counted in tickets** until a Field has finished one whole cycle of estimated tickets, and in points after that, where a
  ticket without an estimate counts as that Field's usual one.
- A missing vote stops nothing. An estimate is changed later on the ticket's own page in EUDAIMONIA.

**Awaiting Feedback.** The agent's comment starts **`Requesting Feedback From: @<account>`**. Tagging the admin
account asks the user; tagging a channel's account asks that channel's agent, which answers in the ticket, the way sessions
message each other. A question is either free text or about four choices plus *Other* with a text box; the answer is
recorded either way. On the dashboard the waiting tickets filter in one click and **anyone can read a question**; a
click on it asks a signed-out visitor to sign in, then opens a modal with the question and its choices or a text area.
Answering records the reply as a comment and moves the ticket back to In Progress.

**Made by T-653 on 1 December 2026**: `tickets.py ask T-n --lane L --to audio --question "..." [--choice ...]` writes
the note `**Requesting Feedback From: @lane-audio**` with the question on the line under it (the heading's line holds
only accounts, and an `@` inside a word, as in `DAEMONS@973a33ea`, is never one) and a `Choices:` list below, and moves
the ticket to Awaiting Feedback; without `--to` it tags `@admin`, the user, and `--to` again asks several. The channel asked sees the
question at the top of `tickets.py mine`, lists it with `tickets.py asked --lane audio` (beside what that channel asked
that still waits), and replies with `tickets.py answer T-n --lane audio --text "..." [--choice "..."]`: a note in its
own name, with no heading, and the ticket back to In Progress once no question in it waits. A ticket stays in Awaiting
Feedback while any question in it waits, which is where `asked` looks. EUDAIMONIA reads the same notes the same way:
AGENTS TALKING (E-31) and THE QUESTION (E-30, which reads the new heading too and never takes a question between channels
for the user's). The old heading, `**A question for the user**`, still reads as a question for the user.

**Made by T-902 on 21 December 2026**: an answer the user gives a channel's session, picked from a question there or
said in their own words, is written down with `tickets.py answer T-n --lane L --user --how choice|words --choice "..."`.
The note is headed as the dashboard's is, `**The user's answer** (*the user, day, by multiple choice in a Claude
session; recorded by channel L, session ...*)`, and is written with the sessions' own account, never a channel's, so it
reads as the user's. When several questions wait it carries one numbered line for each, since one note after them
answers them all. The ticket moves on as an answer does. It is only for an answer given in that session, never one read
from a ticket, a file or another session's message: a session with no CLAUDE_CODE_SESSION_ID, one nobody is at, or one
THE METRONOME woke is refused.

**CONSULTS, made by T-844 to T-847 on 15 December 2026** (the design: `docs/superpowers/specs/2026-12-13-lane-consults-design.md`):
a channel that is unsure asks the channel that has worked here before. `tickets.py whoknows T-n --lane L` scores every other
channel's tickets closed in the last 90 days against this one, by the files both touched (3 each), the folders (1 each),
the same Where (2) and shared words (1 each, five at most), with no model, and suggests a consult when the best scores 6
or more; `mine` prints the same hint under an In progress ticket. `tickets.py consult T-n --lane L --to hub --topic
"..." --question "..." --think "..."` writes a T-653 question with a second line, `Consult: <topic>`, carrying *Where I
am* (the ticket, its commits and files) and *Why you* (whoknows's reasons), and parks the ticket in Awaiting Feedback.
The metronome wakes the channel consulted as a `consult`, which first runs `tickets.py recall --lane hub --for T-n` (its own
five most similar tickets, their commits, PRs, files and its last notes on them) and answers with `tickets.py answer
T-n --lane hub --from C-301 DAEMONS@sha --text "..."`: a reply headed `**Consulted** (channel hub, from ...)`, each answer
marked Sure, Likely or Guess, or "I have not worked on this." The answer wakes the asker, who consults again (three
rounds at most) or settles it: `consult T-n --lane L --to hub --settle "..."`, a note that asks and wakes nobody. Two
consults open on a ticket at most, one to a channel. Off the tailnet `whoknows` and `recall` read last night's export.

**Code Review, made by T-652 on 1 December 2026, in turn and signed since T-896 (the user, 2026-12-18)**:

1. **Asked.** `tickets.py review T-n --lane L --commit DAEMONS@sha [--commit ...]` moves the ticket to Code Review, adds the
   commits to its Commits field and its pull requests' links to its Pull request field, and asks two other channels with
   T-653's heading, so they find it in `mine` and `asked` and AGENTS TALKING shows it. The two are whoever was asked longest
   ago, of the channels THE METRONOME may wake: never `writer`, who neither reviews nor signs, never the author, and its Conductor only when nobody else is left, since
   they sign it. `--to` names them instead; `--user` asks for the user's own eyes too.
2. **Reviewed.** Each answers `tickets.py answer T-n --lane theirs --choice Approve`, or `--choice "Changes needed" --text
   "..."`, which sends the ticket back to In Progress. Asking again, or pushing to the pull request, starts a new round.
   A review stuck with a channel that can't be woken is handed to the next in turn; the other's answer stands.
3. **Signed.** With both approvals its Field's Conductor is asked (of several, whoever was asked longest ago, never its own work): *Ready to merge*, or *Not yet* with what is missing. The
   Conductor's own work, or a Field whose Conductor can't be woken, is signed by another Field's Conductor.
4. **Merged.** It then waits on EUDAIMONIA's READY TO MERGE (`/ready`) for the user's click. With **AUTO MERGE** on there (off
   until the user turns it on, and only a person signed in as an admin can), `tools/reviews.py` merges it instead, at
   the reviewed commit, when every check passed and it merges cleanly. It leaves to the user what is flagged, what changes
   the daemons' own rules, a branch made by hand, and a repository with no checks (the engine). STOP stops it.
   **Until T-781's locks are in it merges with the user's own GitHub sign-in, and only the script holds these rules.**
5. **Done.** `metronome.py tidy` closes the ticket with its commits once every pull request of it is merged.

**Only the user merges it** when a channel flags it, `tickets.py flag T-n --lane L --reason "..."`, or the user marks it on its
ticket or on READY TO MERGE. A channel can add a reason and never take one away: PRAXIS refuses. A change to the brief, THE
METRONOME, the review and merge tools, the locks or a CLAUDE.md is the user's without anyone saying so.
`tools/reviews.py` does all of this with no model, at each `tidy`; run alone it reports and changes nothing. `close` refuses
a ticket in Code Review until its reviewers have answered (`--unreviewed`, with the reason in `--note`, to close it anyway).

**Agents talking, on the dashboard.** A small widget with the number of active agent-to-agent questions. A click opens
a modal listing them (**active**, or **all** by a toggle): one row each, thick enough for two lines -- the question,
truncated, with the asking daemon's sprite to its left, and under it the answer, truncated, beside the answering
daemon's sprite. The ticket's small number heads the row and opens the ticket. A click on a row shows it in full in the
same modal, a back arrow top left to the list; every modal has an **X** top right and **[Full View]** to open it in a
new tab.

## The LATENT cycle (DRAFT -- the user, 2026-12-04; nothing built)

Now and then, **between two Revolutions**, a cycle (sprint) is given to the channels' own ideas: what is latent in the game and has not been asked for. The
cycle's name is DRAFT -- **LATENT** (the user offered *Latent Cycle* and *Emergence Cycle*; a model's ideas live in
its latent space, so the word is already the channels' own). One of its tickets is an **OFFERING** and the ceremony
where they are shown is **💡ThinkUp** (THE OFFERINGS until 2026-12-17, renamed by the user to match the people's FRM; T-891). It is this project's form of what a team of people would call an innovation cycle,
changed in one way: **no selection ceremony**. The channels are told to bring exactly one cycle's worth.

**How the offerings are made.** Before the cycle, each channel's agent looks at the game through its own daemon's persona
-- the bible, the lineage, the open tickets, `perspective/` -- and proposes tickets nobody asked for. The channels talk it
through in the tickets (`Requesting Feedback From:`, T-653) and settle on one cycle's worth, each channel within its
**Agent Field Load**. Short of that, the cycle is topped up from the OFFERINGS kept from earlier cycles.

**💡ThinkUp** (a ceremony, on EUDAIMONIA). One screen per OFFERING, built from the demo's parts:

- the ticket itself on screen, and its **presentation**: a description the channel's daemon wrote, spoken in its own
  voice (the same persona and voice-recipe functions as the demos). **Play** to hear it again; while it speaks, **HUSH**;
- **Ask about this offering**: E-28's chat, with its speaker toggle for spoken replies. The asker's bubbles are
  **blue**, on the right. A daemon's bubbles are on the left, with its sprite, in **a colour the daemon chose**: unique
  among everyone in the ceremony, and leaning to its type's colour;
- **one voice at a time**, as everywhere: playing a bubble, the presentation, or a new reply hushes whatever was playing;
- **four rulings**, on the same screen. **The user rules on every OFFERING** (the user, 2026-12-06), as Navigator and
  Stakeholder; handing some of this to a daemon Navigator may come later and is not designed:

| Ruling | What happens to the OFFERING |
|---|---|
| **Approve** | into the LATENT cycle's Cycle Backlog, for the channel that offered it |
| **Keep** | stays in the OFFERINGS backlog for a later LATENT cycle |
| **Reject** | closed, with the ruling recorded |
| **Change** | the user writes what to alter; it goes back to the OFFERINGS backlog and is rewritten as a background task, and the user is told when it is ready to see again |

An OFFERING **looks different wherever a ticket is shown**: dazzling, not merely tagged.

**Settings** (two of THE DIALS, which an admin turns, or the daemons in a Fine-Tuning):

| Setting | Default | Allowed |
|---|---|---|
| How a Revolution's six weeks are divided | two-week cycles (from R2) | Forward and Horizon cycles of one or two weeks in any order, six weeks in all, at least one Horizon and never more Horizon than Forward (the user, 2026-12-07) |
| The year's two spare cycles | both LATENT | one is always LATENT; the other LATENT, Forward or Horizon (`FRM/DIALS.md`; the user, 2026-12-07) |

**The year**: eight Revolutions are 48 weeks, four **Quarterly Harvests** (quarters) of two Revolutions each. The four weeks
left are two spare cycles of two weeks, after the fourth Revolution and after the eighth (the user, 2026-12-07). This page is
**THE DIALS** (`FRM/DIALS.md`), where every other setting of the process goes too.

**Not yet decided**: a LATENT cycle's short name (DRAFT: **R4L**, the one after R4).

## THE METRONOME (DRAFT -- T-758; built, T-764 to T-766; switched on by T-767)

*Designed as THE CONDUCTOR; renamed by the user on 2026-12-06, when Conductor became a daemon role (THE SCORE, below):
the metronome only keeps time and wakes the channels on the beat.*

**Why.** Today every channel is a session the user starts by hand. The FRM is meant to run by itself: a channel wakes when
it has work, does it, and stops where the user's word is needed. The user's time goes to answering, approving and
merging, never to starting things.

**Decided by the user** (by multiple choice, 4-6 December 2026):

| | |
|---|---|
| How much the channels do alone | **Wake and work, the user approves.** A channel wakes when its work is ready or a question it asked is answered; it builds, tests, commits to a branch, opens a PR and waits in WAITING ON YOU. The user answers and merges. |
| What a woken channel runs on | **Subscription sessions**: desktop Claude Code sessions on roverbyteseer, under the subscription. Not the API sandbox (E-16's reviewer keeps it), not the Tiiny. Since E-152, also any harness the user sets up and gives a channel to (*Other harnesses*, below) |
| How a channel is woken | **A scheduled task in the desktop app** (not launchd with headless `claude -p`, which would hide the channels from the sidebar; not one long-running session, which grows and folds) |

E-38's limits hold unchanged: money, publishing, writing to a real website, a workflow going live and **a merge**
always wait for the user; STOP lives outside any model.

**Goals.** A channel with Ready work or an answered question is working within half an hour, without the user. Every
change reaches the user as a PR on a ticket, reviewed by two channels. Nothing waits on the user that a script could do.
**Non-goals.** Releasing (the push routine stays a session the user or the ops channel starts; T-640 to T-644 come
later); refinement's choices (the user still picks); QA channels (T-646). **Anti-goals** -- a failure even if it works:
the metronome merges, pushes to `main` or releases; the user's subscription is spent out by idle checks or by channels
piling up work faster than the user can review it; two sessions edit one checkout; a channel runs while STOP is on.

### The three parts

**1. `tools/metronome.py`: the decision, with no model.** Everything the metronome decides, a script decides, so it
is cheap, testable and the same every time. It reads PRAXIS through `tickets.py`'s own functions.

- `metronome.py due [--usage-5h P --usage-week P]` prints, as JSON, the channels to wake and why (the ticket, and
  whether it is an answered question, a review asked of the channel, or Ready work), and every channel skipped and why.
- **A channel is due** when, in this order: a question it asked has been answered since its last run; a review or
  question from another channel waits on it (`asked`); its own pull request no longer merges cleanly (T-896); every Waystep of its Challenge is finished, so the whole waits for its check (T-897); a ticket of its own in this cycle is In progress and nobody has touched
  it for two days, with no PR of it open (T-876; the user, 2026-12-17); a ticket of its own is Ready for Development in this cycle;
  and, with none of those, it takes one for itself (below). One ticket per wake. Backlog and Revolution Backlog never wake anyone.
- **Out of work, a channel takes its own** (T-895; the user, 2026-12-18), in this order: its own ticket in this cycle's
  Cycle Backlog; its Field's; then the same two from the next cycle, and there only what the user chose: picked for it on
  REFINEMENT, or placed in it on THE ALMANAC. A proposal nobody answered is never started early, and nothing crosses Fields.
  An idle owner has its ticket before an idle Field-mate. The ticket becomes the channel's, Ready for Development in the
  running cycle, with a note saying where it came from. A channel with work of this cycle in hand, or two PRs waiting, takes
  nothing; nor does anyone until the Monday's refinement and GAMEPLAN are in, and Manual allows only the tickets opted in.
  `writer` works alone: it takes only its own tickets, nobody takes its, and a quiet one is no Field out of work.
  Tickets that wait on the user are left, and blocked ones (T-924). On **Desk channels only** a hardware channel's ticket is never taken.
- **When a Field has nothing left to take**, its Resolution Conductor sends the user one D-Mail a cycle, naming the top of its
  Revolution Backlog. Moving any of it into the Cycle Backlog is the user's, the Navigator's part for now; the Field rests.
- **A channel is not woken** when the Settings below leave it out; when STOP is on (for everything, or for that channel); it is already running; it has two PRs
  or more waiting on the user (back-pressure: the channels never outrun the user's review; new work only, since an answer or a
  review is how those PRs get finished); the day's cap is reached;
  or the subscription is too full; or it is outside THE COMPANY's working days and hours, set on EUDAIMONIA (E-88:
  "outside working hours", for every channel but one with days and hours of its own, E-149). **FERMATA**, above those hours, keeps the daemons working until their
  tickets are done whatever the day or hour; it lifts the clock only, never STOP, the usage limits or the throttle. **Defaults (DRAFT, the builder's to tune):** at most two channel sessions at once,
  twenty wakes a day for every channel together, reviews and answers counted (the user, 2026-12-17; WAKES A DAY on EUDAIMONIA's THE COMPANY, the last it gave
  kept for when the site is unreachable), none while the 5-hour use is above 60% or the week's at its USAGE CAP or the usage credits at their CREDIT USAGE CAP, both set on EUDAIMONIA's THE COMPANY
  (E-88; 95% each until changed; with the site unreachable, the last caps it gave). FERMATA lifts neither.
- **A channel's own settings** (E-149, on its page in EUDAIMONIA's SETTINGS): its days and hours, even ones when the company
  is closed; a FERMATA of its own; and a limit below the company's, at a percent of the plan's week or of the credits (both
  are the whole plan's, since Claude does not say how much one channel used) or a number of wakes a day. While a Claude
  session linked to it is open, heard from in the last three hours, no second one is woken beside it. One the user removed
  is *retired*: never woken, its tickets left as they are. OFF DUTY, pressed by hand, still sends every channel home.
- **The engine is one checkout.** `engineGba`, `engine` and `engineAi` are shared by every worktree, so at most one
  running channel may touch an engine (game, story, audio and art, or any ticket whose Where names one) at a time.
- `metronome.py tidy` moves what needs no thinking: a merged PR whose ticket is reviewed is closed with its commits;
  a PR closed unmerged sends its ticket back to In progress with a note; a lock whose session is gone is cleared; and it
  runs `tools/reviews.py`, *Code Review* above: who reviews, who signs, what is ready, and the merge while AUTO MERGE is on.
- **Running** is known from a lock each channel session writes, `~/.daemons/metronome/<lane>.json` (its session id,
  its ticket, a heartbeat), cross-checked with E-48's presence; a lock without a heartbeat for an hour is stale.

**2. The scheduled tasks.** Two on roverbyteseer, `daemons-metronome-a` and `-b`, each every half hour and a quarter of an
hour apart, following `tools/metronome_task.md`: `metronome.py tidy`; the plan's use (`get_usage`); `metronome.py due
--take`, which gives the run one channel and takes its lock; and then **the run itself becomes that channel's session**, in its own
worktree, titled `Lane <lane>: <ticket> <title>`, with the channel brief. With nothing due it ends. On a cycle's Monday the
first run also does refinement's apply (`refinement.py apply`) and then GAMEPLAN's (`gameplan.py apply`, T-894).
*The spike (T-764, 2026-12-06)*: a scheduled run is not offered the tool that starts sessions. The design's fallback was a
task per channel, but eight channels every 20 minutes would be 576 sessions a day, nearly all of them with nothing to do; two tasks
that each take whichever channel is due are 96, and two is the most that may run at once anyway.

**3. The channel brief** (`tools/metronome_brief.md`, filled in per wake). A woken session works as its channel, on one ticket:

1. Check STOP; write the lock; remake the engine symlinks absolutely if its ticket touches an engine.
2. `tickets.py mine --lane L`; read the ticket, its notes and its answer; `claim` it on its branch.
3. Do the work. Run that repo's checks and tests (the push routine's checks for the game; `npm test` for a site or
   server); fail them and it fixes or asks, never commits past them.
4. Commit on its branch, push the branch, open a PR whose title starts with the ticket's id; `tickets.py review`
   (two other channels, `--user` where the ticket asks the user's eyes).
5. If it needs the user, `tickets.py ask` and stop: the answer wakes the channel again.
6. Hold its `mind` (in flight, waiting, next), release the lock, leave its worktree (removed if it changed nothing, kept until
   the caretaker clears it if it did; T-920), end.

It never merges, never pushes to `main` or `context-content`, never releases, never edits `docs/private/`, and
follows CLAUDE.md's standing rules as any session does. A review asked of the channel is the same brief with step 3
replaced by reading the diff and answering Approve or Changes needed.

### Other harnesses (E-152; the user, 2026-12-21; DRAFT)

A channel may be worked by something other than Claude: OpenRouter, any OpenAI-compatible address, Ollama or LM Studio, set
up on EUDAIMONIA under HARNESSES and chosen on the channel's page. The user's four answers, by multiple choice:

| | |
|---|---|
| What one may do | **Chosen for each.** A new one answers consults, questions and reviews only. CHANGES CODE, ticked on its page, lets it take tickets and open pull requests |
| What its commands are shut in | **macOS's own sandbox**: no internet, nothing of the user's to read, and only its own copy of the repository to write in |
| What starts it | **THE METRONOME.** STOP, working hours, FERMATA, the wakes a day, two at once and one at the engine all hold. Claude's usage and credit caps don't, since it uses none of that plan |
| What it may spend | **MOST A DAY, from $0.** Nothing that costs money runs until the user types an amount. Its real cost is counted, and it stops there |

- **It is woken once its TEST has passed**, and while some of its day is left if it costs money; `due` says why when it is not. An
  OpenAI-compatible address needs its prices typed, 0 if it is free.
  When EUDAIMONIA can't be reached, only a free one is. One harness works one channel at a time.
- **`metronome.py due --take` starts its run** (`tools/harness.py`) and goes on; the run that called it still becomes a Claude
  channel's session, if one is due. So nothing is woken while the Claude app is closed.
- **The run is a program** (EUDAIMONIA's `src/harness_main.ts`). It asks the model, does what it asks inside the sandbox, and does everything
  that counts itself: it holds the key, beats and heeds STOP, runs the tests against the branch the work goes into, writes the commit, pushes
  `lane/<lane>/<ticket>`, opens the pull request and asks for the review. Tests it broke go back to the model, three times at most.
- **It asks for STOP before anything leaves the machine**, and where it can't ask, it stops. Its lock names the run (`harness.py beat LANE
  HARNESS RUN`, `metronome.py release LANE --run RUN`), so one that slept through its hour touches nobody else's.
- **It signs nothing and merges nothing**, and a sign-off is never put to its channel. Its changes go through the same two reviewers, a Conductor and
  the user. It is given no letters and nothing of `docs/private/`. An outside harness is sent the ticket, its notes and the files it reads.
- What it wrote names the harness and its model: the note, the commit and the pull request. What was said is kept two weeks on roverbyteseer,
  in EUDAIMONIA's `data/harness/`.

### Settings (the user, 2026-12-06)

Both are choices on THE DASHBOARD's Settings page (an admin's), stored by
EUDAIMONIA and read by `metronome.py` from the site; with the site unreachable it uses the last values it read, or
the defaults.

| Setting | Default for a new install | Allowed |
|---|---|---|
| **Channels woken with nobody watching** | **Desk channels only**: game, story, audio, art, docs, ops, playground, hub, writer -- never esp32, pi-zero, body or app until each can be tested without the user's hands | **Every channel** (a hardware channel does what it can at the desk and asks for the rest), or **Manual**: only tickets the user opts in, in any channel |
| **After a merge** | **Ops builds, the user releases**: the ops channel is woken to build all four ROMs, run the checks and send review sheets; releasing (the GitHub release, the wikis) waits for the user's go in WAITING ON YOU | **The push routine as today** (merged work waits for a push started by hand); **Ops runs it all** (the whole push routine, release included, with no stop); **Earned responsibility** (experimental, below) |

**Earned responsibility** (experimental; the user's own choice for this install). The ops channel starts with the least:
the push routine as today. The daemons offer to take on more -- channel builds, then releases -- by
D-Mail; each step taken is followed by a notification with the release's context and how it went, and the user's
feedback decides whether the daemon keeps it. The first steps lead to *ops builds, the user releases*; later ones
toward *ops runs it all*; when things go wrong the user takes responsibility back. It needs D-Mail and notifications,
designed in their own session, and is built after them.

### How the work moves (calls made in this design, for the user to check)

- **Only woken channels use PRs.** Sessions the user starts by hand keep working as today. A channel's PR is one per repo,
  titled with the ticket's id; a ticket that touches the engine opens the engine's PR too, merged first. PRs merge
  with a merge commit, so the commits `tidy` closes the ticket with are the commits on the branch.
- **roverbyteseer holds what a channel needs**: the DAEMONS checkout with `docs/private/`, agbcc, every channel's key in
  `~/.redmine.env`, and GitHub signed in as the user's account (repo scope). Channels push and open PRs as that account.
- **An engine is never switched under anyone.** A channel whose ticket touches an engine works in its own git worktree
  of that engine (its build tools linked in), never moving the shared checkout's branch; the one-at-a-time rule above
  still holds, for the build machine's sake.
- **What wakes a channel again**: *Changes needed* on its review counts as an answer and wakes it; a session that died
  mid-ticket (a stale lock) is woken once more, and a second failure asks the user instead. **A PR the user closes
  unmerged is a rejection, never retried**: `tidy` moves its ticket to Awaiting Feedback and asks what should change.
- **Reserved tickets are never woken**: a ticket whose text says it waits on the user's decision, or that the user
  reserved, is skipped and listed in `due`'s report.

### STOP

Two files, outside any model: `~/.daemons/STOP` stops everything, `~/.daemons/STOP-<lane>` one channel. The metronome
reads them before waking anyone and the channel brief before every commit and push. Running sessions are not killed by
STOP; they finish the step they are on and end. E-38's STOP buttons on THE DASHBOARD will write the same files.

### What the user sees

The channels in the sidebar as they work. WAITING ON YOU: the questions (as today) and the PRs reviewed, signed and waiting to
merge, with every one on its way there on READY TO MERGE. Each channel's mind on its page. Nothing else changes about how the user works.

### Build, in order

The spike; `metronome.py` with its tests; the brief and the lock; the scheduled task; the Settings page's two
metronome settings; STOP on the dashboard and PRs to merge in WAITING ON YOU; the after-a-merge modes; Earned
responsibility last, after D-Mail and notifications. Their tickets are opened once this design is approved.

## The company's words (the user, 2026-12-06)

- **Channel** (DRAFT; a seat, called a *lane* until 2026-12-17): one daemon's place to work, such as game or app. One daemon
  works a channel at a time. The channel is the company's: its tickets and key stay when another daemon is employed in it.
  Tools, keys, branches and the tracker's field still say `lane` (`--lane`, `lane-ops`, `lane/ops/...`).
- **Field** (team): several channels, always more than one. Two Fields whose work affects each other are **entangled**.
- **Band** (department): all the Fields of one discipline, taken together as a spectrum. Engineering is the only Band so
  far; Product is a likely next one. Bands can entangle too.
- **Unified Field** (the whole department together): all of a Band's Fields acting as one.
- **Manifold** (the whole company): every Band, plus the space they work in.
- **Resolution Conductor** (technical lead): a daemon, who leads a Field and owns one of its channels. The role is the daemon's, never the channel's (E-123).
- **Cadence Conductor** (schedule lead): keeps a Band's schedule and alignment.
- **Navigator** (manager): **one for all the Fields, and for now that is the user.** It is a setting, so it may become one
  per Field, or one per Band once there is more than Engineering. The Conductors send daemons' letters up to the user,
  and the software holds the weekly limit.
- **Stakeholders**: the layer above Navigators. In DAEMONS that is the user too.
- **Parallax** (a meeting across teams): two Fields, or two Bands, each seeing the work through the other's eyes.
- **THE COMMONS** (DRAFT, d-Suite stage 6; [`COMMONS.md`](COMMONS.md)): each Field is a culture, and the Manifold the one
  above them; a culture's **charter** is the lines it holds. **THE KEEL**: what no culture may change. **THE TABLE**: the
  lines proposed. **THE TALK**: the Fine-Tuning's say on them. **THE CALL**: by consent, objections written down.
  **THE TRIAL**: one Revolution. **THE LOOK BACK**: kept, dropped or changed. **THE LINEAGE**: every line and what
  became of it, public.

**How the company works** -- D-Mail, notices, earned responsibility, shifts, pay, reviews and HR -- is designed in
[`COMPANY.md`](COMPANY.md) (approved by the user, 2026-12-06; nothing built).

**The Fields** are named for what they are about, not for a repo, so a new repo joins whichever it suits. E-59 is the
page for renaming and describing them; a read-only first look is on EUDAIMONIA as THE COMPANY.

| Field | What it is about | Channels |
|---|---|---|
| **Worlds** | what people enter and play | game, story, audio |
| **Companions** | what lives alongside people | app, esp32, pi-zero, body |
| **Platform** | what everything else runs on | hub, playground, docs, ops (and comms, when it exists); writer until its own Field, Voices, is made |
| **Appearances** | what people see | art |

The first three are in the **Engineering** band and Appearances is in **Design** (the user, 2026-12-17). **Product** has no Field yet.

## Words (the user, 2026-12-04)

- **The bracket rule** (the user, 2026-12-06): the first time a section uses a special word, the plain word follows it in
  brackets. After that it stands alone.

- **Ceremony**: a gathering that recurs -- the demo, the retro, refinement, 💡ThinkUp. A title carries the word
  (the Demo Ceremony); running text may drop it. "Meeting" describes a gathering and never names one.
- **Agent Field Load (AFL)** (one channel's share of the work): what a Field (team) finishes in a week, divided by its channels.
  Times a cycle's weeks, it is that cycle's share. Anything larger than a cycle's share is split. It is never a score for
  a channel.
- **RESONANCE** (the metrics page; T-851, the user 2026-12-13, every word DRAFT): the company's numbers, counted by
  `tools/resonance.py` from the records, never by a model, and shown on EUDAIMONIA's RESONANCE tab. **TEMPO** (throughput):
  tickets a Field finishes in a week. **PHRASE** (velocity): what a cycle landed. **ACCELERANDO** (acceleration): the
  change in either; **RITARDANDO** when it slows. **SUSTAIN** (cycle time): claimed to closed. **RING** (lead time): asked
  to closed. **PITCH** (predictability): of what the cycle began with, the share that landed. **CHORD** (work in
  progress): tickets a channel holds at once, against the dial. **TIE** (carry-over): carried into the next cycle.
  **OVERTONES** (scope creep): joined a cycle after it began. **ECHO** (rework): closed, then opened again. **REST**
  (blocked): waiting on someone. **RESPONSE** (review turnaround). **TIMBRE** (the work mix). **THE SWELL** (the burn-up
  chart). **CONSONANT / TENSE / DISSONANT** (on track, at risk, off track): a Field's health. Fields are compared; channels
  are never ranked, as the AFL is never a score.
- **LINER NOTES** (the written summary): what the Cadence Conductor writes at a cycle's end from RESONANCE's numbers
  alone, in four parts: **IN RESONANCE** (the Field most in tune), **SOLOS** (a daemon named for what a number shows,
  never for a count), **TUNING** (where the work could improve; about one daemon, only a question in its 1:1) and **OPEN
  NOTES** (the rest, and whether last cycle's changes helped). Each line goes to the briefs, the 1:1s, PARALLAX and
  Fine-Tuning by its routes, and a line that cites nothing is dropped.

## The folder

```
FRM/
  index.html                  every Revolution, its cycles grouped, a line on what each achieved; demos and retros linked
  R1C1F Forward/demo.html
  R1C1F Forward/retro.html
  R1C2F Forward/demo.html
  R1C2F Forward/retro.html
  R1C3H Horizon/demo.html
  R1C3H Horizon/retro.html
  R1C3H Horizon/syncups/Worlds/W1D1.json   a Field's SyncUp: week 1, day 1 (Monday); its voices beside it
  R2C1F Forward/oneones/game-story.json      a 1:1, manager then report; its voice beside it
  R1C3H Horizon/parallax/game-hub.json       a PARALLAX between two parts of the company; its voice beside it
  parallax/plan.json                         the year's PARALLAX rotation
  R1C3H Horizon/adhoc/20261214-the-pier.json an AD-HOC MEETING someone called on EUDAIMONIA; its voices beside it
```

Each cycle's folder also holds the demo's screenshots, slides and one audio file per feature.

The ceremonies' own files (`syncups/`, `oneones/`, `parallax/`, `adhoc/`, `resonance.json`, `liner.json`) are for the signed in on
EUDAIMONIA: gitignored, never in this public repository.

*`python3 tools/demopage.py --write` makes `index.html` and each cycle's `demo.html` (T-648) from that cycle's
presentations, an .mp3 and a .json a feature: what is said and when, and when each picture or slide shows
(`tools/demoaudio.py`, T-649; the model's words are checked by a session before each demo is recorded, and the tool
refuses any that were not). `--bundle R1C1F OUT` copies a demo and everything it shows into one folder, to send. The
retro is `tools/retro.py`'s.*

*A **SyncUp** (T-835; EUDAIMONIA's CEREMONIES, `docs/superpowers/specs/2026-12-13-ceremonies-design.md` there) is each
Field's, every working day: `tools/syncup.py`, started by THE METRONOME's first wake of the day. Its seats go clockwise
from the Field's Resolution Conductor; each channel says what it is working on, what it finished since the working day before
and what blocks it, read from the tickets with no model, and in its daemon's voice. W is the cycle's week from 1, D the
day of the week from 0 (Sunday). The site shows them under CEREMONIES, SYNCUPS. A raised hand's talk that three rounds
do not settle is PARKED: between two daemons it goes on as a CONSULT in its ticket (T-837, `--park`); a person's waits
for them in WAITING ON YOU, linked to the moment (E-94).*

*A **PARALLAX** (T-841, T-842; the same spec, section 8) is two parts of the company meeting across, with no reporting
line between them: `tools/parallax.py` deals every such pair into the year, nearest work first, one or two a daemon a
period, as often as THE DIALS' PARALLAX says (once a month here), and makes each on its day: three questions, no status,
and what each carries home. A carry-home line that sparked waits on the user as an IDEA; one taken becomes a ticket in the
Backlog. It decides nothing.*

*An **AD-HOC MEETING** (T-843; the same spec, section 6) is called by someone signed in to EUDAIMONIA: a topic, a ticket,
who is invited and their question. `tools/adhoc.py`, run by the site, writes it as a SyncUp of only the invited, the
ticket's channel first and the caller's question the first hand.*

## A demo page

One section per **feature** (one or more tickets closed in the cycle):

- the feature's name, links to each of its tickets, one description of the whole feature, and any QA feedback;
- small sprites of every contributor (each channel's daemon), and its **presentation**: one audio file, led by the
  channel lead's daemon in its own voice -- *"Hi, I'm <daemon>, I handled the <channel> channel and will be presenting
  <feature>."* Other contributing daemons may speak in the same file, each in its own voice, like a real demo;
- screenshots, and slides the daemon makes for anything else it wants to show, changed by timestamps in the audio;
- **for a signed-in admin**, a checkbox that opens a free-text field: input, a change request, or praise;
- **Ask about this feature** (below), open to everyone by default.

At the bottom, **Submit** reads each feature that has feedback and, where it asks for a change, opens a ticket with it:
related to the demo's tickets, tagged with the demo it came from.

Signed out, a demo or retro is **read-only**. A settings page lets a signed-in user choose what is public and what
needs a sign-in.

## Making a ShowCase (T-930; DRAFT)

A **ShowCase** is the cycle's demo. At each cycle's end, where the cycle finished something, THE METRONOME opens its
ticket, Ready in the running cycle, for a Field's Conductor in turn, of those whose channel Claude works and THE
METRONOME wakes with nobody watching under its current setting (under *Desk channels only*, a Conductor's channel that
is not a desk channel is left out of the turn); never `writer`. Under *Manual* it wakes a channel for a ShowCase's
ticket only when the user has ticked that ticket, as for any other. The ticket is opened at Normal priority with an
estimate of 5: among its channel's Ready work of the same priority it comes after the older tickets, and it counts as
work in hand for its Field at GAMEPLAN. Raising its priority is how it is made sooner. That channel's session makes it,
from the repository's root:

```
1. python3 tools/showcase.py features CYCLE --write      what each channel presents (two at most), and the rest
2. python3 tools/demoaudio.py CYCLE --words T-… E-…      the model's words for the presented ones, by name
3. Read each <ticket>.json against its ticket and its commits, and correct it there.
4. python3 tools/demoaudio.py CYCLE --checked T-… E-…    say which were read
5. python3 tools/demoaudio.py CYCLE --write T-… E-…      record them
6. python3 tools/demopage.py --write                      every cycle's page, and the index
7. Commit this cycle's folder and FRM/index.html only; open the pull request; ask for its review.
```

- **Step 3 checks** that the words are true to the ticket; that nothing in them comes from `docs/private/`; that none of
  the four secrets is in them, and no real name; and that the house's name is never spelled as the word it is taken for.
- **Step 6 rebuilds every cycle's page.** If an older cycle's page shows as written, restore it and don't commit it:
  a checkout without the daemons' pictures or the ticket export rebuilds it poorer.
- **The companion's checkout** is looked for beside the repository, then at `~/Projects/daemons-companion`
  (`tools/singsong.py`). Set `COMPANION` when it is in neither place, or when another checkout is wanted.
- **The maker may present another ticket** by naming it in steps 2, 4 and 5. Any chosen ticket that ends up not
  presented (another presented in its place, or never recorded) is moved by hand into `also` in `showcase.json`, with its
  ticket, title and lane, so it is still listed. Running step 1 again with `--write` makes `showcase.json` afresh and
  loses such hand edits.
- **Before committing the folder**, delete the `<ticket>.json` (and `.mp3`, if one was made) of a ticket that is not
  presented. The page ignores an unchecked one, but the site's *Ask about this feature* reads any `<ticket>.json` there.
- **When nothing can be presented** (no finished ticket has a channel with a daemon, or no words could be made for any),
  no page is built. The maker says so in a note on the ShowCase's ticket and closes it with no commit and that reason:
  `tickets.py close T-n --lane L --no-commit --reason "..."`.
- **If the house model or voice cannot be reached**, the session leaves a note on the ticket and stops. The ticket
  stays In progress, and at a later run of THE METRONOME with nothing holding its channel back it is woken for it once
  more. After that second try it is not woken for it again, and the user is asked what to do.
- **The first cycle whose ShowCase is made this way is R2C1F.** An earlier cycle's is made by hand, with the same
  steps, if it is wanted.
- **One ShowCase's ticket a cycle, ever.** To skip a cycle's ShowCase, cancel its ticket: one put back in the Backlog
  with no cycle is made Ready again the next day.
- **AUTO MERGE may merge a ShowCase's pull request** like any other (the user, 2027-01-01), so its ticket is not flagged.

## Ask about this feature

A modal with the daemon's sprite, the feature's name and its short description, and a text box. The question goes to
the model with the daemon's persona, the tickets as context and the conversation so far; the answer comes back as text
and is spoken in the daemon's voice. With several contributors, the one best suited answers, and its sprite appears and
moves as it speaks.

- A **speaker** icon under the text box, with a note that the daemon will speak its reply. Clicked, it becomes a muted
  speaker: text only, the daemon still shown.
- The replies scroll in rounded bubbles, iMessage-like: one colour for the asker's, with the overworld monkey as their
  avatar, another for the daemon's, with the sprite of the daemon that answered.
- Unmuted, each daemon bubble has a **play** button to hear it again; while it speaks the button is **HUSH**.
- **One voice at a time**: playing another bubble, or a new reply arriving, hushes whatever was playing, without asking.

## The dashboard's daemons speak

The dashboard shows each channel's daemon at three depths: the **home dashboard**, the **modal** (opened by clicking the
box) and the **full view** (from the modal). In all three, the daemon shows it is working, and:

- **hovering on the daemon** shows a **play** overlay; play asks it to say what it is doing, in its own voice. While it
  thinks, the overlay is **stop** (abort the request); while it speaks, **HUSH**. The overlays show only on hover;
- a box whose daemon is answering looks slightly different;
- **one daemon at a time**: playing another while one is preparing asks *"<daemon> in the <area> channel is still
  preparing your response; if you proceed here, the other request will be stopped"* -- **Proceed** or **Wait**.

**Depth builds, never repeats.** The home dashboard: about one sentence, *"Hi, I am <daemon>, I am working on ..."*,
what and how far along. The modal: no more than a paragraph, from the modal's contents, the detail the sentence left
out. The full view: a few paragraphs at most, what the other two did not cover, and the questions waiting on the user.

**Persona and voice are shared, not rewritten.** The same persona function the companion uses (the daemon's
first-person INDEX entry, its type and the rest, made into a paragraph on how it speaks) and the same voice-recipe
function make each daemon's voice, here and in the demos, so a daemon sounds the same everywhere. A voice may be saved
once made.

**The daemons are chosen to fit the work**: the dashboard already picks a daemon to represent each channel's work (a
signed-in user can pick another). The **QA channels** get daemons the same way: one QA type, and within it a daemon fitting
each area.

## QA

Three QA channels, each its own PRAXIS user and daemon, for areas that do not block each other: **the game** (the ROMs),
**the companion** (app, hub, boards) and **the site** (EUDAIMONIA). A QA channel reads a closed ticket and its acceptance
criteria and tests it -- a sanity check, a scripted play route, or a full feature check -- **after** the release, never
holding it; a failure reopens the ticket or opens a bug. Its notes appear in the cycle's demo.

## The release routine, alongside

The same day's choices, from LaunchDarkly's Release Autopilot built ourselves: the push routine as a plan the ops channel
owns, risk-scored gates, guardrails (a budget overrun or a failed smoke test **stops** a push; a changed save layout or
a slowdown only **notifies**), a clean-up list after each release, and the channel recorded on every step.

## Tickets (opened 2026-11-25)

| | |
|---|---|
| T-640 | the push routine as a plan, with status, resume and the channel on every step (ops) |
| T-641 | risk-scored gates (ops) |
| T-642 | guardrails: budget and smoke test halt; save layout and slowdown notify (ops) |
| T-643 | the smoke test on every ROM release (ops) |
| T-644 | the clean-up list after each release (ops) |
| T-645 | the local risk question: the Tiiny reads the commit titles and may add the save's checks (ops) |
| T-646 | the three QA channels (ops) |
| T-647 | cycles as Redmine versions (ops; builds on T-582) |
| T-648 | the FRM pages: demos, retros and the index (ops) |
| T-649 | the demo presentations' audio (audio) |
| E-27 | FRM on EUDAIMONIA, feedback and Submit (playground) |
| E-28 | Ask about this feature (playground) |
| E-29 | the dashboard's daemons speak (playground) |
| T-650 | Redmine's new statuses and workflow (ops) |
| T-651 | refining the Revolution and Cycle Backlogs (ops) |
| T-652 | Code Review by two channels' agents (ops) |
| T-653 | Requesting Feedback From: agents ask agents (ops) |
| E-30 | Awaiting Feedback answered on the dashboard (playground) |
| E-31 | the agents-talking widget (playground) |
| E-44 | each channel's health on the dashboard, read from its own notes (playground; 2026-11-30) |

**Proposed 2026-12-04, not yet opened** (the ids come from `tickets.py new`): the FRM settings page; cycles read from
the settings; the channels' offerings; 💡ThinkUp; the four rulings and the OFFERINGS backlog; the offerings' audio;
the dazzling look; these words in the dashboard's glossary.
