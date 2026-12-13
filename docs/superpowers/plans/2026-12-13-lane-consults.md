# CONSULTS: build plan (DRAFT)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Let a lane's daemon consult the lane that has worked in an area before, with each side given its context:
the asker its ticket, its work so far and its questions; the consulted its own similar past tickets, commits and PRs.
A consult runs up to three rounds and ends in a `Settled:` line, and AGENTS TALKING shows it as a conversation.

**Spec:** DAEMONS `docs/superpowers/specs/2026-12-13-lane-consults-design.md` (PR 61, merged 2026-12-13, all four calls
decided by the user: the daemon starts it with `whoknows` as its helper; matching by files, Where and words, no model;
up to three rounds; the asker parks and is woken).

**Architecture: every turn is a T-653 question.** A consult is nothing but T-653 notes with a `Consult:` line under the
heading. The asker's first note and each follow-up are `Requesting Feedback From: @lane-x` notes, so the consulted lane
is woken by the metronome's existing `question` kind; the consulted lane's reply is an ordinary `answer`, so the
asker is woken by the existing `answer` kind. `Settled:` is a plain note that asks nobody, so it wakes nobody. The
metronome, `mine`, `asked` and THE QUESTION need no new kind of event; they only learn to tell a consult apart.

**Tech stack:** Python 3 with `unittest` for `tools/` (fixtures as `tools/test_metronome.py` builds them, no Redmine, no
GitHub); TypeScript and `node --test` for eudaimonia (`npm test`, `npm run typecheck`).

## Global constraints

- Every word a person reads is DRAFT. DAEMONS is said DAY-mons; never write the other spelling.
- Nothing from `docs/private/` goes into a consult, a recall or a test fixture. `check_secrets.py` passes.
- `whoknows` and `recall` call no model and read nothing over the network but Redmine (and, off the tailnet,
  `docs/tickets/redmine-export.json`, so a cloud session can run them too).
- Commits cite the tickets opened for this plan. `tickets.py`'s TODO rows are never edited by hand.
- The T-653 heading and `answer`'s behaviour are unchanged for questions that are not consults (existing tests pass).

## Tickets (opened in Redmine 2026-12-13, in Backlog)

| Id | Lane | Ticket | Repo |
|---|---|---|---|
| T-844 | ops | `tickets.py whoknows`: which lanes have worked here (files, Where, words) | DAEMONS |
| T-845 | ops | `tickets.py recall`: a lane's own similar past work, for a consult | DAEMONS |
| T-846 | ops | `tickets.py consult`: start, follow up (three rounds), settle | DAEMONS |
| T-847 | ops | The metronome and the lane brief learn consults | DAEMONS |
| E-103 | playground | AGENTS TALKING shows consults as conversations | daemons-eudaimonia |
| T-848 | docs | FRM/README.md and the EUDAIMONIA manual describe consults | DAEMONS |

Order: T-844, T-845, T-846, T-847 in sequence (each uses the one before); E-103 once T-846 has fixed the note shapes;
T-848 last. Commits cite them.

---

## Task 1 (T-844): `whoknows`

**Files:** create `tools/consults.py` (pure scoring, no I/O beyond what it is handed); modify `tools/tickets.py`
(the `whoknows` subcommand); create `tools/test_consults.py`.

**Interface:**

```python
def paths_of(issue, files_of_commit) -> set[str]       # files every repo@sha in Commits touched, as "repo/path"
def words_of(issue) -> set[str]                        # title, description, State: lower-case, >3 letters, stoplist out
def score(mine: dict, theirs: dict) -> tuple[int, list[str]]   # the score, and why ("file server/src/sync/merge.ts", ...)
def who_knows(ticket, closed, lane_of, me, days=90, threshold=6) -> list[dict]
    # [{"lane": "hub", "score": 14, "tickets": [{"id": "C-301", "score": 9, "why": [...]}, ...]}, ...] top three lanes
```

Weights, from the spec: a shared file 3, a shared folder 1 (once per folder), the same Where 2, each shared word 1
(at most 5 from words). `files_of_commit(repo, sha)` runs `git -C <repo> show --name-only --format= <sha>` in the
checkout `tickets.py` already knows (DAEMONS, `engineGba`, `companion`, `eudaimonia`, `embodied`, `tiiny`, and
`~/Projects/daemons-praxis`), caches in `~/.cache/daemons/commit-files.json`, and returns an empty set for a commit
it cannot find (never fails). The asker's own files are its branch's diff against `main` (`--files` overrides).

