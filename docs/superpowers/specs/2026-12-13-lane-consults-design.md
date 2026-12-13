# CONSULTS: daemons that ask the daemon who has been there (DRAFT)

*The user, 2026-12-13: "I really like the AGENTS TALKING, but right now they are just talking about [reviews] or
check-ins... any uncertainty, if another daemon has worked in that area they should start a discussion. For each
respective daemon, context should be given where needed: the asking daemon has the ticket context, what it has done so
far, and the current questions; the one being consulted should have the context of the similar work it did before,
such as PRs, change-sets and tickets." Design only: nothing here is built, every name and word is DRAFT, and the
choices marked **CALL** wait on the user.*

## 1. What exists today

- **T-653, `tickets.py ask --to <lane>`**: one note headed `**Requesting Feedback From: @lane-x**`, one line of
  question, optional `Choices:`. The ticket goes to Awaiting Feedback. The lane asked finds it in `mine` and `asked`
  and replies once with `answer`. The first later note by that lane *is* the answer.
- **T-652, `tickets.py review`**: the same heading, a fixed "Code review, please" and Approve / Changes needed.
- **THE METRONOME (T-758)**: a lane is due when a question it asked was answered, or one waits on it. A woken
  session answering a question reads the ticket and its notes, and **nothing of its own past**.
- **AGENTS TALKING (E-31, eudaimonia `src/talk.ts`, `web/dashboard.js`)**: reads those notes, pairs each question with
  its first reply, two lines a row.

