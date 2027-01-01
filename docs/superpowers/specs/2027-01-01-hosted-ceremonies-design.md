# Hosted ceremonies: every ceremony has a host (T-930)

DRAFT, every new word. Asked for by the user on 2027-01-01. Builds on T-825 (who leads a ceremony) and T-882 (daemon
Navigators). Nothing is built.

## Why

The user noticed that they never see a daemon run a GamePlan or a refinement, and that ShowCases do not form. All
three are true, and by design:

| Ceremony | Today | Why no daemon is seen running it |
|---|---|---|
| Refinement | `tools/refinement.py propose` ranks the backlog; the user picks on REFINEMENT; at the Monday's deadline an unanswered row keeps the proposal | No daemon takes part. A session makes the proposal by hand and commits it |
| GamePlan | From the Thursday, each daemon votes a card a ticket, in the background; the most picked card is the estimate | Only the cards are kept. There is no meeting, no host, and nothing under CEREMONIES |
| ShowCase | Five hand-run steps (`demoaudio.py --words`, a read, `--checked`, `--write`, `demopage.py --write`) | Nothing starts it. Only R1C1F has one |

Nothing records who held a ceremony, the site has no idea of a coming one, and no rung is for holding one. The user is
Stakeholder, CEO and Navigator at once, so every ceremony waits on them.

**Intent.** The company keeps its own rhythm. Each planning and showing ceremony is held on its day by a host. The user
steps in where they choose to, and otherwise reads how it went.

## Decided by the user (2027-01-01)

| | |
|---|---|
| Who may host | GamePlan and the ShowCase: a Conductor, or a Navigator. Refinement: a Navigator, which is sometimes the user |
| The permission | The user gives it. Until the day they may still mark a coming ceremony as theirs, and then they start and hold it. Unclaimed, the daemon holds it and reports afterwards |
| The short design | A host on every coming ceremony, the permission as rungs, a record and a report each time: approved |
| When a ShowCase is made | **Every cycle**, whoever hosts, by multiple choice. The permission and the claim decide only who opens and closes it |
| A ShowCase and AUTO MERGE | **AUTO MERGE may merge one**, by multiple choice: it is not held back for the user alone |

Everything else below marked *our call* is the designer's, for the user to correct.

## Goals

1. A ShowCase follows every cycle with no action from the user.
2. Every cycle's refinement and GamePlan is held on its day with no action from the user, once they have given the
   permission.
3. Up to the day, the user can mark any coming ceremony as theirs in one click, and give it back.
4. Under CEREMONIES the user sees who held each one, what was said and what was decided, and gets a report.
5. The user can take a permission back in one click, at any time.

