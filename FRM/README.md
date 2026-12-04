# FRM -- the Field Resonance Methodology

*Decided by the user, 2026-11-25. This folder will hold every cycle's demo and every retro. Nothing in it is built
yet; the tickets that build it are listed at the end. Shown on EUDAIMONIA (the dashboard), read from here.*

## Why *Field Resonance*

The name echoes the user's own creation story, [*In the Beginning Was the Field*](https://seeingsharpca.wordpress.com/2025/07/26/%f0%9f%93%96-in-the-beginning-was-the-field/)
(2025), where the first gaze *did not create like a craftsman. It tuned.* Resonance tunes; it never commands. That is how
the lanes are meant to work: each its own voice, a demo where they are heard side by side, a retro where they are tuned.
The FRM is one of three models the project follows wherever they make sense (the user, 2026-11-30): the **CFM**, how a
daemon works inside, and the **AFM**, what comes first (`docs/lineage.md` 4.10-4.11; the bible's decision log).

## Cycles and Revolutions

Work runs in **cycles** of **one week** (the user's pick, 2026-11-25), Monday to Sunday. **R1C1F starts Monday 30 November 2026**: R1C1F 30 Nov-6 Dec, R1C2F 7-13 Dec, R1C3H 14-20 Dec. Two **Forward** cycles of momentum are followed
by a **Horizon** cycle: polish, bugs, documentation and tech debt first (new features allowed, refinement the focus).
The three together are a **Revolution**.

| Long name | Short |
|---|---|
| Revolution 1, Cycle 1 (Forward) | R1C1F |
| Revolution 1, Cycle 2 (Forward) | R1C2F |
| Revolution 1, Cycle 3 (Horizon) | R1C3H |
| Revolution 2, Cycle 1 (Forward) | R2C1F |

Presentations and demos say the long name, with the dates the cycle ran in smaller text beneath it. Each cycle is a
Redmine version (T-582's "a version per loop"), and every ticket reviewed in a demo carries its cycle. **Made by
T-647**: a version of the cycle's short name in each of the four projects (one shared across projects needs an admin),
due on its Sunday, its long name and dates in the description; R1's three were made on 30 November.

## Innovation Cycle

There is a fourth cycle type beyond **Forward** (build) and **Horizon** (polish/doc). An **Innovation Cycle** (sometimes
called an **Innovation Sprint**) is a dedicated cycle for exploration and ideation — a "think up" cycle that prepares the
ground for the next build. Unlike a Forward cycle, its work is not a committed feature set; unlike a Horizon, it is not a
cleanup pass. It is the **Innovation Quest** phase: gathering raw ideas and perspectives from the team, surfacing unexpected
connections, and producing a prioritized set of Innovation Candidates to evaluate.

An Innovation Cycle is a specialized expression of the **Horizon/ThinkUp breath** — the rhythm of input and output that
runs through the project. A Horizon cycle is the exhale: polish, feedback, documentation, tech debt — what comes out
after building. An Innovation Cycle is the inhale: gathering, lateral thinking, breaking out of existing paths, and
producing fresh material for the next Forward cycles to execute. ThinkUp breathes in; Horizon breathes out. Together
they form the project's respiratory rhythm.

### Innovation Cycle Ceremonies

An Innovation Cycle is structured around four ceremonies (group rituals that happen at key points in the cycle, not
individual tasks) rather than a traditional sprint plan. Each ceremony gathers diverse perspectives before decisions
are made, following the principle that better ideas come from crossing different viewpoints, not from any single mind
working in isolation.

| Ceremony | What happens | Who leads |
|---|---|---|
| **Innovation Story Time** | The cycle opens with a "story time" — everyone shares what excited them, what puzzled them, what they noticed in the wild or in the code. No filtering, no judging. Just raw input. | Open floor |
| **Innovation Candidates Selection** | Ideas are gathered and grouped into themes. Each theme is turned into a short candidate description. The team votes on candidates using a simple viability heuristic: does this solve a real problem? Is it doable in the next Forward cycle? | Conduit (a facilitator role — see Conduit below) |
| **Innovation Engineering Refinement** | Selected candidates are developed into full innovation challenges — detailed descriptions with acceptance criteria. The engineering team breaks each challenge into the smallest testable unit. | Engineering lead + Conduit |
| **Innovation GamePlan** | The cycle closes with a committed GamePlan: a prioritized list of innovation challenges the team will work on together in the next Forward cycle. Each challenge is sized to fit within one unit of team capacity (a single Forward cycle's output, not exceeding what the team can realistically deliver). | Product owner + Engineering lead |

### Sizing the Innovation Load

An Innovation Cycle should not be sized beyond the team's capacity to process. We use a simple **Field Load** metric
(cycle capacity relative to what the team can absorb) to avoid overloading the Innovation Quest phase:

- **Under-loaded** (< 3 units): plenty of room to explore; invite external perspectives
- **Normal** (3–5 units): steady exploration; focus on the most promising themes
- **Over-loaded** (> 5 units): narrow the scope; prioritize quality over quantity

The Field Load is calculated by dividing the cycle's velocity (how many units the team completed last cycle) by the
number of engineers actively contributing to the innovation work. This keeps the cycle sized to what the team can
actually absorb.

### When to use an Innovation Cycle

Not every cycle needs to be an Innovation Cycle. Use them:
- When the team has been building for two+ Forward cycles and needs fresh fuel
- When the feedback from a recent Horizon cycle suggests a direction shift
- When the team is stuck in a pattern and needs to break out laterally
- When a new opportunity has emerged that doesn't fit the current product roadmap

```sh
python3 tools/tickets.py cycle                                # this week's cycle, its dates, its tickets in every project
python3 tools/tickets.py cycle --lane ops --make              # this Revolution's three cycles, made where missing
python3 tools/tickets.py cycle --lane ops --add T-640 C-516   # tickets into this week's cycle (--name R1C2F: another)
```

**A demo follows every cycle. A retro follows every Horizon cycle**, and may follow any other.

**Before R1C1F** work goes on as it does now. In the days before Monday 30 November the Revolution Backlog is
groomed and the first Cycle Backlog drawn from it.

## A ticket's way (the user, 2026-11-25)

```
Backlog -> Revolution Backlog -> Cycle Backlog -> Ready for Development -> In Progress -> (Code Review) -> Closed
                                                                     \-> Awaiting Feedback -> In Progress
```

| Status | Means |
|---|---|
| **Backlog** | uncategorised; every ticket that was Ready on 2026-11-25 starts here |
| **Revolution Backlog** | wanted within this Revolution's three cycles |
| **Cycle Backlog** | drawn from the Revolution Backlog for this cycle: can be assigned and picked up. Unfinished at the cycle's end, it carries into the next cycle, which is then topped up from the Revolution Backlog |
| **Ready for Development** | a lane is assigned |
| **In Progress** | the lane's agent has started |
| **Code Review** | needs more eyes: **two other lanes' agents** each review the diff and post a note in the ticket (approve, or the changes needed). Also how a ticket asks for the user's own eyes |
| **Awaiting Feedback** | a question is posted (below); it returns to In Progress with the answer as a comment |

Blocked, Deferred, Closed and Superseded stay; Needs decision becomes Awaiting Feedback. **Made by T-650 on 30 November
2026**: the new statuses in Redmine (`tools/redmine_setup_tickets.rb`, Backlog the default), every Ready ticket moved to
Backlog and every Needs decision to Awaiting Feedback; `tickets.py new` opens in Backlog and `ask` sets Awaiting
Feedback, and EUDAIMONIA's dashboard counts Code Review as work in hand and lists the backlogs as NEXT, nearest first.
Redmine keeps the name *In progress* (one word changed in five places for nothing).

**Grooming** (T-651): before each cycle the ops lane proposes what goes into the Cycle Backlog and the Revolution
Backlog; the user picks on [FRM Grooming](https://claude.ai/artifact/NBjznGy4HbKQZBiAuSN35Y), a private page where a row
left alone keeps the proposal. With no answer by the cycle's Monday, the proposal goes in as it stands.

- `python3 tools/groom.py propose --cycle R1C2F` ranks the backlog and writes `FRM/R1C2F Forward/grooming.json`, which is
  published beside the page as `proposal.json` (the same page every cycle; its source is `FRM/grooming.html`).
- **The ranking**: Redmine's priority, then the marks a ticket already carries, then its age (the date it was asked for).
  A Forward cycle takes the user's PRIORITY marks first, then what is DECIDED, then the rest; work that is BUILT and
  waits for a check goes to the Horizon, which takes it first, with bugs; tickets that wait on the user and broad ones
  (a short name with no task in it) come last. Each lane is offered half its weekly pace as new tickets (1 to 6), and the
  same number again for the Revolution, chosen the way its next cycle would choose.
- **On the Monday** a session reads the page's `picks/<cycle>` and `picks/<cycle>/tickets` with ArtifactData, writes
  them as `{"done": bool, "picks": {"T-640": {"place": "cycle", "lane": "ops"}}}`, and runs
  `python3 tools/groom.py apply --cycle R1C2F --picks P.json --write`: the cycle before's unfinished tickets carry
  over, a cycle pick becomes Ready for Development for its lane in the cycle's version, a Revolution pick becomes
  Revolution Backlog. It refuses to write before the Monday.
- Lanes then see their cycle first: `tickets.py mine` lists In progress, Code Review, Ready for Development and then
  the backlogs, each ticket with its cycle.

**Awaiting Feedback.** The agent's comment starts **`Requesting Feedback From: @<account>`**. Tagging the admin
account asks the user; tagging a lane's account asks that lane's agent, which answers in the ticket, the way sessions
message each other. A question is either free text or about four choices plus *Other* with a text box; the answer is
recorded either way. On the dashboard the waiting tickets filter in one click and **anyone can read a question**; a
click on it asks a signed-out visitor to sign in, then opens a modal with the question and its choices or a text area.
Answering records the reply as a comment and moves the ticket back to In Progress.

**Made by T-653 on 1 December 2026**: `tickets.py ask T-n --lane L --to audio --question "..." [--choice ...]` writes
the note `**Requesting Feedback From: @lane-audio**` with the question on the line under it (the heading's line holds
only accounts, and an `@` inside a word, as in `DAEMONS@973a33ea`, is never one) and a `Choices:` list below, and moves
the ticket to Awaiting Feedback; without `--to` it tags `@admin`, the user, and `--to` again asks several. The lane asked sees the
question at the top of `tickets.py mine`, lists it with `tickets.py asked --lane audio` (beside what that lane asked
that still waits), and replies with `tickets.py answer T-n --lane audio --text "..." [--choice "..."]`: a note in its
own name, with no heading, and the ticket back to In Progress once no question in it waits. A ticket stays in Awaiting
Feedback while any question in it waits, which is where `asked` looks. EUDAIMONIA reads the same notes the same way:
AGENTS TALKING (E-31) and THE QUESTION (E-30, which reads the new heading too and never takes a question between lanes
for the user's). The old heading, `**A question for the user**`, still reads as a question for the user.

**Code Review, made by T-652 on 1 December 2026**: `tickets.py review T-n --lane L --commit DAEMONS@sha [--commit ...]`
moves the ticket to Code Review, adds the commits to its Commits field and asks two other lanes with T-653's heading,
the choices *Approve* or *Changes needed*, so the reviewers find it in `mine` and `asked` and AGENTS TALKING shows it.
Unless named with `--to`, the reviewers are lanes that closed tickets in the last week, the fewest questions waiting on
them first, ties taken in turn by the ticket's number (*the ops lane's DRAFT rule*), never the author's own; `--user`
asks for the user's own eyes too. Each reviewer answers `tickets.py answer T-n --lane theirs --choice Approve`, or
`--choice "Changes needed" --text "..."`, which sends the ticket back to In Progress to change and review again;
asking for review again sets the round before aside, answered or not, so `close` and `asked` count only the latest
(the docs lane's review of T-652 found the half-answered round).
`close` refuses a ticket in Code Review until every reviewer has answered (`--unreviewed`, with the reason in `--note`,
to close it anyway). Not yet on THE DASHBOARD: a Code Review that tags the user is not in WAITING ON YOU.

**Agents talking, on the dashboard.** A small widget with the number of active agent-to-agent questions. A click opens
a modal listing them (**active**, or **all** by a toggle): one row each, thick enough for two lines -- the question,
truncated, with the asking daemon's sprite to its left, and under it the answer, truncated, beside the answering
daemon's sprite. The ticket's small number heads the row and links to Redmine. A click on a row shows it in full in the
same modal, a back arrow top left to the list; every modal has an **X** top right and **[Full View]** to open it in a
new tab.

## The folder

```
FRM/
  index.html                  every Revolution, its cycles grouped, a line on what each achieved; demos and retros linked
  R1C1F Forward/demo.html
  R1C2F Forward/demo.html
  R1C3H Horizon/demo.html
  R1C3H Horizon/retro.html
```

Each cycle's folder also holds the demo's screenshots, slides and one audio file per feature.

## A demo page

One section per **feature** (one or more tickets closed in the cycle):

- the feature's name, links to each of its tickets, one description of the whole feature, and any QA feedback;
- small sprites of every contributor (each lane's daemon), and its **presentation**: one audio file, led by the
  lane lead's daemon in its own voice -- *"Hi, I'm <daemon>, I handled the <lane> lane and will be presenting
  <feature>."* Other contributing daemons may speak in the same file, each in its own voice, like a real demo;
- screenshots, and slides the daemon makes for anything else it wants to show, changed by timestamps in the audio;
- **for a signed-in admin**, a checkbox that opens a free-text field: input, a change request, or praise;
- **Ask about this feature** (below), open to everyone by default.

At the bottom, **Submit** reads each feature that has feedback and, where it asks for a change, opens a ticket with it:
related to the demo's tickets, tagged with the demo it came from.

Signed out, a demo or retro is **read-only**. A settings page lets a signed-in user choose what is public and what
needs a sign-in.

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

The dashboard shows each lane's daemon at three depths: the **home dashboard**, the **modal** (opened by clicking the
box) and the **full view** (from the modal). In all three, the daemon shows it is working, and:

- **hovering on the daemon** shows a **play** overlay; play asks it to say what it is doing, in its own voice. While it
  thinks, the overlay is **stop** (abort the request); while it speaks, **HUSH**. The overlays show only on hover;
- a box whose daemon is answering looks slightly different;
- **one daemon at a time**: playing another while one is preparing asks *"<daemon> in the <area> lane is still
  preparing your response; if you proceed here, the other request will be stopped"* -- **Proceed** or **Wait**.

**Depth builds, never repeats.** The home dashboard: about one sentence, *"Hi, I am <daemon>, I am working on ..."*,
what and how far along. The modal: no more than a paragraph, from the modal's contents, the detail the sentence left
out. The full view: a few paragraphs at most, what the other two did not cover, and the questions waiting on the user.

**Persona and voice are shared, not rewritten.** The same persona function the companion uses (the daemon's
first-person INDEX entry, its type and the rest, made into a paragraph on how it speaks) and the same voice-recipe
function make each daemon's voice, here and in the demos, so a daemon sounds the same everywhere. A voice may be saved
once made.

**The daemons are chosen to fit the work**: the dashboard already picks a daemon to represent each lane's work (a
signed-in user can pick another). The **QA lanes** get daemons the same way: one QA type, and within it a daemon fitting
each area.

## QA

Three QA lanes, each its own Redmine user and daemon, for areas that do not block each other: **the game** (the ROMs),
**the companion** (app, hub, boards) and **the site** (EUDAIMONIA). A QA lane reads a closed ticket and its acceptance
criteria and tests it -- a sanity check, a scripted play route, or a full feature check -- **after** the release, never
holding it; a failure reopens the ticket or opens a bug. Its notes appear in the cycle's demo.

## The release routine, alongside

The same day's choices, from LaunchDarkly's Release Autopilot built ourselves: the push routine as a plan the ops lane
owns, risk-scored gates, guardrails (a budget overrun or a failed smoke test **stops** a push; a changed save layout or
a slowdown only **notifies**), a clean-up list after each release, and the lane recorded on every step.

## Tickets (opened 2026-11-25)

| | |
|---|---|
| T-640 | the push routine as a plan, with status, resume and the lane on every step (ops) |
| T-641 | risk-scored gates (ops) |
| T-642 | guardrails: budget and smoke test halt; save layout and slowdown notify (ops) |
| T-643 | the smoke test on every ROM release (ops) |
| T-644 | the clean-up list after each release (ops) |
| T-645 | the local risk question, after C-516 (ops) |
| T-646 | the three QA lanes (ops) |
| T-647 | cycles as Redmine versions, one week each (ops; builds on T-582) |
| T-648 | the FRM pages: demos, retros and the index (ops) |
| T-649 | the demo presentations' audio (audio) |
| E-27 | FRM on EUDAIMONIA, feedback and Submit (playground) |
| E-28 | Ask about this feature (playground) |
| E-29 | the dashboard's daemons speak (playground) |
| T-650 | Redmine's new statuses and workflow (ops) |
| T-651 | grooming the Revolution and Cycle Backlogs (ops) |
| T-652 | Code Review by two lanes' agents (ops) |
| T-653 | Requesting Feedback From: agents ask agents (ops) |
| E-30 | Awaiting Feedback answered on the dashboard (playground) |
| E-31 | the agents-talking widget (playground) |
| E-44 | each lane's health on the dashboard, read from its own notes (playground; 2026-11-30) |