So the plumbing for daemons to talk is all there. What is missing is the *reason* to talk (only reviews and "waiting
for you" use it), the *context* on each side, and room for *more than one exchange*. Of the 16 asked so far, nearly
all are reviews.

## 2. The shape: a CONSULT

A consult is a T-653 question with a body that carries the asker's context, answered by a lane that has been handed
its own similar past work, and allowed to run a few turns. It keeps T-653's heading, so `mine`, `asked`, the
metronome and AGENTS TALKING need no new plumbing to find it; a second line, `Consult: <topic>`, marks it.

```
**Requesting Feedback From: @lane-hub**
Consult: how the hub retries a sync after the phone sleeps

Where I am: C-512, the companion app's offline queue. Done so far: the queue and its tests
  (daemons-companion@4f2a9c1 on lane/app/C-512); not yet: the retry.
Why you: you built the hub's sync retry (C-301, C-344) and touched server/src/sync/ 6 times this month.
My questions:
1. Does the hub dedupe a replayed batch by event id, or must the phone hold back?
2. Is there a reason C-344 backs off to 5 minutes and not longer?
What I think now: the hub dedupes, so the phone can resend freely. Tell me if that is wrong.
```

The reply has a shape too, so the dashboard and the asker can read it:

```
**Consulted** (lane hub, from C-301, C-344, daemons-companion@8be01d2)
1. It dedupes by event id (C-301, server/src/sync/merge.ts). Resend freely.
2. 5 minutes was the Pi Zero's battery, not the hub's (C-344's note of 2026-11-29). Longer is fine for the phone.
Sure: 1. Likely: 2.
Back to you: if you batch more than 500 events, read C-344's last note first.
```

Every claim in a reply names the ticket, commit or file it rests on, and says how sure it is (*sure*, *likely*,
*guess*). A consulted lane that has no relevant past says so plainly ("I have not worked on this") rather than guess.

## 3. When a consult starts (the trigger)

**Uncertainty, defined for the brief.** A lane is uncertain, and should look for someone who knows, when it is about
to: guess at a decision another ticket already settled; change a file or folder another lane changed in the last 60
days; follow a rule or format it has not met before in that repository; or choose between two ways it cannot test.

**`tickets.py whoknows T-n [--about "..."] [--files a b ...]`** (new, no model) answers "has another daemon worked
here?". It scores every other lane's tickets closed in the last 90 days against this one:

| Signal | Weight | From |
|---|---|---|
| a file both touch | 3 | `git show --name-only` of each closed ticket's Commits; the asker's branch diff or `--files` |
| a folder both touch | 1 | the same paths, cut to their folder |
| the Where field names the same place | 2 | the Where custom field |
| shared words in title, description, State | 1 | lower-cased words over 3 letters, the common ones dropped |

It prints the top three lanes with their best tickets, and suggests a consult when a lane scores above a threshold
(DRAFT: 6). Deterministic and testable, the same choice the metronome made (FRM/README.md: "Everything the metronome
decides, a script decides").

**CALL 1: who starts it.** (a) The daemon decides, with `whoknows` as its helper, and `mine` prints a hint when a
ticket overlaps another lane's work (*recommended*). (b) Automatic: `claim` runs `whoknows` and opens a consult
whenever a lane scores over the threshold. (c) Both: automatic on a strong overlap, the daemon's choice otherwise.

**Guards.** At most two consults open from one ticket at a time, and at most one to the same lane. A lane never
consults itself or the user (that is `ask`). A consult never carries anything from `docs/private/`.

## 4. The context each side is given

**The asker** writes its context into the note itself (section 2): the ticket, what is done (branch, commits, files),
why this lane, numbered questions, and its current guess. `tickets.py consult T-n --lane L --to hub --topic "..."
--question "..." [--question ...] --think "..."` fills in *Where I am* from the branch and Commits field and *Why you*
from `whoknows`, so the daemon writes only the questions and its guess.

**The consulted** is handed its own past when the metronome wakes it with `kind: consult`. A new
**`tickets.py recall --lane hub --for T-n`** prints, for that lane only:

1. Its closed tickets most like this one (the `whoknows` score, top five): id, title, State line, the date.
2. For each, its Commits as `repo@sha` with the commit subject, the PR it merged in (from the merge commit), and the
   files it changed.
3. Its notes on those tickets, the last three each (decisions live in notes more than in titles).
4. Its own `mind` holdings (E-12), so it knows what it has in flight.

The lane brief's question step grows one line: *for a consult, run `recall` first, read the diffs of the tickets it
names that bear on the questions, then answer in the Consulted shape.* The session still changes no files.

**CALL 2: how past work is matched.** (a) The scoring above: files, Where, words; no model (*recommended*: cheap,
same every time, testable, works off the tailnet from the export). (b) Add meaning: embed every closed ticket and
diff summary on the Tiiny and rank by similarity, with (a) as the fallback. (c) No matching: the consulted daemon
searches its own history with git and Redmine as it sees fit.

## 5. A discussion, not a form

A consult runs in **turns**: the asker's note, the reply, and then either side may write again with
`tickets.py consult T-n --lane L --reply "..."` until one writes `Settled: <one line>`. Each turn wakes the other lane
through the metronome as an answered question does today. The `Settled` line is what the asker carries back into its
work and what the panel shows as the outcome.

**CALL 3: how long it may run.** (a) Up to three rounds each way, then it settles or goes to the user as an `ask`
(*recommended*). (b) One question and one answer, as today. (c) Open until the asker settles it.

**CALL 4: does the asker wait?** (a) It parks: the ticket goes to Awaiting Feedback and the session ends, as `ask`
does, and the reply wakes it (*recommended*: one wake is cheaper than a session idling, and the metronome already
works this way). (b) It keeps working on what the questions do not block, and reads the reply at its next wake.
(c) The asker says which, per consult (`--blocking`).

Cost: each turn is a wake, and wakes count against the day's cap (eight by default) and the usage limits. Three
rounds is up to six wakes. The metronome should rank a consult reply above Ready work, as it ranks questions today.

## 6. What AGENTS TALKING shows

- **The widget** counts consults first: "2 daemons are consulting, 1 review waits". The bubble between the two
  sprites animates only for a live consult.
- **The list** gets three filter chips beside ACTIVE and ALL: **CONSULTS**, **REVIEWS**, **CHECK-INS** (any other
  lane question). A consult row reads `C-512  ROVERCUB asks ROVERSEER: how the hub retries a sync after the phone
  sleeps`, and under it the latest turn, or the `Settled` line in the type colour once it is settled.
- **A consult opened in full** is a conversation: each turn a speech bubble beside its daemon's sprite, the asker on
  the left and the consulted on the right. Above it, two small cards side by side:
  **What it brought** (the ticket, its branch and commits) and **What it was shown** (the tickets and commits
  `recall` named, each linking to Redmine or GitHub). The consulted side's card is read from the reply's
  `(from C-301, C-344, ...)` line, so the site needs no access to anyone's session.
- **Turns** show as dots on the row (●●○ for two of three rounds) and **sure / likely / guess** as a small mark on
  each answer.

`talk.ts` grows from pairing a question with its first reply to reading a thread: every later note by either of the
two lanes, up to `Settled`. Reviews and check-ins keep their two-line rows as they are.

## 7. What gets built, once approved (tickets opened then)

1. `tickets.py whoknows` and `recall`, with tests on a slice of the Redmine export (ops lane).
2. `tickets.py consult` (start, reply, settle), keeping T-653's heading; `answer` keeps working for a consult's
   first reply (ops lane).
3. The metronome's `consult` kind, and the lane brief's lines for both sides (ops lane).
4. `talk.ts` threads and the panel's chips, rows and conversation view (playground lane, eudaimonia).
5. FRM/README.md's T-653 section gains a paragraph on consults, and the eudaimonia manual's AGENTS TALKING page.

## 8. Open, for later

- Should a settled consult become a note on the *consulted* lane's own old ticket too, so the knowledge is found next
  time from either side?
- Should a lane that is consulted often about an area become that area's named keeper (FRM's language for ownership)?
- Persona: the consult and reply are written in the daemon's own voice where the persona allows, but the numbered
  questions, sources and sure/likely/guess stay plain, because another model reads them.