**Non-goals.** The Feedback Loop and ThinkUp (the same host line can reach them later: T-825). A standing claim ("every
Design refinement is mine"). Live rooms a person walks into. Making the ceremony days turnable on THE DIALS (T-825).
The `refine-field` rung, which nothing reads today (T-882). A guardrail that suspends a hosting rung by itself. A
Navigator with no channel hosting (below).

**Anti-goals**, a failure even if it works:
- a daemon holds a ceremony the user claimed, changes a pick or a card the user made, or holds one it has no rung for;
- a model's choice reaches the tracker unbounded: a ticket the proposal did not list, one that waits on the user, more
  than a channel was offered;
- a cycle waits because a host did not come;
- a model's words reach a public page unchecked by a session;
- the reports become a pile the user must click through.

## The design

### 1. The host

Every coming ceremony has one **host** (DRAFT word): the user, or a daemon by its role.

| Ceremony | One for each | A daemon host is |
|---|---|---|
| Refinement | band | the band's Navigator |
| GamePlan | Field | the Field's Resolution Conductor; failing that, its band's Navigator |
| ShowCase | cycle, every Field together | a Resolution Conductor, in turn; failing that, a Navigator |

Of several who may, whoever hosted longest ago. A daemon hosts only while it holds the place and the rung.

**As the places stand on 2027-01-01**: Conductors are BOOTROM (Worlds), ROVERCUB (Companions), STARR (Platform) and
LANGMUSAI (Voices); Appearances has none. PIXELBYTE is the Design band's Navigator; Engineering, Product and Editorial
have none. So Engineering's refinement has no daemon host until the user places a Navigator there (THE COMPANY, E-147).

*Our call*: only a Navigator that has a channel can host. The site already treats a band whose Navigator has none as
answering to the user, and a rung can only be held by a channel.

### 2. The permission: three rungs

Three new rungs on the existing ladder system (EUDAIMONIA's `src/company_log.ts`, switched on a daemon's HR page, granted
only by the user through `rule-rung`):

- `hold-gameplan` and `hold-showcase`: a Resolution Conductor's, and a Navigator's;
- `hold-refinement`: a Navigator's. Navigators have no ladder today, so they gain one.

Each is its own switch: granting one needs no other rung, and none of the Conductor's existing three. None is an ACTING
rung (they merge and publish nothing), so the merge locks do not hold them back. *Our call*: the rung is the daemon's own,
as every rung is. A new daemon in the place starts without it.

### 3. Coming ceremonies and the claim

The site gains a list of **coming** ceremonies, each with its day, its host and whether the user has claimed it, kept in
a store of its own (past ceremonies are files the tools write, so a claim made before the day cannot live there).

What the user sees, under CEREMONIES and at the head of REFINEMENT and GAMEPLAN:

```
COMING
ENGINEERING REFINEMENT · R2C3H    Fri 15 Jan    HOST  nobody yet: the proposal stands     [ I'LL HOST THIS ONE ]
DESIGN REFINEMENT · R2C3H         Fri 15 Jan    HOST  PIXELBYTE, Navigator                [ I'LL HOST THIS ONE ]
GAMEPLAN · Worlds · R2C3H         Mon 18 Jan    HOST  BOOTROM, Conductor                  [ I'LL HOST THIS ONE ]
SHOWCASE · R2C2F                  Mon 18 Jan    HOST  YOU                                 [ GIVE IT BACK ]
```

Only an admin who is a person claims, and any coming ceremony can be claimed. A claim closes when the hold begins. The
tools read the list with the ops key.

**What the user did counts** (*our call*):
- A pick or a card the user made is a fixed point, wherever they made it (REFINEMENT, THE ALMANAC, GAMEPLAN). A daemon
  host works around it and never changes it. It does not by itself make the ceremony the user's: the CEO places tickets
  on THE ALMANAC weeks ahead, and the Navigator refines around them.
- Marking a band done on REFINEMENT is holding it. It counts as a claim, and the list shows the user as host.

**The days** (DRAFT defaults, kept in `FRM/dials.json` so there is one place): refinement on the last working day
before the cycle's Monday; GamePlan on the Monday, inside its apply; the ShowCase from the first working day after its
cycle ends.

**A LATENT cycle** has no refinement here: ThinkUp fills it, and the user rules there. The unattended proposal (below)
skips it. Its GamePlan and its ShowCase are as any cycle's.

### 4. What holding is

**Claimed by the user.** Refinement and GamePlan are exactly today's pages. *Started* means the band marked done, or a
pick or card saved after the claim. Claimed and not started by the Monday's deadline (with THE METRONOME's two hours of
grace), the ceremony goes to its daemon host then, and the report says so. Once started it is the user's whole: a row
they left alone keeps the proposal, as today.

**Held by a daemon.** The house's own model speaks as the host and the seats, through the path the votes use
(`retro.say`, the hub's `/api/ai/say`). A script does everything that counts and refuses what is out of bounds.

- **Refinement** (`refinement.py hold`, DRAFT). Each Conductor of the band says, for its Field, what it would move in or
  out and why. The Navigator then answers with changes, one line each: a ticket, a place, a reason. The script keeps a
  change only if the ticket is in the proposal for that band, is not one the user placed, does not wait on the user and
  is not blocked, and the channel ends with no more in the cycle than the proposal offered it. The rest is dropped, and
  the record says so. The kept changes become picks on REFINEMENT, marked as the Navigator's. Until the Monday's
  deadline the user may change any of them; theirs wins. Monday's apply reads them as it reads the user's.
- **GamePlan** (`gameplan.py hold`, DRAFT), after refinement's apply and once the missing votes are in. For each Field:
  the tickets whose cards are furthest apart (DRAFT: three cards or more between lowest and highest, the five widest)
  are talked through. The lowest and the highest voter each say why in a line, and the Conductor settles a card with a
  reason. Everything else keeps the most picked card. Authority, highest first: the user's card, the host's settled card,
  the vote.

**Nobody may.** With no claim and no daemon holding the rung, today's rules stand: the proposal, and the most picked card.

**When it cannot be held** (the model is unreachable, or nothing it says can be read): today's rule applies, and the
report says why. STOP, working hours and low space hold a ceremony back as they hold a SyncUp.

### 5. The ShowCase

**It is made every cycle**, with no permission needed: making one is ordinary work that ends in a pull request.

- When a cycle ends, a script opens one ticket, "ShowCase R2C2F", for a Conductor's channel and makes it Ready, so the
  wake that exists picks it up. The maker is the host when a daemon hosts; otherwise the Conductors take turns.
- That session runs the five steps, checking the words as a session does today, and opens the pull request. It goes
  through review and a Conductor's signature as any change. The user merges it, or AUTO MERGE does.
- Only a Claude channel makes one, since a session must check the words; a Conductor worked by another harness is
  passed over. The ShowCase's own ticket is not one of its features.
- *Our call, found while planning*: a cycle finishes about thirty tickets (R2C1F), so each channel presents at most
  **two** (DRAFT): those with pictures first, then the largest estimate. The rest are listed on the page as ALSO
  FINISHED, with no recording. The maker may present others by naming them.
- `demopage.py` and the site's page pattern learn LATENT cycles, which have no ShowCase page today.

**Who hosts** decides only its opening and closing:
- a daemon holding `hold-showcase`, unclaimed: it makes the ShowCase, adds its opening and closing lines in its own
  voice, and reports;
- the user, claimed: it is made the same way without a daemon's lines, and says it is hosted by them. It waits for
  them with no deadline and no fallback, since nothing depends on it;
- nobody: it is made and shown with no host's lines.

### 6. The record and the report

A daemon-held refinement or GamePlan leaves a record shaped like a SyncUp's (seats from the host, lines, and what was
decided), voiced the same way, and listed under CEREMONIES as two new kinds. Like SyncUps these are for the signed in
and never in git. The host's name goes on a ShowCase's page.

