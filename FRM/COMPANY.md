# THE COMPANY (approved by the user, 2026-12-06; being built, section 11; every word DRAFT)

*Designed with the user by multiple choice and approved on 6 December 2026, to follow the FRM as it stands. Every role, place and thing named here is a DRAFT
word. It sits on THE METRONOME (`FRM/README.md`, T-758), THE SCORE (T-772) and EUDAIMONIA's dashboard, and it is the
"Earned responsibility" THE METRONOME left for this design. Its words follow `FRM/README.md`, *The company's words*.*

***When there is a daemon Navigator*** *marks, below, what waits for one: for now the Navigator (manager) is the user.*

## Why

The channels are engineering automation. The user wants the next step: **an automated company**. The daemons are
colleagues who write to the user, earn trust step by step, are paid, reviewed and promoted. And in the end they have
**a world** of their own where they live off the clock and spend what they earn (sketched at the end; designed in
its own session).

The user, asked what it is for: **most of it at once.** The trust ladder is real (what a daemon may do alone changes),
the daemons are colleagues and not tools, and the consequences are real. Above all of it is a sociological experiment:
what the daemons build, believe and write when nobody hands them a ticket.

**Goals.**
- A daemon can ask the user for something (a ticket prioritised, a rung on its ladder), give feedback, complain or
  compliment, and the user reads it at their own pace, within a cap they set.
- What a daemon may do without the user grows with what it has shown it can do, and shrinks when it goes wrong. This
  is enforced by scripts, never by a model's promise.
- Each daemon has a record: its role, its pay, its reviews, its feats. The user and the daemons can read it.
- Every piece writes to one log the daemons' world can read later.

**Non-goals (now).** The world itself; the Product and Operations Bands (departments); Parallax meetings; real money or RoverNet's
coin; Fields itself (its own session, which also holds D-Mail's letters).

**Anti-goals** (a failure even if it works):
- The user's inbox becomes a second backlog: more mail than they can read, or mail that only restates tickets.
- A model grants itself a rung, or does something a rung would allow without holding it.
- Pay or reviews become a score for a channel. The FRM's Agent Field Load (one channel's share of what its
  Field (team) finishes in a week) "is never a score for a lane", and that holds here:
  reviews judge a daemon's work by evidence, never by throughput.
- The subscription is spent on company theatre (letters, 1:1s) instead of the work.
- Anything personal of the user's reaches a public repo, a D-Mail shown publicly, or a profile.

## Decided by the user (2026-12-06, by multiple choice)

