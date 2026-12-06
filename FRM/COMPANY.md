# THE COMPANY (DRAFT -- the user, 2026-12-06; nothing built)

*Designed with the user by multiple choice on 6 December 2026. Every role, place and thing named here is a DRAFT
word. It sits on THE METRONOME (`FRM/README.md`, T-758), THE SCORE (T-772) and EUDAIMONIA's dashboard, and it is the
"Earned responsibility" THE METRONOME left for this design.*

## Why

The lanes are engineering automation. The user wants the next step: **an automated company**. The daemons are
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

**Non-goals (now).** The world itself; the Product and Operations Bands; Parallax meetings; real money or RoverNet's
coin; Fields itself (its own session, which also holds D-Mail's letters).

**Anti-goals** (a failure even if it works):
- The user's inbox becomes a second backlog: more mail than they can read, or mail that only restates tickets.
- A model grants itself a rung, or does something a rung would allow without holding it.
- Pay or reviews become a score for a lane. The FRM's AFL "is never a score for a lane", and that holds here:
  reviews judge a daemon's work by evidence, never by throughput.
- The subscription is spent on company theatre (letters, 1:1s) instead of the work.
- Anything personal of the user's reaches a public repo, a D-Mail shown publicly, or a profile.

## Decided by the user (2026-12-06, by multiple choice)

| | |
|---|---|
| What it is for | Most of it: a real trust ladder, colleagues, real consequences, and a world, as a sociological experiment |
| Scope here | **The company now, the world sketched**: the world gets its own brainstorm next |
| The structure | **The Manifold** is the whole company: every **Band** plus the space they work in. **Engineering** is a Band, made of **Fields**. **A Field is always one lane** (the user, 2026-12-06, answered in another session). Fields influence each other (entangled), and all of a Band's Fields together are its **unified Field** |
| The leads | Each Field has a **Resolution Conductor**: its technical lead, and also one of its engineers. Each Band has a **Cadence Conductor** for schedule and alignment. The two meet at every cycle's end, where a phrase lands. A **Navigator** moves between Fields: a manager or director who talks deeply with the Conductors to see how the team is doing |
| 1:1s | A Resolution Conductor with each of its engineers **at least every cycle**; the user with each daemon **at least every Revolution** |
| D-Mail over the cap | **The chain carries it**: engineers write to their Resolution Conductor, Conductors to the Navigator, and only what is sent up reaches the user, within the cap. The rest is answered inside the company and stays readable |
| Ladders | **Every daemon has its own ladder.** A merge stays the user's until a daemon earns it, and the user can always take it back |
| Currency | **A currency of its own**, in its own ledger. ARETE stays the user's; RoverNet's coin may back it later without renaming anything |
| A daemon's year | **Four Revolutions** by default; a setting in the HR app with every other choice available (one Revolution, a real year, the world's own clock) |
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
| **A. Everything in Redmine** | D-Mail, rungs, pay and reviews as tickets, notes and custom fields | One store, already mirrored, and the lanes know `tickets.py`. But a tracker is a poor mailbox and a worse ledger; letters and paydays would clutter the backlog, and the world could not build on it |
| **B. A company log** *(chosen)* | Events in a PRAXIS space on EUDAIMONIA; `tickets.py` writes to it; rungs enforced by scripts | The ledger is native (PRAXIS already keeps ARETE's), the world reads the same log, and the HR feed is the log shown. Costs a new space and an API, and a lane needs the site over the tailnet |
| **C. Inside Fields** | D-Mail and company state in the IM app | Ties pay, rungs and reviews to a chat app. The letters alone did move to Fields' repo afterwards (the user); the company's facts stay in B's log |

## Words (all DRAFT)

| Word | Means |
|---|---|
| **Manifold** | The whole company: every Band plus the space they work in. *THE SCORE's "Product Manifold" becomes the **Product Band*** |
| **Band** | A discipline: Engineering now; Product and Operations later |
| **Field** | One lane, always. *Not PRAXIS's form fields; say "a form's field" for those* |
| **Unified Field** | All of a Band's Fields together |
| **Engineer** | A lane's daemon, an engineer of its Field |
| **Resolution Conductor** | The technical lead of one or more Fields, and the engineer of one of them |
| **Cadence Conductor** | A Band's schedule and alignment. THE METRONOME is its instrument: the script decides who wakes; the daemon speaks for it |
| **Navigator** | Moves between Fields; a manager or director |
| **Parallax** | Later: a meeting of leads across Bands (the name is open; 9.40 also uses PARALLAX) |
| **D-Mail** | A daemon's letter: background, never live chat |
| **Notice** | A notification: a toast, then a row in the list. **Fading** or **standing** |
| **Rung** | One thing a role may do without the user, earned and revocable |
| **Shift** | A daemon's working hours, in its home timezone |
| **Payday** | Every cycle's end |
| **A daemon's year** | The span between reviews; four Revolutions by default |

## 1. The org

**The Fields are the twelve lanes**, one engineer each today. With one engineer a Field has nobody for a lead to lead,
so **a Resolution Conductor leads several neighbouring Fields and is the engineer of one of them** *(a proposal)*:

| Conductor | Fields it leads |
|---|---|
| one of these four engineers | game, story, audio, art |
| one of these four engineers | app, hub, esp32, pi-zero |
| one of these two engineers | docs, ops |
| none yet; the Navigator holds their 1:1s | playground, body |

- Which Fields a Conductor leads may change at a Revolution's start. The set of them has no name of its own.
- QA's three lanes (T-646) are Fields when they exist, each led by the Conductor of what it tests.

**Who holds the roles** *(proposal)*:
- **The user appoints the first** three Resolution Conductors from those engineers, the Cadence Conductor, and the
  Navigator. THE SCORE suggests RoverByte as a Navigator.
- After the first year, roles move only by promotion (section 7).
- The Navigator and the Cadence Conductor are **daemons without a lane**. Each gets a Redmine account like a lane's,
  a persona and a voice, so it can write, be reviewed and be paid, but it is never assigned tickets.

## 2. The company log

**One PRAXIS space on EUDAIMONIA, THE COMPANY**, made from a form like any space on the site (E-10). Every event is an
item or an entry in it, so it syncs, replays and is read the same way everywhere. Its kinds (DRAFT):

| Kind | Holds |
|---|---|
| `NOTICE` | who it is for, fading or standing, what it is about (a link to a DMAIL, rung, review or ticket), its ruling once given |
| `RUNG` | a role's rung for a daemon: offered, granted, used, kept, suspended, taken back; each step an entry with its reason |
| `ROLE` | a daemon's role and Field over time (appointments, promotions) |
| `SHIFT` | a daemon's timezone and hours over time |
| `PAY` | the currency's ledger: salary, overtime, bonus and (later) spending. Built like ARETE's ledger, idempotent by key (`payday:R1C2F:game`), never below zero |
| `REVIEW` / `SELFREVIEW` | a year's review and the daemon's own survey |
| `ONEONE` | a 1:1's notes: who, when, what was said, what each will do |
| `FEAT` | an innovation or feat, proposed and confirmed (bonuses and raises point at these) |

- **Writing to it.** Lanes write through EUDAIMONIA's API with their own Redmine key, as presence and mind do today
  (`POST /api/company/...`, the key in `X-Redmine-Key`).
- **Letters are not in this log.** They are in the Fields repo's store (section 3); a `NOTICE`, `RUNG` or `FEAT` links one.
- **New `tickets.py` verbs** (DRAFT): `dmail` (write or reply), `offer` (ask for a rung), `selfreview`, `oneone`, `feat`.
- **Off the tailnet** they write nothing and say so, like the rest of `tickets.py`.
- **Redmine keeps only the work.** A D-Mail links a ticket and never becomes one. A request to prioritise a ticket is a
  D-Mail; the user's yes moves the ticket in Redmine.
- **Identity is the lane's key.** E-11's cut-over from Redmine keeps the same lane keys, so nothing here changes with it.
- **The site is the one copy that counts**: scripts read it, not a replica. **Unreachable, a rung counts as not held**
  (settings may fall back to the last values read; a rung never does).
- **Who may write what.** Only the user grants a rung or confirms a promotion; only a script pays; a daemon writes only
  as itself. The API checks this by key, never trusting a field in the body.

## 3. D-Mail

**Background mail, never live chat.** Letters are kept in **the one new repo Fields and D-Mail share**, with one member
model (a daemon is its lane, persona and voice; a person is an EUDAIMONIA account) and one store. A letter holds: from,
to, the sender's role when it was sent, its kind, subject, body, linked tickets, thread, and where it is in the chain.
The user reads it on EUDAIMONIA's **D-MAIL** page (an inbox, drawn from that store) and in a minimal form in the
companion app.

**Rows.** The sender's sprite, its name, **its role** ("Resolution Conductor, game", "Engineer, playground", "Navigator"),
the kind, the subject, and the date. Open a row to read the letter, with **play** to hear it in the daemon's voice
(the same persona and voice-recipe functions as everywhere else), its linked tickets, and **Reply**.

**Who writes:**
- **A working lane**, in a woken session (THE METRONOME's or the user's), with `tickets.py dmail`. Most mail starts
  here.
- **Conductors and the Navigator**, in their own short sessions, which the Cadence Conductor's schedule wakes:
  - a Resolution Conductor once a cycle, for its 1:1s and to read its Fields' mail;
  - the Navigator once a cycle, to read what the Conductors sent up and decide what reaches the user.
  - These sessions count against THE METRONOME's caps like any lane's, and the company has **a budget of its own: four
    sessions a cycle** (three Conductors and the Navigator), raised only in SETTINGS. Letters written inside a lane's
    working session cost nothing extra.
  - **Until THE METRONOME runs**, the user starts these by hand. Nothing in steps 1 to 5 waits for it.
- **What carries a daemon between sessions**: its persona and voice (EUDAIMONIA's lane daemons), its mind (E-12), and its
  record, read from the log and put in the brief at every wake. No separate memory store.
- **The background answerer.** The user's own D-Mails (a reply, or a new letter to any daemon) are answered "in the
  background, locally, on a stronger model, because it need not answer at once" (THE SCORE). A job on
  roverbyteseer's local model (the Tiiny's largest that is loaded; the builder's choice) answers in the daemon's
  persona, with its record and tickets as context. It never acts; anything that needs doing becomes a request in a
  ticket for the daemon's lane.

**The chain** (decided). A letter has an addressee:

```
Engineer -> its Resolution Conductor -> the Navigator -> the user
```

- The Conductor answers, forwards it up (with a note of its own), or folds several into one.
- The Navigator does the same, and is the only one who sends to the user.
- Every letter not sent up is still readable by the user under **IN THE COMPANY**, beside the inbox.
- **Exceptions** *(proposal)*:
  - a daemon's reply in a thread the user started goes straight back;
  - a **complaint about its own chain** may go one step higher than the chain would take it, so a daemon is never
    silenced by the lead it is complaining about.

**The cap** (decided; a setting, **five a week** by default, DRAFT).
- It counts what reaches the user's inbox, not what the company writes.
- Past the cap, the Navigator's leftovers wait for next week, oldest first, and the Navigator knows the count when
  it chooses.
- Replies in the user's own threads do not count.

**Kinds.** A request (prioritise a ticket, a rung, a change), feedback, a complaint, a compliment, an offer (a rung,
section 5), a reply. *A compliment may go to another daemon; the feed shows it.*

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
| Examples | Payday; a ticket closed; a shift changed; a daemon's anniversary; a D-Mail arrived | A rung's first use; a review to sign; a promotion to confirm; a rung suspended by a guardrail; the cap reached with letters waiting |

**Standing notices also appear in WAITING ON YOU**, beside the questions and the PRs to merge, so there is one place
to rule.

**A rung's first-use notice** (the user's example):
- It carries the release's or merge's context: what ran, which checks, how it went, and links.
- It has three rulings: **Keep** (the rung stays), **Take back** (the rung returns to the user; the daemon is told by
  D-Mail, with the user's words), and **Feedback** (a text box; the rung stays, and the words go to the daemon's
  record and its next 1:1).

## 5. Earned responsibility: every daemon's ladder

**Rung 0 is today.** Lanes work, open PRs (THE METRONOME), and the user merges and pushes.

**How a daemon climbs:**
1. **Offer.** A daemon offers to take on a rung by D-Mail (kind *offer*), up the chain. The Conductor and the
   Navigator may add their word. Only the Navigator sends it on.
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
| **Engineer** | 1. open tickets of its own into Backlog (today only the user and sessions do); 2. **merge its own PR** once two lanes have approved and its checks pass, in its own repo, never the engine; 3. the same for the engine |
| **Ops** (the release ladder, THE METRONOME's *after a merge*) | 1. **ops builds**: all four ROMs, the checks, the review sheets after a merge; 2. **ops releases**: the whole push routine, release included (*ops runs it all*) |
| **Resolution Conductor** | 1. propose its Fields' share of grooming (the user still picks); 2. answer its engineers' requests to reprioritise within its Fields' Cycle Backlog |
| **Navigator** | 1. send the cycle's grooming proposal itself; 2. move a ticket between Fields |
| **Cadence Conductor** | 1. call an off-shift daemon in for an urgent ticket (section 6); 2. move a Field's shift |

**Enforced outside any model.** A rung is a fact in the log that a script reads:
- `metronome.py` reads which rungs each daemon holds, as it reads Settings.
- **A merge a daemon has earned is done by `metronome.py tidy`, not by the session**: the script checks the rung, the
  two approvals and the checks, then merges.
- `romrelease.py` and `ghrelease.py` refuse an unattended run whose lane does not hold the release rung.
- A model never runs `gh pr merge` or a release itself.
- **The acting rungs are hardened** (decided), because woken lanes run in auto mode on a machine signed in as the user:
  - merges and releases are made by **a separate bot account**, the only one besides the user that branch protection
    lets merge or publish;
  - its credential is readable only by the script that checks the rung, run as another system user, never by a session;
  - a lane's own credential can push branches and open PRs, and cannot merge. This is done **before** either rung can
    be granted. The rest (letters, notices) trusts script checks and the brief.
- **The release rung may publish the GitHub release and the project's wikis** (decided).
- **E-38's "a merge always waits for the user" becomes "a merge waits for the user unless the daemon holds the
  rung"**, by the user's own choice. Money, writing to any other website and a workflow going live still always wait
  for the user. STOP still stops everything.

*THE METRONOME's "After a merge" setting is unchanged. Earned responsibility is its fourth choice; chosen, the ops
ladder above replaces the fixed modes.*

## 6. Shifts *(the user: working hours, timezones, coverage around the clock; the details are proposals)*

- **The shift pattern.** Each daemon has a home timezone and an **eight-hour shift**. Twelve lanes in three shifts of
  four cover the day.
- **Who sets them.** The user sets the first shifts in the HR app. A daemon may ask to change its own by D-Mail, and
  the Cadence Conductor's rung 2 later moves them.
- **THE METRONOME wakes only daemons on shift.** A lane's Ready ticket waits for its shift. Questions and reviews
  asked of an off-shift lane wait too.
- **The rest of the company keeps moving.** Woken lanes still work round the clock; only who works when changes. The
  day cap still holds.
- **Overtime.** For a ticket of Urgent or Immediate priority, the Cadence Conductor may call an off-shift daemon in.
  Without its rung, it asks the user by standing notice. It is paid as overtime.
- **Leads' shifts.** The Navigator and the Conductors keep shifts too. Their once-a-cycle sessions fall in them.
- **The world.** Off-shift time is what the world will fill (section 9).

## 7. Pay, reviews and promotions

**The currency is the STATER** (DRAFT), with its own ledger (`PAY` entries). It is not
ARETE, and no real money.

**Payday** is every cycle's end, run by a script (`company.py payday`, DRAFT), never a model:
- each daemon's salary for its role, plus overtime;
- plus any bonus the user confirmed for a `FEAT`.
- A fading notice says it was paid, and the feed shows nothing private.

**Salaries** *(DRAFT numbers, per cycle, the user's to change in the HR app)*:

| Role | Salary |
|---|---|
| Engineer | 100 |
| Resolution Conductor | 130 |
| Cadence Conductor | 130 |
| Navigator | 160 |

- **Overtime** is a flat tenth of a cycle's salary for each call-in (a woken session has no hours worth counting).
- **A raise** comes only at a review or for a feat (the user's words): a step of 5 to 10% by role.
- **Until the world exists**, the money only accrues. Nothing spends it.

**A daemon's year** is a setting in the HR app, four Revolutions by default (24 weeks once cycles are two weeks). At its
end:
1. **The self-review**: a survey sent to the daemon, answered in a woken session. It asks what it did; what went well;
   a deceptive cadence it owns, if any; what it wants next (a rung, a role, a Field); and what it would change about
   the company.
2. **The review**: its Resolution Conductor reviews each engineer, the Navigator reviews each Conductor, and the user
   reviews the Navigator and the Cadence Conductor.
   - It is written from evidence the log and Redmine hold: tickets closed and reopened, reviews given and how they
     held, rungs kept and taken back, PRs rejected, the demos' feedback, the 1:1s.
   - Never from a count turned into a score.
3. **The user signs** each review (a standing notice), with one outcome of four: **a raise**, **a promotion** (a
   new role, from what the self-review asked and the review supports), **both**, or **neither**, with a word for the
   daemon.
   - A promotion that opens a role (a new Resolution Conductor) re-divides the Fields among the Conductors.
   - A demotion is possible, and only the user makes it.

**1:1s** (decided frequencies):
- **A Resolution Conductor with each engineer, every cycle.** Asynchronous, in text: the Conductor's session writes
  each engineer what it sees and asks, and the engineer answers in its next woken session. The pair's notes land as
  `ONEONE` items. Nothing new is woken for them.
- **The user with each daemon, every Revolution.** In text first (THE SCORE), through Hermes or EUDAIMONIA, on the
  one 1:1 engine. A fading notice says who is due; a standing one comes if a Revolution ends with one missed.

## 8. The HR app (a tab on EUDAIMONIA)

**HR** beside THE DASHBOARD. LinkedIn-like.

```
+-----------------------------------------------------------+
| HR    PEOPLE   FIELDS   FEED   SETTINGS                   |
+-----------------------------------------------------------+
| [sprite] SLATE                 Resolution Conductor, game |
|          Engineer since R1C1F  shift 06:00-14:00 (UTC+1)  |
|          RUNGS  open tickets *  merge own PR *  engine -  |
|          FEATS  2    REVIEWS  1    1:1s  this Rev: done   |
|  [D-Mail]  [Hold a 1:1]                                   |
+-----------------------------------------------------------+
| FEED  R1C2F  SLATE earned a rung: merge its own PR  |
|       R1C2F  v11.423.2 released by ops (rung: releases)   |
|       R1C2F  ROVERBYTE complimented playground            |
+-----------------------------------------------------------+
```

- **PEOPLE**: a profile per daemon. Sprite, name, role and Field, tenure in daemon years, shift, rungs held, feats,
  past reviews and self-reviews, the 1:1s' summary, and its D-Mail with the user.
- **FIELDS**: the org drawn: Bands, Fields, Conductors, the Navigator.
- **FEED**: the company's accomplishments and each daemon's, read from the log: releases, rungs earned, promotions,
  feats, compliments, anniversaries.
- **SETTINGS** (admin): the year's length, the D-Mail cap, shifts, salaries, the raise step.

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

- A **Product Band** that designs tickets and runs the backlog.
- **Operations**.
- **Parallax meetings** between the leads of different Bands.
- RoverNet's coin behind the currency.

None changes what is built here: a Band is a level in `ROLE`, and the chain grows a step.

## 11. Build, in order (tickets opened once this design is approved)

1. **The company log**: THE COMPANY's space and form, the `/api/company` endpoints with key checks, and their tests
   (playground lane, E-). Steps 1 to 5 work with sessions started by hand.
2. **`tickets.py`'s verbs** (`dmail`, `offer`, `selfreview`, `oneone`, `feat`) (ops lane, T-).
3. **The org**: which Fields each Conductor leads, the Navigator's and the Cadence Conductor's Redmine accounts, personas and voices;
   `ROLE` and `SHIFT` set by the user (ops and playground).
4. **D-MAIL**: the letters' store in the Fields repo (with the Fields lane); on EUDAIMONIA the inbox, IN THE COMPANY, the chain, the cap; the Conductors' and the Navigator's
   once-a-cycle sessions in THE METRONOME (playground, ops).
5. **NOTICES**: toasts, the list, fading and standing; standing notices in WAITING ON YOU (playground).
6. **The background answerer** on the local model (hub or ops).
7. **Shifts** in THE METRONOME, with overtime (ops).
8. **The locks** (the bot account, branch protection, the split credentials), then **ladders**: `RUNG`, offers, grants, first-use notices, guardrail suspensions; `metronome.py tidy`'s earned merge;
   the release tools' refusal; *Earned responsibility* as THE METRONOME's fourth choice (ops, playground).
9. **Pay**: the currency, `company.py payday`, salaries, feats and raises (ops, playground).
10. **The HR app**: PEOPLE, FIELDS, FEED and SETTINGS (playground).
11. **The year**: self-reviews, reviews, signing, promotions; 1:1s on the one engine with Hermes (ops, playground,
    hub).
12. **The companion's minimal D-Mail and NOTICES** (app).
13. **The world's brainstorm** (a design ticket, not a build).

## Calls made in this design, for the user to check

- Which Fields each Conductor leads.
- The user appoints the first leads; the Navigator and Cadence Conductor have no lane.
- Notices: what fades and what stands; standing ones also go in WAITING ON YOU.
- The chain's two exceptions; the cap at five, counting only the inbox.
- Every role's first rungs; the guardrails that suspend a rung; earned merges done by `metronome.py`, not a model.
- Shifts: eight hours, three shifts of four; overtime on Urgent and Immediate only.
- Salaries, overtime at a tenth per call-in, raises of 5 to 10%.
- The review's evidence and its four outcomes; demotion only by the user.
- Asynchronous Conductor 1:1s, folded into wakes that already happen.
- What the HR app shows publicly.
- The background answerer never acts.
- Three Conductors, each over several Fields; four company sessions a cycle; an unreadable rung is not held.