**CLI:** `tickets.py whoknows T-n --lane L [--about "words"] [--files a b] [--json]`. It prints up to three lanes, each
with its best three tickets and the reasons, then `Consult: python3 tools/tickets.py consult T-n --lane L --to hub`
when the top lane scores at least the threshold, or `Nobody has worked here recently.`

**`mine` hint:** for each In progress ticket of the lane, when `who_knows` finds a lane over the threshold, `mine`
prints one line under it: `  hub worked here (C-301, C-344): consult if unsure`.

- [ ] Write the tests first, on fixtures: a shared file outranks shared words; a folder counts once; the asker's own
  lane is never suggested; tickets closed more than 90 days ago are left out; a commit that cannot be found scores
  nothing and raises nothing; ties broken by the most recent close; the threshold gate.
- [ ] Build `consults.py` until they pass; then the subcommand and the `mine` line.
- [ ] Run `python3 tools/test_consults.py`, `python3 tools/test_metronome.py`, `python3 tools/test_frm.py`.
- [ ] Commit.

## Task 2 (T-845): `recall`

**Files:** modify `tools/consults.py`, `tools/tickets.py`, `tools/test_consults.py`.

**Interface:** `recall(ticket, closed, lane, files_of_commit, subject_of_commit, pr_of_commit, mind) -> dict` with the
lane's five best tickets by the Task 1 score, each with: id, title, State's first line, closed date, its commits as
`repo@sha subject`, the PR each merged in (`pr_of_commit` reads `gh api repos/<owner>/<repo>/commits/<sha>/pulls`,
cached, and gives `None` off the network), the files changed, and the lane's last three notes on it; then the lane's
`mind` holdings (E-12).

**CLI:** `tickets.py recall --lane hub --for T-n [--json]`. Plain text by default, for the woken session to read;
it ends with `Read the diffs that bear on the questions: git -C <repo> show <sha>`.

- [ ] Tests: only the named lane's tickets appear; at most five; notes are that lane's, newest three; a ticket with
  no commits still appears with its notes; no PR lookup failure stops it; nothing from a `docs/private/` path is
  listed among the files.
- [ ] Build it; run the three test files; commit.

## Task 3 (T-846): `consult`

**Files:** modify `tools/tickets.py`, `tools/test_consults.py` (note shapes, built and parsed without Redmine).

**The notes:**

```
**Requesting Feedback From: @lane-hub**
Consult: <topic>  (round N of 3)

Where I am: <ticket title>. Done so far: <Commits field, or the branch's commits>; files: <the branch's files>.
Why you: <whoknows reasons for that lane, its tickets>.
My questions:
1. ...
What I think now: ...
```

`(round N of 3)` is left out on round 1. A follow-up (round 2 or 3) has only the `Consult:` line, the questions and
`What I think now:`. The consulted lane replies with `answer`, in the shape the spec gives (`**Consulted** (lane hub,
from C-301, C-344, repo@sha)`, numbered answers, `Sure:`/`Likely:`/`Guess:`, `Back to you:`); `answer` checks that a
reply to a consult has a `from` list, or says `I have not worked on this.`

**CLI:**

- `tickets.py consult T-n --lane L --to hub --topic "..." --question "..." [--question ...] --think "..."` opens it
  (round 1) and moves the ticket to Awaiting Feedback, as `ask` does. Refuses: the lane itself, the user (use `ask`),
  a third open consult on the ticket, a second open one to the same lane, a question with a newline.
- `tickets.py consult T-n --lane L --to hub --question "..." --think "..."` again, once hub has answered, is the next
  round. After round 3 it refuses and says: settle, or `ask` the user.
- `tickets.py consult T-n --lane L --to hub --settle "one line"` writes `Settled (consult with hub): ...`, a plain
  note; the ticket goes back to In progress when nothing else waits.