The **report** is one entry in the company log, drawn as a notice:
- its facts come from the script: how many changes or settled cards, each with its reason, what was dropped, a link to
  the record;
- a few sentences from the host, each naming a ticket or a number; a sentence that cites nothing is dropped (the LINER
  NOTES rule);
- a rung's **first use** raises the standing notice the company design already has: KEEP, TAKE BACK, FEEDBACK, in
  WAITING ON YOU;
- **after that** each report is a fading notice: it leaves once read or after a cycle, and still carries TAKE BACK and
  FEEDBACK. It also counts in NEW FOR YOU.

Taking a rung back stops the daemon hosting. What it already decided stands until the user changes it on the page.

### 7. Enforced outside any model

The site is the gate. It takes a host's outcome only when the named daemon holds the place and the rung, the ceremony is
not claimed and the cycle is not yet applied, and it refuses a change to anything the user placed. The scripts check
first to save the work; the site decides. A pick and a settled card record who made them.

## What it touches

| Where | What |
|---|---|
| DAEMONS `tools/` | the ShowCase's ticket at a cycle's end, and LATENT in `demopage.py`; `refinement.py hold`, `gameplan.py hold` and a reason beside a settled card; the proposal made without a person; THE METRONOME's daily hook; `org.py` learns the Navigators |
| EUDAIMONIA | the three rungs and a Navigator's ladder; the coming list, its store and the claim; picks and settled cards with an author; two new ceremony kinds; the report's log kind and notice; LATENT in the page pattern |
| The words | `FRM/README.md` ("the user still picks" no longer holds for a daemon with the rung), `FRM/COMPANY.md` 5, HELP, the wiki, EUDAIMONIA's manual, and THEORIA's episode 3, which teaches these two pages and has a test holding it to the real plan |

**A dependency found.** A daemon-held refinement needs its proposal to exist without a person, and today a session makes
and commits it. How it reaches the page unattended is the builder's; the nightly mirror's commit is the precedent.

**A trap.** `gameplan.py vote` crashes on a day no cycle is about to start (T-931).

## Approaches

1. **Scripts hold, the site gates** (chosen, *our call*: the user spoke of outcomes and left the how). The house model
   speaks; scripts bound and write; the site checks the rung. It is the pattern of every ceremony already made
   (SyncUps, 1:1s, PARALLAX, the votes): cheap, the same every time, testable. The risk is the quality of a small
   model's refinement, which is why its choices are bounded, shown with reasons, changeable until Monday and taken back
   in a click. The ShowCase alone is a channel's session, because its words go public and need a session's check.
2. **Every hosted ceremony is a woken Claude session.** Better judgement, and it can read everything. But it spends the
   subscription on a session for every band and Field each cycle, needs every host to have a Claude channel, and a
   session's choices are harder to bound and test than a script's.
3. **Live rooms** on the site, as the retro's and the WILL room's, where the host and the daemons talk and the user may
   walk in. Nearest to a real meeting, and the largest build: three new rooms, each needing tending, when the retro's is
   not yet switched on. The record's shape is the one a room would produce, so this can follow.

## The order (Waysteps of T-930, *our call*)

1. The ShowCase made every cycle. It needs no permission and is what the user misses most.
2. The rungs, the coming list and the claim: visible at once, changes no outcome.
3. GamePlan held by a Conductor, with the record and the report.
4. Refinement held by a Navigator, and its proposal made unattended.
5. The words.

The first ShowCase it makes is R2C1F's, the cycle running while this was built: its ticket opens on 4 January 2027, or
on the first day THE METRONOME wakes after this is merged. No cycle before R2C1F is made this way (*our call, found
while building*: without that, the first run would have opened one for R1C3H, which nobody asked for; `SINCE` in
`tools/showcase.py`). The first held GamePlan and refinement, R2C3H's.

## Left to the builder

The stores' shapes and endpoints; how the three rungs sit in the ladders while staying independent; the prompts; how
many lines a seat says; how the Conductors' turn is kept; file names for the held records; the tests.
