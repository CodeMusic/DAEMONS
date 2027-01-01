# THE DIALS (DRAFT: T-786, T-825; the user, 2026-12-07; its page first)

How we work, as settings on one page of EUDAIMONIA. A person turns them there. In a 🪉 Fine-Tuning the daemons may agree to
turn **one to four** of them, and no more, so that it can be seen what worked.

## What the user decided

- The agents may change dials in a Fine-Tuning; they may also think of **a new dial**, which the user approves, and which
  then **just works**.
- ShowCase is always unified, so it is not a dial.
- The shape of a Revolution, which retro follows which cycle, and whether retros and PowerUp++ are unified are all dials.

## The year (the user, 2026-12-07)

| | Weeks |
|---|---|
| A Revolution | 6 |
| A **Quarterly Harvest** (a quarter): two Revolutions | 12 |
| Four Quarterly Harvests | 48 |
| Two spare cycles of two weeks, about six months apart: after the fourth Revolution and after the eighth | 4 |
| **The year** | **52** |

**One of the two spare cycles is always LATENT.** The other is a dial: LATENT too, or a Forward cycle when there is more to
build, or a Horizon cycle when there is more to polish (documentation, tech debt, bugs, refactoring). It is decided in a
Fine-Tuning or a PowerUp++. If the year's first spare cycle was not LATENT, its second is, wherever the dial stands. *The first year's Revolution 1 was three weeks, so that year is three weeks short.*

## How a new dial can just work

There are two kinds, and they look the same on the page:

- **A wired dial** is read by a script: the shape of a Revolution by `tickets.py`, the retro's rhythm by `retro.py`.
- **A spoken dial** is a sentence for each of its values, put in every daemon's brief when it wakes. "Split any ticket
  carried over twice" needs no code. Every new dial begins as one, so it works the moment it is approved. If it turns out
  to need code, that is a ticket.

## The first dials

Starred ones are new ideas, kept by the user (2026-12-07).

| Dial | Starts at | May be |
|---|---|---|
| **Rhythm** | | |
| The shape of a Revolution | F2 F2 H2 | Forward (F) and Horizon (H) cycles of one or two weeks, in any order, six weeks in all, at least one Horizon (or no Fine-Tuning would follow) and never more Horizon than Forward |
| The year's two spare cycles | both LATENT | one LATENT, and the other LATENT, Forward or Horizon, either way round |
| **Ceremonies** | | |
| Retros | every cycle (🕹️ LevelUp++ after a Forward, 🪉 Fine-Tuning after a Horizon) | or one a Revolution, both together 🕹️🪉 |
| Retros are held | by each Field | or unified |
| 🔋 PowerUp++ | in Forward cycles | every cycle, or off |
| 🔋 PowerUp++ is held | by each Field | or unified |
| * Eyes on a ticket in PowerUp++ | 1 | 1 to 3 |
| * 🍄 ExtraLife++ is called | when the live site or a release breaks | also for any bug that comes back; only by hand |
| **Work** | | |
| New tickets a channel, each week of a cycle | 6 | 1 to 10 |
| * Tickets a channel works at once | 2 | 1 to 4 |
| Posts a cycle for the blog | 1 | 0 to 3 |
| * A ticket carried over twice | is split | is split, is dropped to the backlog, or stays |
| * A Forward cycle's room for bugs | 20% | 0 to 50% |
| Reviewers of a change (only a person turns it) | 2 | 1 to 3 |
| **Daemons** | | |
| * Feelings follow a daemon back to work for | as in the game | half as long, or twice |
| Hands up at once in the Unified Field | 4 | 1 to 6 |
| **CALLOW SCHOOL** (the daemon apps, stage 4; only a person turns them) | | |
| New courses a member may start, each week | 2 | 0 to 7 |
| Times a member may ask for a syllabus again, each day | 10 | 1 to 30 |

## The rules

1. A change takes hold at the next cycle; the shape of a Revolution at the next Revolution.
2. Each change is kept with who made it, what it was, and why. The next Fine-Tuning says whether it helped, and keeps it or
   turns it back.
3. Only a person turns: who leads a ceremony, what checks the daemons (the reviewers of a change, the
   cap on D-Mails, which HR keeps), what they may do alone (their rungs, THE METRONOME), money,
   publishing, merging, STOP, security, and these rules. No daemon's dial, wired or spoken, may reach them.
4. If the page cannot be reached, a script uses the last value it read, and before that the starting value.
   `tools/dials.py` does this for every script; run it to see each dial's value.
5. **Held by each Field** (THE COMMONS, d-Suite 6.3, DRAFT): a dial marked `byField` in `FRM/dials.json` may be set by a
   Field's own CHARTER, a DIAL line passed at its COMMONS; read for that Field it wins over the company's value. Today:
   retros, PowerUp++, eyes on a ticket, tickets at once, a ticket carried over twice, and how long feelings follow. Rule 3
   holds: no Field may hold a dial only a person turns.

## Where it is kept

| | | |
|---|---|---|
| **A. A list here, values on the site** *(proposed)* | `FRM/dials.json` names the wired dials and what each may be; EUDAIMONIA keeps the values, the spoken dials and the history, and answers `GET /api/dials` | A page to turn them on, history kept, guarded by sign-in. Scripts must ask the site |
| B. All in this repository | Every turn is a commit | The simplest to read; but each turn needs a pull request, which is slow in a ceremony |
| C. In PRAXIS, as tickets are | One more space | Right once the tickets have moved (E-11); too early today. A can move there later |

## In order

1. The list, the page and its history, with a person turning the dials.
2. The scripts read them: the shape of a Revolution, then the retros' rhythm, then the rest.
3. Spoken dials in the daemons' briefs.
4. Fine-Tuning turns them, one to four at a time, and proposes new ones.