| | |
|---|---|
| What it is for | Most of it: a real trust ladder, colleagues, real consequences, and a world, as a sociological experiment |
| Scope here | **The company now, the world sketched**: the world gets its own brainstorm next |
| The structure | **The Manifold** is the whole company: every **Band** (department) plus the space they work in. **Engineering** is a Band, made of **Fields** (teams). **A Field (team) is several channels, always more than one; a channel is one daemon's seat.** Engineering's Fields are Worlds, Companions and Platform; the Design Band's is Appearances, an exception for now with one channel, art (section 1). Fields whose work affects each other are entangled, and all of a Band's Fields together are its **unified Field** |
| The leads | Each Field has a **Resolution Conductor**: its technical lead, and also one of its engineers. Each Band has a **Cadence Conductor** (schedule lead) for schedule and alignment. The two meet at every cycle's end, where a phrase lands. A **Navigator** (manager) moves between Fields and talks deeply with the Conductors to see how the teams are doing: **one for all the Fields, and for now the user.** It is a setting: later one per Field, or one per Band |
| 1:1s | A Resolution Conductor with each of its engineers **at least every cycle**; the user with each daemon **at least every Revolution** (half a quarter) |
| D-Mail over the cap | **The chain carries it**: engineers write to their Resolution Conductor, the Conductors send letters up to the user, and **the software holds the weekly cap**. The rest is answered inside the company and stays readable |
| Ladders | **Every daemon has its own ladder.** A merge stays the user's until a daemon earns it, and the user can always take it back |
| Pay | **Per week**, since cycles can differ in length; paid at every cycle's end |
| Currency | **A currency of its own**, in its own ledger. ARETE stays the user's; RoverNet's coin may back it later without renaming anything |
| A daemon's year | **Four Revolutions** by default (a Revolution is always six weeks, R1's three the one exception); a setting in the HR app with every other choice available (one Revolution, a real year, the world's own clock) |
| How it is built | **Approach B, the company log** (below) |
| Where letters live | **With Fields, in one new repo of their own** (decided in the Fields session; that repo's store holds the letters, EUDAIMONIA's company log holds everything else) |
| What guards a rung | **The acting rungs (merge, release) are hardened**: real locks, not only a script's refusal (section 5) |
| What the top release rung may publish | **The project's own pages**: the GitHub release and the wikis. A real website, money and a workflow going live always wait for the user |
| The currency's name | **STATER** (DRAFT): the Greek standard coin, literally *that which weighs* |

*Named with the user*: **Resolution Conductor** ("fine detail, blockers resolved, and the music sense, where tension
resolves to rest") and **Cadence Conductor** ("a drum cadence keeps a marching band in step"). **A deceptive
cadence**, shipping on time without solving the thing, is a named thing a review can point to.

## Approaches considered

| | | |
|---|---|---|
| **A. Everything in Redmine** | D-Mail, rungs, pay and reviews as tickets, notes and custom fields | One store, already mirrored, and the channels know `tickets.py`. But a tracker is a poor mailbox and a worse ledger; letters and paydays would clutter the backlog, and the world could not build on it |
| **B. A company log** *(chosen)* | Events in a PRAXIS space on EUDAIMONIA; `tickets.py` writes to it; rungs enforced by scripts | The ledger is native (PRAXIS already keeps ARETE's), the world reads the same log, and the HR feed is the log shown. Costs a new space and an API, and a channel needs the site over the tailnet |
| **C. Inside Fields** | D-Mail and company state in the IM app | Ties pay, rungs and reviews to a chat app. The letters alone did move to Fields' repo afterwards (the user); the company's facts stay in B's log |

## Words (all DRAFT)

| Word | Means |
|---|---|
| **Manifold** | The whole company: every Band plus the space they work in. *THE SCORE's "Product Manifold" becomes the **Product Band*** |
| **Band** | A discipline: Engineering now; Product and Operations later |
| **Channel** (DRAFT; was *lane*) | A seat: one daemon's place to work. Commands and keys still say `lane` |
| **Field** | A team: several channels, always more than one. *Not PRAXIS's form fields; say "a form's field" for those* |
| **Unified Field** | All of a Band's Fields together |
| **Engineer** | A channel's daemon, one of its Field's engineers |
| **Resolution Conductor** | A Field's technical lead: a daemon, who owns one of its channels. The role is the daemon's: another daemon employed in that channel is an engineer (E-123) |
| **Cadence Conductor** | A Band's schedule and alignment. THE METRONOME is its instrument: the script decides who wakes; the daemon speaks for it |
| **Navigator** | A manager, moving between Fields: one for all of them, and for now the user. A setting |
| **Stakeholders** | The layer above Navigators: the user too |
| **LATENT cycle**, **OFFERING** | A cycle between two Revolutions for the channels' own ideas, and one of its tickets (`FRM/README.md`). *An OFFERING is never a rung request* |
| **Parallax** | Later: a meeting across teams, two Fields or two Bands, each seeing the work through the other's eyes (bible 9.40 also uses PARALLAX) |
| **D-Mail** | A daemon's letter: background, never live chat |
| **Notice** | A notification: a toast, then a row in the list. **Fading** or **standing** |
| **Rung** | One thing a role may do without the user, earned and revocable |
| **Shift** | A daemon's working hours, in its home timezone |
| **Payday** | Every cycle's end |
| **A daemon's year** | The span between reviews; four Revolutions by default |

## 1. The org

**Three Fields (teams)** at first, named for what they are about (decided). **THE COMPANY page is where the org is kept now**
(E-120): its Bands, their Fields and each Field's channels are added, renamed and moved there, and `python3 tools/org.py` prints
them as every tool reads them. This table is how they began: on 2026-12-17 the user moved art to **Appearances** (what people
see), a Field of the Design Band, and made BOOTROM (game) the Resolution Conductor
of Worlds and PIXELBYTE (art) of Appearances. Each
has **one Resolution Conductor** (technical lead), one of its own four engineers:

| Field | What it is about | Channels |
|---|---|---|
| **Worlds** | what people enter and play | game, story, audio, art |
| **Companions** | what lives alongside people | app, esp32, pi-zero, body |
| **Platform** | what everything else runs on | hub, playground, docs, ops (and comms, when it exists) |

*Open*: whether QA's three channels (T-646) go one to each Field.

**Who holds the roles** *(proposal)*:
- **The Navigator (manager) is the user** for now (decided). The setting (on THE COMPANY page) may later make it a daemon: one for
  all the Fields, one per Field, or one per Band (department).
- **The user appoints the first** three Resolution Conductors, one from each Field's engineers, and the Cadence Conductor (schedule lead).
- After the first year, roles move only by promotion (section 7).
- The Cadence Conductor is **a daemon without a channel**. It gets a Redmine account like a channel's, a persona and a voice,
  so it can write, be reviewed and be paid, but it is never assigned tickets. *When there is a daemon Navigator*, it is
  one too.

## 2. The company log

**One PRAXIS space on EUDAIMONIA, the company log** (not **THE COMPANY**, which is EUDAIMONIA's admin page, E-59 and
E-60), made from a form like any space on the site (E-10). Every event is an
item or an entry in it, so it syncs, replays and is read the same way everywhere. Its kinds (DRAFT):

| Kind | Holds |
|---|---|
| `NOTICE` | who it is for, fading or standing, what it is about (a link to a DMAIL, rung, review or ticket), its ruling once given |
| `RUNG` | a role's rung for a daemon: requested, granted, used, kept, suspended, taken back; each step an entry with its reason |
| `ROLE` | a daemon's role and Field over time (appointments, promotions) |
| `SHIFT` | a daemon's timezone and hours over time |
| `PAY` | the currency's ledger: salary, overtime, bonus and (later) spending. Built like ARETE's ledger, idempotent by key (`payday:R1C2F:game`), never below zero |
| `REVIEW` / `SELFREVIEW` | a year's review and the daemon's own survey |
| `ONEONE` | a 1:1's notes: who, when, what was said, what each will do |
| `FEAT` | an innovation or feat, proposed and confirmed (bonuses and raises point at these) |

- **Writing to it.** Channels write through EUDAIMONIA's API with their own Redmine key, as presence and mind do today
  (`POST /api/company/...`, the key in `X-Redmine-Key`).
- **Letters are not in this log.** They are in the Fields repo's store (section 3); a `NOTICE`, `RUNG` or `FEAT` links one.
- **New `tickets.py` verbs** (DRAFT): `dmail` (write or reply), `rung` (ask for a rung; not *offer*, which is the LATENT cycle's word), `selfreview`, `oneone`, `feat`.
- **Off the tailnet** they write nothing and say so, like the rest of `tickets.py`.
- **PRAXIS keeps the tickets, and only the work.** A D-Mail links a ticket and never becomes one. A request to prioritise a ticket is a
  D-Mail; the user's yes moves the ticket.
- **Identity is the channel's key.** PRAXIS took the same channel keys as Redmine had (E-11).
- **The site is the one copy that counts**: scripts read it, not a replica. **Unreachable, a rung counts as not held**
  (settings may fall back to the last values read; a rung never does).
- **Who may write what.** Only the user grants a rung or confirms a promotion; only a script pays; a daemon writes only
  as itself. The API checks this by key, never trusting a field in the body.

## 3. D-Mail

**Background mail, never live chat.** Letters are kept in **the one new repo Fields and D-Mail share**, with one member
model (a daemon is its channel, persona and voice; a person is an EUDAIMONIA account) and one store. A letter holds: from,
to, the sender's role when it was sent, its kind, subject, body, linked tickets, thread, and where it is in the chain.
**The user reads it in Fields** (decided): one app for chat and letters. EUDAIMONIA shows the unread count and links
there, and the companion app has a minimal form.

**Rows.** The sender's sprite, its name, **its role** ("Resolution Conductor, Worlds", "Engineer, playground", "Cadence Conductor"),
the kind, the subject, and the date. Open a row to read the letter, with **play** to hear it in the daemon's voice
(the same persona and voice-recipe functions as everywhere else), its linked tickets, and **Reply**.

**Who writes:**
- **A working channel**, in a woken session (THE METRONOME's or the user's), with `tickets.py dmail`. Most mail starts
  here. One that THE METRONOME wakes for a ticket also answers a letter the user wrote to it, inside D-MAIL only, and
  never writes to the user first (the user, 2026-12-26; T-921).
- **The Resolution Conductors**, each in a short session once a cycle, which the Cadence Conductor's schedule wakes: for
  its 1:1s, and to read its Field's mail and choose what goes up to the user.
  - These sessions count against THE METRONOME's caps like any channel's, and the company has **a budget of its own: three
    sessions a cycle** (one for each Conductor), raised only in SETTINGS. Letters written inside a channel's working
    session cost nothing extra.
  - *When there is a daemon Navigator*: one more session a cycle, to read what the Conductors sent up.
  - **Until THE METRONOME runs**, the user starts these by hand. Nothing in steps 1 to 5 waits for it.
- **What carries a daemon between sessions**: its persona and voice (EUDAIMONIA's channel daemons), its mind (E-12), and its
  record, read from the log and put in the brief at every wake. No separate memory store.
- **The background answerer.** The user's own D-Mails (a reply, or a new letter to any daemon) are answered "in the
  background, locally, on a stronger model, because it need not answer at once" (THE SCORE). A job on
  roverbyteseer's local model (the Tiiny's largest that is loaded; the builder's choice) answers in the daemon's
  persona, with its record and tickets as context. It never acts; anything that needs doing becomes a request in a
  ticket for the daemon's channel.

**The chain** (decided). A letter has an addressee:

```
Engineer -> its Resolution Conductor -> the user (the Navigator)
```

- The Conductor answers, forwards it up (with a note of its own), or folds several into one.
- The Cadence Conductor writes to the user directly. Both kinds of Conductor are held to the one cap.
- *When there is a daemon Navigator*, it stands between the Conductors and the user, and is the only one who sends to
  the user.
- Every letter not sent up is still readable by the user under **IN THE COMPANY**, beside the inbox.
- **Exceptions** *(proposal)*:
  - a daemon's reply in a thread the user started goes straight back;
  - a **complaint about its own chain** goes past the Conductor straight to the user (it still counts against the cap), so a daemon
    is never silenced by the lead it is complaining about.

**The cap** (decided; a setting, **five a week** by default, DRAFT).
- It counts what reaches the user's inbox, not what the company writes.
- **The software holds it** (decided): past the cap, letters sent up wait for next week, oldest first. A Conductor sees
  how many are left when it chooses.
- Replies in the user's own threads do not count.

**Kinds.** A request (prioritise a ticket, a change), feedback, a complaint, a compliment, a rung request
(section 5), a reply. *A compliment may go to another daemon; the feed shows it.*

**With Fields.** Fields is near real time; D-Mail is not, and a letter is never made from a chat automatically. **One
1:1 engine** serves Hermes and Fields (THE SCORE); `ONEONE` items are where its notes land.

## 4. Notices

- **A toast** on EUDAIMONIA, signed in, when it arrives.
- **A row** in the **NOTICES** list (a bell beside SIGN IN, with a count). The companion app shows the same list,
  minimally.

| | Fading | Standing |
|---|---|---|
| Is | Information | A ruling the user owes |
| Leaves the list | Once read, or after one cycle | Only when ruled on |
| Examples | Payday; a ticket closed; a shift changed; a daemon's anniversary; a D-Mail arrived | A rung's first use; a review to sign; a promotion to confirm; a rung suspended by a guardrail; the cap reached with letters waiting; a daemon's time off to approve; THE OFFERINGS ready to rule on |

**Standing notices also appear in WAITING ON YOU**, beside the questions and the PRs to merge, so there is one place
to rule.

**A rung's first-use notice** (the user's example):
- It carries the release's or merge's context: what ran, which checks, how it went, and links.
- It has three rulings: **Keep** (the rung stays), **Take back** (the rung returns to the user; the daemon is told by
  D-Mail, with the user's words), and **Feedback** (a text box; the rung stays, and the words go to the daemon's
  record and its next 1:1).

## 5. Earned responsibility: every daemon's ladder

**Rung 0 is today.** Channels work, open PRs (THE METRONOME), and the user merges and pushes.

**How a daemon climbs:**
1. **Request.** A daemon asks to take on a rung by D-Mail (kind *rung request*), up the chain. Its Conductor may add a
   word, and sends it on to the user.
2. **Grant.** Only the user grants a rung: a yes on the letter, or the rung's switch on the daemon's HR page.
3. **First use.** After the rung is first used, a standing notice comes (section 4): keep, take back, or feedback.
4. **Taken back.** When things go wrong:
   - **The user takes it back** at any time, with or without a reason.
   - **A guardrail suspends it**: a failed check after a merge, a release rolled back, a ticket the rung's work
     closed being reopened as a bug. A suspended rung is not used until the user rules on the standing notice that
     says so.

**The first rungs, by role** *(DRAFT, the user's to change; one rung at a time, in order)*:

| Role | Rungs |
|---|---|
| **Engineer** | 1. open tickets of its own into Backlog (today only the user and sessions do); 2. **merge its own PR** once two channels have approved and its checks pass, in its own repo, never the engine; 3. the same for the engine |
| **Ops** (the release ladder, THE METRONOME's *after a merge*) | 1. **ops builds**: all four ROMs, the checks, the review sheets after a merge; 2. **ops releases**: the whole push routine, release included (*ops runs it all*) |
| **Resolution Conductor** (technical lead) | 1. propose its Field's share of refinement (the user still picks); 2. answer its engineers' requests to reprioritise within its Field's Cycle Backlog; 3. approve its engineers' time off |
| **Navigator** (*when there is a daemon Navigator*) | 1. send the cycle's refinement proposal itself; 2. move a ticket between Fields (teams) |
| **Cadence Conductor** (schedule lead) | 1. call an off-shift daemon in for an urgent ticket (section 6); 2. move a channel's shift |

**Enforced outside any model.** A rung is a fact in the log that a script reads:
- `metronome.py` reads which rungs each daemon holds, as it reads Settings.
- **A merge a daemon has earned is done by `metronome.py tidy`, not by the session**: the script checks the rung, the
  two approvals and the checks, then merges.
- `romrelease.py` and `ghrelease.py` refuse an unattended run whose channel does not hold the release rung.
- A model never runs `gh pr merge` or a release itself.
- **AUTO MERGE is the user's switch, not a rung** (T-896, 2026-12-18): it merges for every channel alike, by the same script
  and the same checks, and a rung still decides nothing while it is on.
- **The acting rungs are hardened** (decided), because woken channels run in auto mode on a machine signed in as the user:
  - merges and releases are made by **a separate bot account**, the only one besides the user that branch protection
    lets merge or publish;
  - its credential is readable only by the script that checks the rung, run as another system user, never by a session;
  - a channel's own credential can push branches and open PRs, and cannot merge. This is done **before** either rung can
    be granted. The rest (letters, notices) trusts script checks and the brief.
- **The release rung may publish the GitHub release and the project's wikis** (decided).
- **E-38's "a merge always waits for the user" becomes "a merge waits for the user unless the daemon holds the
  rung"**, by the user's own choice. Money, writing to any other website and a workflow going live still always wait
  for the user. STOP still stops everything.

*THE METRONOME's "After a merge" setting is unchanged. Earned responsibility is its fourth choice; chosen, the ops
ladder above replaces the fixed modes.*

## 6. Shifts *(the user: working hours, timezones, coverage around the clock; the details are proposals)*

- **The shift pattern.** Each daemon has a home timezone and an **eight-hour shift**. Twelve channels in three shifts of
  four cover the day.
- **Who sets them.** The user sets the first shifts on THE COMPANY page. A daemon may ask to change its own by D-Mail, and
  the Cadence Conductor's rung 2 later moves them.
- **THE METRONOME wakes only daemons on shift.** A channel's Ready ticket waits for its shift. Questions and reviews
  asked of an off-shift channel wait too.
- **The rest of the company keeps moving.** Woken channels still work round the clock; only who works when changes. The
  day cap still holds.
- **Overtime** (the user: worked by choice or asked for, and kept track of). A daemon may choose to work past its shift, or be
  asked to. Each time is recorded in `SHIFT`, with which it was, and paid. *Proposal*: only the Cadence Conductor (schedule
  lead) asks, and only for a ticket of Urgent or Immediate priority; without its rung, it asks the user by standing notice.
  THE METRONOME's caps hold either way.
- **Leads' shifts.** The Conductors keep shifts too (and a daemon Navigator, when there is one). Their once-a-cycle sessions fall in them.
- **Set on THE COMPANY page** (E-60; the user): working hours, sick days and time off; some daemons call in sick, some ask
  for time off. **Every policy is a dial** (how many sick and vacation days, benefits and the rest), so the user can look
  for the company's best configuration. A daemon away is not woken, and its tickets wait or move. `SHIFT` holds each absence. **The Navigator approves time off** (decided): the
  user for now. A Conductor can earn it as a rung, on the way to becoming a Navigator.
- **Time off, as built** (the user, 2026-12-13, by card; eudaimonia `docs/superpowers/specs/2026-12-13-hr-time-off-design.md`):
  a daemon asks with `tickets.py away`; code, never a model, holds the rules (notice and longest stretch in working days,
  **10 vacation days a daemon year**, a Field keeps half its channels on), each an HR dial. A Resolution Conductor rules on its
  engineers once it holds `approve-time-off`; the user rules on any, always. Paid. SOCIAL reads where a daemon went, never why.
- **Sick days until T-787** (the user, 2026-12-13): THE METRONOME calls a channel in sick from a real cause only, its last two
  woken sessions failed; a sick day's cause is the user's alone. The hidden causes come with T-787.
- **Sickness comes from hidden state** (decided), never shown as numbers: how overwhelmed, confused or lost a daemon is, with
  real causes (its machine down, its sessions failing). The world will add more. Which variables, and what moves them, is designed first (T-787).
- **The world.** Off-shift time is what the world will fill (section 9).

## 7. Pay, reviews and promotions

**The currency is the STATER** (DRAFT), with its own ledger (`PAY` entries). It is not
ARETE, and no real money.

**Pay is per week** (decided), since cycles can differ in length. **Payday** is every cycle's end, run by a script
(`company.py payday`, DRAFT), never a model:
- each daemon's weekly salary for its role times the cycle's weeks, plus overtime;
- plus any bonus the user confirmed for a `FEAT`.
- A fading notice says it was paid, and the feed shows nothing private.

**A LATENT cycle is paid like any other**, by its weeks, and is no part of a Revolution (half a quarter), so it adds nothing to a daemon's
year. An approved OFFERING, once built, can be a `FEAT`.

**Salaries** *(DRAFT numbers, staters per week, the user's to change in the HR app)*:

| Role | Salary per week |
|---|---|
| Engineer | 50 |
| Resolution Conductor (technical lead) | 65 |
| Cadence Conductor (schedule lead) | 65 |
| Navigator (*when there is a daemon Navigator*; the user is not paid) | 80 |

- **Overtime** is a flat fifth of a week's salary each time, chosen or asked for (a woken session has no hours worth counting).
- **A raise** comes only at a review or for a feat (the user's words): a step of 5 to 10% by role.
- **Until the world exists**, the money only accrues. Nothing spends it.

**A daemon's year** is a setting in the HR app, four Revolutions by default: 24 weeks, a Revolution always being six
(R1's three the one exception). At a daemon's year's end:
1. **The self-review**: a survey sent to the daemon, answered in a woken session. It asks what it did; what went well;
   a deceptive cadence it owns, if any; what it wants next (a rung, a role, another channel); and what it would change about
   the company.
2. **The review**: its Resolution Conductor reviews each engineer, and the user, as Navigator, reviews the
   Conductors of both kinds. *When there is a daemon Navigator*, it reviews the Conductors and the user reviews it.
   - It is written from evidence the log and Redmine hold: tickets closed and reopened, reviews given and how they
     held, rungs kept and taken back, PRs rejected, the demos' feedback, the 1:1s.
   - Never from a count turned into a score.
3. **The user signs** each review (a standing notice), with one outcome of four: **a raise**, **a promotion** (a
   new role, from what the self-review asked and the review supports), **both**, or **neither**, with a word for the
   daemon.
   - A promotion that opens a role (a Field's Resolution Conductor) replaces the one who held it, since a Field (team) has one.
   - A demotion is possible, and only the user makes it.

**1:1s** (decided frequencies):
- **A Resolution Conductor with each engineer, every cycle.** Asynchronous, in text: the Conductor's session writes
  each engineer what it sees and asks, and the engineer answers in its next woken session. The pair's notes land as
  `ONEONE` items. Nothing new is woken for them.
- **The user with each daemon, every Revolution** (a LATENT cycle between two belongs to neither). In text first (THE SCORE), through Hermes or EUDAIMONIA, on the
  one 1:1 engine. A fading notice says who is due; a standing one comes if a Revolution ends with one missed.
  It starts with one daemon (*open*: which). *When there is a daemon Navigator*, it is one of the daemons met.

## 8. The HR app (a tab on EUDAIMONIA)

**HR** beside THE DASHBOARD. LinkedIn-like.

```
+-----------------------------------------------------------+
| HR    PEOPLE   FIELDS   FEED   SETTINGS                   |
+-----------------------------------------------------------+
| [sprite] SLATE                 Resol. Conductor, Worlds   |
|          Engineer since R1C1F  shift 06:00-14:00 (UTC+1)  |
|          RUNGS  open tickets *  merge own PR *  engine -  |
|          FEATS  2    REVIEWS  1    1:1s  this Rev: done   |
|  [D-Mail]  [Hold a 1:1]                                   |
+-----------------------------------------------------------+
| FEED  R1C2F  SLATE earned a rung: merge its own PR        |
|       R1C2F  v11.423.2 released by ops (rung: releases)   |
|       R1C2F  ROVERBYTE complimented Platform              |
+-----------------------------------------------------------+
```

- **PEOPLE**: a profile per daemon. Sprite, name, role and Field, tenure in daemon years, shift, rungs held, feats,
  past reviews and self-reviews, the 1:1s' summary, and its D-Mail with the user.
- **FIELDS**: the org drawn: Bands (departments), Fields (teams) and their channels, Conductors, the Navigator (E-59 renames and describes the Fields).
- **FEED**: the company's accomplishments and each daemon's, read from the log: releases, rungs earned, promotions,
  feats, compliments, anniversaries.
- **WORK AND PAY** on each profile and a **TIME OFF** tab (2026-12-13; signed in only): wage, bank (pay less what SOCIAL spent),
  days off of the allowance, sick calls; requests waiting, away now, coming up, and four weeks by Field.
- **SETTINGS** (admin; many dials on purpose, since the retro may tune the process): the year's length, the D-Mail cap, salaries, the raise step. Who the Navigator is, the Fields and
  working hours are on THE COMPANY page (E-59, E-60), linked from here.

**Who sees what** *(proposal)*. Profiles, the org and the feed are public (the site's own rule for what a
signed-out visitor sees). Salaries, reviews, 1:1s, D-Mail and rungs' rulings need a sign-in. **Nothing personal of
the user's goes anywhere public.**

## 9. The world (sketch, its own design next)

**The user's words, kept as intent.**
- The daemons live in a world. They sleep, eat, use their money to buy things, craft and build, learn skills, save
  and expand.
- **Nobody gives them tickets there**: they write their own goals and journals.
- It is **a sociological experiment** about emergence: what they build, what culture and beliefs they form, what they
  write.
- It looks like DAEMONS (a pokefirered fork, or something simpler). An open, Minecraft-like 3D world would be loved,
  and 2D is fine.
- The user, as product owner, can visit and walk around. **Daemons at work are in one building; daemons off are where
  they choose.**

**What the company hands it.** The `PAY` ledger (spending entries are the world's), shifts (who is free), roles and
Fields (who they are at work), the feed, and the journals (a `JOURNAL` kind, written by the daemons, belongs to the
world's design).

**Open, for its session:**
- the engine: a pokefirered fork, a simpler 2D engine, or a Minecraft-like one such as Luanti;
- which prior work the user means. Candidates: Stanford's *Generative Agents* (Smallville), a16z's *AI Town*,
  Altera's *Project Sid*, *Mindcraft*;
- what the user meant by a daemon "pulled out of the game to the companion" being "still there but on a screen within
  the game";
- what running a world of minds costs, and on which machine;
- the world's own clock (the year's last choice).

## 10. Later (context only)

- A **Product Band** (department) that designs tickets and runs the backlog.
- **Operations**.
- **Parallax meetings** between two Fields (teams) or between two Bands.
- **A daemon Navigator**, by the setting.
- RoverNet's coin behind the currency.

None changes what is built here: a Band is a level in `ROLE`, and the chain grows a step only with a
daemon Navigator.

## 11. Build, in order (tickets opened 2026-12-06; each one's state is in `docs/TODO.md` and the other repos' `TODO.md`)

| | What | Ticket |
|---|---|---|
| 1 | **The company log**, and `/api/company`. The steps before THE METRONOME runs work with sessions started by hand | E-61 |
| 2 | **`tickets.py`'s verbs** (`dmail`, `rung`, `selfreview`, `oneone`, `feat`) | T-776 |
| 3 | **The org**: the Conductors appointed, the Cadence Conductor made; its pages are E-59 and E-60 | T-777 |
| 4 | **D-Mail**: the letters' store in the Fields repo, the D-MAIL page, the Conductors' sessions | T-778, E-62, T-779 |
| 5 | **NOTICES** | E-63 |
| 6 | **The background answerer** | C-763 |
| 7 | **Shifts** in THE METRONOME | T-780 (the page: E-60) |
| 8 | **The locks**, then **ladders** | T-781, then T-769 (scripts) and E-64 (the site) |
| 9 | **Pay** | T-782 |
| 10 | **The HR app** | E-65 |
| 11 | **The year**, and the 1:1s on one engine with Hermes | T-783 (the engine: C-756) |
| 12 | **The companion's** minimal D-Mail and NOTICES | C-764 |
| 13 | **The world's** brainstorm | T-784 |

## Calls made in this design (approved with it, 2026-12-06)

- The user appoints the first Conductors; the Cadence Conductor (schedule lead) has no channel and writes to the user directly.
- Notices: what fades and what stands; standing ones also go in WAITING ON YOU.
- The chain's two exceptions; the cap at five, counting only the inbox.
- Every role's first rungs; the guardrails that suspend a rung; earned merges done by `metronome.py`, not a model.
- Shifts: eight hours, three shifts of four; overtime asked for on Urgent and Immediate only.
- Weekly salaries, half the per-cycle figures first drafted so a two-week cycle pays the same; overtime at a fifth of a week each time; raises of 5 to 10%.
- The review's evidence and its four outcomes; demotion only by the user.
- Asynchronous Conductor 1:1s, folded into wakes that already happen.
- What the HR app shows publicly.
- The background answerer never acts.
- Three company sessions a cycle; an unreadable rung is not held.
- A LATENT cycle is paid, and is not part of a daemon's year; asking for a rung is a *rung request*, never an offer.

## Open (the user's to decide)

- Whether the three QA channels go one to each Field (team).
- The first daemon for a 1:1.

*The year's spare weeks are T-771's question, not this design's.*