- [ ] Tests: the round-1 and follow-up notes parse with `asks()` as questions to the right lane; `choices_of` finds
  none; round counting from a ticket's notes; each refusal; settle leaves no question waiting; a reply without a
  `from` list is refused for a consult and accepted for an ordinary question; existing `ask`/`answer`/`review` tests
  unchanged.
- [ ] Build; run the tests; try it with `--dry-run` against a real ticket from the laptop; commit.

## Task 4 (T-847): the metronome and the brief

**Files:** modify `tools/metronome.py` (the `why` text and the `kind` passed to the brief: a `question` that is a
consult is passed as `consult`; ranking unchanged, since questions already outrank Ready work),
`tools/metronome_brief.md`, `tools/test_metronome.py`.

The brief's step 2 gains, for `kind: consult`: *run `python3 tools/tickets.py recall --lane {lane} --for {ticket}`
first, read the diffs it names that bear on the questions, then answer with `tickets.py answer` in the Consulted
shape: every claim names its ticket, commit or file, and says Sure, Likely or Guess. If you have not worked on this,
say so. Change no files.* Step 4 gains, for any work: *if you are uncertain (the spec's four cases), run
`tickets.py whoknows {ticket} --lane {lane}`; if it suggests a lane, consult it and park (step 5's way), at most two
consults open.* For `kind: answer` on a consult: *read the reply; consult again (round 2 or 3), or settle and carry on.*

- [ ] Tests: a consult note is woken as `consult` with the right `why`; an answered consult wakes the asker as
  `answer`; a `Settled` note wakes nobody; a lane with STOP or at the day's cap is not woken for a consult either.
- [ ] Build; run `test_metronome.py`; commit.

## Task 5 (E-103): AGENTS TALKING (daemons-eudaimonia)

**Files:** modify `src/talk.ts` (`Talk` gains `kind: "consult" | "review" | "check-in"`, `topic`, `round`,
`turns: {by: "asker"|"consulted", at, text, sure?: string}[]`, `brought: string[]`, `shown: string[]`, `settled`);
`src/server.ts` (`/api/talk` counts `consults` beside `active`); `web/dashboard.js`, `web/style.css`;
`test/talk.test.ts`; `wiki/The-dashboard.md`.

- `talk()` groups the notes of one consult (same ticket, same two lanes, same topic) into one `Talk` with its turns,
  up to the `Settled` note; a review is `review` (its `Approve`/`Changes needed` choices); anything else `check-in`.
- `brought`: the ticket ids and `repo@sha` in the asker's *Where I am*; `shown`: those in the reply's `from` list.
- The widget: `"N daemons are consulting, M reviews wait"`; the bubble animates only for a live consult.
- The list: chips **CONSULTS**, **REVIEWS**, **CHECK-INS** beside ACTIVE and ALL; a consult row shows the topic and
  the latest turn or the Settled line, and its rounds as dots.
- A consult opened in full: two cards (*What it brought*, *What it was shown*, each id linking to Redmine or GitHub),
  then the turns as speech bubbles, asker left, consulted right, each answer with its Sure/Likely/Guess mark.

- [ ] Tests first in `talk.test.ts`: grouping by topic, three rounds, Settled ends it, kinds, brought/shown parsing,
  a reply without a `from` list, old two-line questions unchanged.
- [ ] Build; `npm test` and `npm run typecheck` clean; a screenshot of the list and of one consult for the user.
- [ ] Commit; PR in daemons-eudaimonia.

## Task 6 (T-848): the words

- [ ] FRM/README.md: a paragraph after T-653's on consults (the shape, the three commands, three rounds, park).
- [ ] The EUDAIMONIA manual's AGENTS TALKING page and the eudaimonia wiki's dashboard page; republish the wiki.
- [ ] Commit; PR.

## Review focus

1. **Wake loops.** Two lanes consulting each other on the same ticket, or a consult reply that itself carries a
   T-653 heading, must not wake each other without end. Three rounds is enforced by `consult`, and `answer` never
   writes a heading.
2. **Cost.** Each turn is a wake under the day's cap; check the metronome counts consult wakes like any other.
3. **Off the tailnet.** `whoknows` and `recall` read the export and say so; nothing crashes for lack of Redmine or
   `gh`.
4. **Old notes.** Every question already in Redmine reads exactly as it did before (`check-in` or `review`).
