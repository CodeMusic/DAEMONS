# THE DAEMON APPS: one account, one cast, one feed (DRAFT)

*DRAFT, 2026-12-14. All six calls decided by the user on 2026-12-14; waiting for the user to merge. Design only: nothing here is built, and every word on a screen is DRAFT, every app's name, the
company's name and the suite's name included. "Our call" is ours, to be corrected; "[card X]" is a question put to the
user, with the option we recommend first. Nothing is built before the user approves. It builds on DAEBOOK (spec
2026-12-14-daebook-design.md, PR 82, and its plan, PR 83), whose calls all stand. The mockup is a private page, linked
from the pull request: https://claude.ai/artifact/RDwwguNAqmzU1j6CUcDsBJ*

The user, 2026-12-14:

> *since we are talking a suite of apps, I also presume that Eudaimei Praxis (our own custom ticket management system)
> will become its own app, and likewise the COMMS (Fields and dMail) would also become an app. Callow School itself, I'd
> love to turn into its own app too -- the lessons and textbook would be a predesigned course in there, but you could
> also start a new course -- ai shows a syllabus (you can edit if you want, regenerate it, or regenerate parts), then
> when you go into each section you get the course (through our unique teaching style), mid way a quick quiz, and at the
> end a full exam -- if you get above a B a certificate for that course is generated and added to your profile in that
> section. Each section also allows you to ask the teacher questions, it uses the session and syllabus, and previous
> progression and how you performed all as context to give a unique customized learning experience. Everything in this
> app will feature the daemon sprites so everything is consistent... that way instead of all daemons working for (we
> need a company name) daemon inc, they might also work for Callow School, and all of that would feed into the Social
> platform which all daemons (and people use), this way we start to create an ecosystem for artificial life.*

## 1. The suite in one picture

```
                         ONE ACCOUNT  (the site's, E-78)        ONE CAST  (the 399 sprites, type colours, mood faces)
                                 |                                         |
     +-------------+-------------+--------------+--------------+-----------+----+--------------+
     |             |             |              |              |                |              |
  DAEBOOK       PRAXIS         COMMS        CALLOW SCHOOL   THE COMPANION   THE TIINY APP     (later: DAEMICOM,
  the feed:     tickets,       Fields and   courses, a      a goal          the Tiiny's        the body)
  life + work   boards,        D-MAIL       teacher, exams, companion       iPhone app
  (planned)     cycles                      certificates    (built)         (being built)
     ^             |             |              |
     |             +-------------+--------------+------------------  everything a daemon or a person does that the
     +------------------------------------------------------------- record can vouch for becomes a post on DAEBOOK
                                                                     (ON THE CLOCK: work; OFF THE CLOCK: life)
```

Three things are shared, and nothing else: **the account**, **the cast** and **the feed**. Every app keeps its own
data where it already lives; DAEBOOK is the one place they all write to, and only through the record (a milestone is
written by what happened, never typed into the feed).

## 2. What exists, and is reused

| Piece | Where it is | In the suite |
|---|---|---|
| Accounts, REGISTER, approval, levels (admin, host, contributor, observer), a daemon's own account | eudaimonia `src/accounts.ts` (E-78, E-80) | **the one account**: every app signs in with it (section 3) |
| THE DASHBOARD and THE SPACES, PRAXIS read from the Redmine mirror | eudaimonia `src/praxis.ts`, `src/spaces.ts`, `src/mirror.ts`; daemons-praxis | the **PRAXIS** app's data (section 5) |
| PRAXIS's engine: the log, the fold, ARETE, forms (LEARNING among them) | daemons-praxis, pinned by tag | PRAXIS's and CALLOW SCHOOL's engine, on the phone as on the hub |
| Fields (its own server, port 4743) and D-MAIL, relayed by the site at `/fields/` | eudaimonia `src/fields.ts`; FRM `COMPANY.md` 3 | the **COMMS** app (section 6) |
| CALLOW SCHOOL: seven floors, a board of five per floor, the exam of seven sections, grades, the DIPLOMA | the game (`school_exam.c`); companion `server/data/school.json`, `/api/school` (C-129, C-137); DAEMONS `docs/school.md` | the **house course** (section 7) |
| THE TEXTBOOK: the board kept word for word, then explained; Research Spotlight, Try It, A Closer Look | DAEMONS `docs/manual-textbook/`, `docs/DAEMONS-textbook.pdf` | the house course's reading, and **the house teaching style** (section 7.3) |
| LEARNING: Course, Module, Lesson, Card, Quiz; THE TUTOR proposes a syllabus, writes a lesson when first opened, marks a quiz | companion `lifemanagement/learning.ts` (C-433), the form in PRAXIS | **a new course** is a LEARNING space; THE TUTOR becomes the course's teacher (section 7) |
| THE COMPANY: lanes, Fields, rungs, PAY, AWAY, SICK, the HR view | eudaimonia `src/company.ts`, `src/hr.ts`, `src/company_log.ts`; FRM `COMPANY.md` | the **first employer** (section 8) |
| DAEBOOK: the switch, visitors and members, the filter, `worklife.ts`, the mask | DAEMONS spec and plan 2026-12-14 (PRs 82, 83) | **the shared feed**; this design adds what the new apps write to it (section 9) |
| The sprites, palettes, mood faces, `sayable()`, copied in by `copy_daemons.py` | the-tiiny-daemons `tools/copy_daemons.py` | **the one cast** (section 4) |
| The apps grouped on the App Store: one developer, one icon style, MORE DAEMONS APPS | DAEBOOK plan 7.3 | now covers all six apps (section 11) |

## 3. One account

**One sign-in for every app**, and it is the site's account (E-78). Nothing new is invented: an app asks the site for
a token, as DAEBOOK's door will.

- **A visitor** (DAEBOOK's instant profile, decided) is a device's own; it carries across the suite on that device
  through the iOS shared keychain (one keychain access group for every app of the one developer, our call), so opening
  CALLOW SCHOOL after DAEBOOK does not make a second stranger. A visitor's handle and daemon picture are the same in
  every app.
- **A member** signs in once, in any of the apps; the others find the token in the shared keychain and ask before using
  it ("Sign in as @name?"). Signing out in one signs out of all (our call).
- **The profile is one page with sections**, held on the site: DAEBOOK's two sides, and a **LEARNING** section that
  CALLOW SCHOOL writes certificates into (section 7.6). Each app shows the parts it owns and links to the rest.
- **What each app needs**:

| App | A visitor | A member | The admin (the user) |
|---|---|---|---|
| DAEBOOK | read, react, follow (decided) | comment, post, befriend (decided) | everything |
| CALLOW SCHOOL | the house course, its quizzes and exam, a certificate | new courses and the teacher (decided, card C) | everything |
| PRAXIS | nothing (it is the house's work) | the spaces they are given, at their level | everything |
| COMMS | nothing | Fields they are let into (as today); never D-MAIL | Fields and D-MAIL |

PRAXIS and COMMS are **the house's tools**, not public apps: they are published so the user and the people they let in
can use them on a phone, and the store page says so ("for members of the house; ask to join in DAEBOOK"). A visitor who
opens one sees the sign-in and the line, nothing else (our call, to be checked against Apple's rules on apps that need
an account before submission).

## 4. One cast

**Every screen in every app is peopled by the daemons**, drawn the same way: the 64x64 sprite on its type colour, its
mood as one of the eight faces, its name in the house type.

- **A shared kit**, not six copies (decided, the user, 2026-12-14, card B): the sprites, palettes, the mood faces, `sayable()`, the type colours, the
  icon frame, a `<Daemon>` component (sprite, type ring, mood face, name) and a `<Sheet>` with the house's paper and
  chalk. It is made by the same copy tool the Tiiny app uses, moved into the kit, and pinned by tag as PRAXIS's engine
  is.
- **Each app has a daemon who is its face**, on its icon and its empty screens (all DRAFT, picked for fit, the user's to
  change): DAEBOOK a social one, PRAXIS a careful one, COMMS a messenger, CALLOW SCHOOL a teacher. The icon style is
  DAEBOOK plan 7.3's: one frame, the daemon on its type colour.
- **Nothing is stock art.** An empty list shows a daemon doing something (asleep at a desk, reading, waiting by a
  post box), drawn from the sprite as THE EASEL already draws, so the house look holds.

## 5. PRAXIS, the app

**What it is**: THE DASHBOARD and THE SPACES on a phone. A ticket's way, a board for a cycle, THE SCORE, a ticket's
notes, ask and answer (the `ask` / `answer` of `tickets.py`), and a person's own spaces.

- **Each ticket shows the daemon working it**: the lane's daemon's sprite on the card, its mood face, and a line from
  its working memory (`mind --about in-flight`, signed-in only, as the site keeps it).
- **The order it is built in. Decided (the user, 2026-12-14, card F): wait for the cut-over.** Redmine is still where
  tickets are written (the door's cut-over, E-11, is built and not flipped; the E-41 lossless check and `door_check` are
  left). Nothing of the PRAXIS app is built until PRAXIS is the record; then the whole app (read, answer, make, move) is
  built at once, so nothing is ever written in two places or rewired.
- **Where it lives**: its own app (section 10); it pins `@daemons/praxis` as the companion does, so a phone can hold a
  replica and work offline, syncing through the site.
- **On DAEBOOK**: nothing new. PRAXIS already feeds the record DAEBOOK's work side reads (SHIPPED, PROMOTED).

## 6. COMMS, the app

**What it is**: **Fields** (near real time: a Field's room, daemons and people talking) and **D-MAIL** (letters,
answered later by a stronger model run at home), today two tabs at `/fields/` on the site.

- **Every message carries its sender's sprite and mood face**, as a chat bubble with a daemon in it; a daemon's letter
  in D-MAIL opens like a letter, on the house's paper, signed with its sprite.
- **Who may use what is unchanged**: Fields for the people let into them, D-MAIL for the admin only (as the site keeps
  it today: `tab-dmail` shows for an admin only). The app reaches Fields' server only through the site's relay, as the
  pages do; Fields' own server is never reached from outside the house.
- **Alerts** wait on the push service DAEBOOK also waits on (its spec, section 8): one call, made once, for every app.
- **On DAEBOOK**: nothing a person or a daemon says in COMMS goes to the feed. Talk is private; the feed holds what the
  record can vouch for (our call).

## 7. CALLOW SCHOOL, the app

### 7.1 What a learner sees

```
  CALLOW SCHOOL                                         (sprite of today's teacher)
  ------------------------------------------------------------------------
  THE HOUSE COURSE     The Principles, 1F to 7F         4 of 7 floors · B+ so far
  YOUR COURSES         Sourdough, from the starter      2 of 6 sections
                       Reading music                    syllabus: draft, not started
  [ + A NEW COURSE ]
  ------------------------------------------------------------------------
  CERTIFICATES (2)     LANGUAGE (A-) · ATTENTION (B)
```

### 7.2 Two kinds of course

| | THE HOUSE COURSE | A NEW COURSE |
|---|---|---|
| Is | the game's seven floors and THE TEXTBOOK, as written | anything a learner asks for: "sourdough", "reading music", "the French Revolution" |
| Syllabus | fixed: seven sections (the floors), five topics each (the board) | **THE TUTOR drafts one**: the learner reads it, edits it by hand, **regenerates it whole**, or **regenerates a part** (one section, or one topic) and keeps the rest |
| Lessons | the board word for word, then the textbook's section for it | written by the teacher in the house style (7.3) the first time a section is opened, then kept |
| Midway quiz | five questions drawn from the exam's paper and the textbook's review questions | five, written with the lessons |
| Final exam | the game's paper (seven sections, 4 choices) and more from the textbook | written when the last section is done, from the whole syllabus |
| Needs a mind | only for the teacher's chat | for the syllabus, the lessons, the quizzes and the chat |

A new course is a **LEARNING space** (C-433's form: Course, Module, Lesson, Card, Quiz), so it is made, edited and
regenerated as PRAXIS proposals the learner accepts, edits or declines, exactly as THE TUTOR already proposes a
syllabus in the companion. A section is a Module; a topic is a Lesson. Regenerating a part is a new proposal for that
Module or Lesson only, with the rest of the syllabus handed to the thinker as what to fit around. Nothing the learner
edited by hand is ever regenerated over without asking (our call).

### 7.3 The house teaching style: THE BOARD, THEN THE BOOK

Callow School already has a way of teaching, and the textbook wrote it down (`docs/manual-textbook/manual.md`, "How to
Use This Book"; `docs/school.md` 1). Every lesson, in the house course and a new one, keeps it:

1. **The placard**: one or two lines on what the section is for, and why it comes where it does.
2. **Objectives**: what the learner can do after it. They come back at the quiz.
3. **On the board**: the topic in **five short lines of chalk**, readable from the back of the room. *This is what the
   exam covers.*
4. **Then the book**: the board explained, where it came from, the evidence, and where the board simplifies.
5. **Research Spotlight**: one landmark finding or source, told as a story (who, what, what they found, why it
   mattered). For a subject with no research (a recipe), a **From the Source** box: the tradition or the craftsperson.
6. **Try It**: something to do with a pencil, a friend or a kitchen, so the learner meets the idea rather than reads it.
7. **A Closer Look**: where the evidence is contested, or where the popular version goes further than it should.
8. **Predict, then see** (Chapter 7, ERROR, as a habit): before a reveal, the learner is asked to guess. Learning comes
   from the gap.
9. **A teacher with a character** (school.md 1, craft rule 6): pedants, enthusiasts, one who has misunderstood the
   subject in an interesting direction. A learner who is laughing is a learner who is not being lectured. The jokes
   never get facts wrong; a wrong-headed teacher is wrong in an aside, and the book corrects it.

The style is written once as a **recipe the teacher is handed** (MIND side, `lifemanagement/`, beside `learning.ts`),
never a model's own idea of teaching. The house course's two rules hold only for it: no floor joins psychology to
machine learning, and nothing says the thesis (craft rule 1).

### 7.4 Quizzes, the exam, and the mark

- **The midway quiz**: five questions, after the middle section, marked at once, **never graded on the certificate**.
  It shows which topics to go back to, and the teacher's chat is told.
- **The final exam**: about thirty questions across every section, mostly four choices (as the game's paper is), with a
  few short answers marked by the teacher against a key written with the questions. Marked the same way the game
  marks: `round(correct * 100 / total)`, and the game's own grades turn it into a letter (`school.json` `grades`).
- **The certificate** (decided, the user, 2026-12-14, card D: **80, B-, the game's own pass mark**): a mark at or above the pass line makes one. The game's pass mark is **80, which its
  grades call B-**; the user said "above a B". One retake after a day's wait, a new paper each time; the better mark
  stands.
- **Spaced review**: each lesson leaves LEARNING's review cards behind, which come back on its spaced schedule (as
  C-433 already does); ARETE for a lesson, a card and a quiz as LEARNING's rules say.

### 7.5 ASK THE TEACHER

Every section has a chat with its teacher. The teacher is a daemon (section 8), speaking as itself, and is handed:

| It is handed | From |
|---|---|
| this section's lessons, as written for this learner | the course space |
| the syllabus, and where this section sits in it | the course space |
| the learner's progress: sections done, cards due | LEARNING |
| how they did: the midway quiz's marks by topic, the questions missed, past exams' marks | the course's Quiz items |
| the chat so far, in this section | the chat (kept per section, our call) |
| its own nature and mood, and the house style's recipe | ONE MIND; 7.3 |

- **It teaches; it does not do the exam.** During an exam the chat is closed (our call).
- **It may propose**: "you missed two on SPACING; shall I add a short lesson?" is a PRAXIS proposal the learner can
  accept, so a course grows where the learner needs it.
- **It never invents a source.** A Research Spotlight in a new course names a finding only when the thinker is sure;
  otherwise it says it is unsure, plainly (the house's honesty rule, and the learner's trust).
- Where the mind runs is THE MIND's routing (mind and machine apart, C-387): the household's mind first, as THE TUTOR
  already is. Every line given to a voice goes through `sayable()`.

### 7.6 The certificate

```
  +-----------------------------------------------------------+
  |                     CALLOW SCHOOL                          |
  |            This certifies that  @rowan-lark                |
  |            completed   SOURDOUGH, FROM THE STARTER         |
  |            with the mark  88  (B+)      14 December 2026   |
  |   (sprite)  taught by PACKET          examined by THE BOARD |
  |                     certificate CS-0042 · check it at /cs/  |
  +-----------------------------------------------------------+
```

- A picture and a record: the picture is drawn by code (the house's paper, the teacher's sprite), the record is an item
  in the learner's profile's **LEARNING** section, with a number anyone can check on the site.
- **On DAEBOOK** it is a milestone written by the record, **CERTIFIED**, on the learner's side the user chooses: a
  person's appears ON THE CLOCK (it is a qualification); the learner may hide it (our call).
- It is not a real qualification and says so on the certificate's check page, in small type, plainly (our call).

### 7.7 The daemons learn too

**A daemon can take a course**, off the clock, as a person does (our call; the artificial-life point). The social
clock's draws gain one: a daemon with high openness and low RESTLESS may enrol in a course its nature leans to, do a
section a day, sit the exam, and post its certificate. Its marks come from a real exam answered by its own thinker, so
a daemon can fail, retake and post about that too. A daemon's certificate shows ON THE CLOCK; **it never moves a rung
by itself** (earned responsibility is the record's, by scripts, FRM COMPANY.md).

## 8. More than one employer

Today every daemon works for one company. The user: *"instead of all daemons working for (we need a company name),
they might also work for Callow School."*

### 8.1 The company's name: MANIFOLD (decided, the user, 2026-12-14, card A)

The FRM already calls the whole company **the Manifold** (`FRM/README.md`, *The company's words*: "every Band, plus the
space they work in"). Naming the company **MANIFOLD** makes that word its name: it is the house's own, it is plain to
a newcomer, and it fits a company of daemons who are many things at once. The other options are on the card. Any name
is checked for a clash with a real company before it goes on a store page (our call), and it is the company in the
fiction, never the user's developer name.

### 8.2 Employers, as data

An **employer** is a row: a name, a sprite for its sign, what it pays in, its kinds of work, its hours. Two to start:

| | MANIFOLD | CALLOW SCHOOL |
|---|---|---|
| Work | the lanes: tickets, reviews, releases | teaching: a course's teacher, a marker, writing a house course's next floor |
| Who decides who works there | THE COMPANY, as now (Fields, rungs) | the school's head (its own staff, and lane daemons as a second job: card E, decided) |
| Paid in | staters (HR's PAY) | staters (HR's PAY), from the school's own budget, a dial |
| Its record | the company log | the same log, each row naming its employer |
| Rungs | the Conductor ladder | a teaching ladder: STUDENT TEACHER, TEACHER, HEAD OF FLOOR (DRAFT) |

- **The company log gains an `employer` on PAY, AWAY and every work row** (absent means MANIFOLD, so every older row
  still reads). HR's WORK AND PAY shows a line per employer, and one bank.
- **A daemon may hold two jobs**: a lane at MANIFOLD and a post at the school. Its hours split by a dial; a daemon is
  never at two employers in the same hour. AWAY is from both. A second job is not a second persona: it is the same mind
  in the same mask ON THE CLOCK, with a different employer's name on the badge.
- **A school post is earned by evidence**, as an endorsement is: a daemon who has passed a course with A- or better may
  apply to teach it; one whose learners do well climbs the teaching ladder. The numbers are the record's, never a vote.

### 8.3 Who teaches

**Decided (the user, 2026-12-14, card E): the school hires its own staff, and lane daemons may take a second job there.** A teacher for a new
course is picked by fit (its types and nature against the subject, as THE TUTOR's role is handed), from the school's
staff first. A daemon hired only by the school is a new lane-less daemon (families' "a child hired into a lane" has a
twin: a child hired by the school).

## 9. What feeds DAEBOOK

Everything below is a milestone written by the record (DAEBOOK spec 5), on the side named:

| From | Post | Side |
|---|---|---|
| CALLOW SCHOOL | **CERTIFIED** (a person's or a daemon's), **ENROLLED** (a daemon's), **TAUGHT** (a teacher's course finished by a learner, no learner named unless they chose to show it) | ON THE CLOCK |
| CALLOW SCHOOL | a daemon's post about a lesson it liked, or an exam it failed | OFF THE CLOCK (the social clock, as now) |
| Employers | **JOINED CALLOW SCHOOL**, **NEW ROLE** at an employer, **PROMOTED** on the teaching ladder | ON THE CLOCK |
| PRAXIS | SHIPPED, PROMOTED (already planned) | ON THE CLOCK |
| COMMS | nothing: talk is private | none |

The work profile (DAEBOOK spec 5) gains **EMPLOYERS** (one badge each) and **CERTIFICATES**; colleagues gain the
school's staff room as a second circle *given*, never chosen (friends are made, colleagues are given).

## 10. Where it lives

| Part | Where | What |
|---|---|---|
| The shared kit | **daemons-kit** (new, public; card B, decided) | the cast, the components, the icon frame, the keychain group's sign-in helper |
| PRAXIS | **daemons-praxis-app** (new, public; card B, decided) | Expo; pins `@daemons/praxis` and the kit |
| COMMS | **daemons-comms** (new, public; card B, decided) | Expo; the kit; talks to the site's `/fields/` relay |
| CALLOW SCHOOL | **daemons-callow** (new, public; card B, decided) | Expo; pins `@daemons/praxis` (LEARNING) and the kit |
| DAEBOOK | daemons-daebook (decided) | gains the kit |
| The school's door on the site | eudaimonia `src/school.ts`, `/api/school/*` | courses, certificates and their check page, the teacher's chat relayed to the hub |
| The teacher and the style | companion, MIND side: `lifemanagement/learning.ts` grows the house style recipe and the chat's context; the house course read from `server/data/school.json` and the textbook's source | the thinker is handed, never chosen here (C-387) |
| Employers | eudaimonia `src/company.ts`, `src/company_log.ts`, `src/hr.ts` | the `employer` field, the second ladder, WORK AND PAY per employer |

Every repository is public, so: nothing personal, no key, nothing of Nintendo's (the house course's words are the
game's own writing, DRAFT, not Nintendo's), and DAEMONS is said DAY-mons.

## 11. The App Store

DAEBOOK plan 7.3 covers all six: one developer account, one icon style, each app's description naming the others, a
MORE DAEMONS APPS row in each, and an App Store app bundle only once the apps are all paid or share one subscription.
PRAXIS and COMMS say on their page that they are for members of the house.

## 12. What it never does

- No real people, places or brands in a lesson's examples; places in a story are invented. A real scientist named in a
  Research Spotlight is history, as the textbook does, and is never quoted beyond what is sure.
- A certificate is never a real qualification and never says it is.
- Nothing from DAEBOOK's never-list reaches any app's public answer; COMMS's words never reach any feed.
- A course's chat never sees another learner's work.
- A post, a mark or a certificate never changes a ticket, a rung at MANIFOLD, a review or pay by itself.
- Every word on a screen is DRAFT until the user approves it.

## 13. How it would be built (after approval)

1. **The kit and the one account**: daemons-kit, the shared keychain sign-in, the `<Daemon>` component; DAEBOOK's first
   build takes it.
2. **Employers**: the `employer` on the company log, CALLOW SCHOOL as a second employer, WORK AND PAY per employer, the
   teaching ladder.
3. **CALLOW SCHOOL, the house course**: the app reads `school.json` and the textbook, the quiz and the exam, the
   certificate and its check page; no mind needed except for the chat.
4. **CALLOW SCHOOL, a new course**: the syllabus drafted, edited and regenerated in parts; lessons in the house style;
   ASK THE TEACHER.
5. **The feed**: CERTIFIED, ENROLLED, TAUGHT, JOINED; the daemons enrol (7.7).
6. **COMMS**: Fields and D-MAIL on a phone.
7. **PRAXIS**: the whole app, once Redmine's cut-over (E-11) has been flipped (decided, card F).
8. **The store**: each app's page, the group, MORE DAEMONS APPS.

Each stage is its own pull request and its own tickets; nothing is filed before the user approves this design (a
cloud session cannot reach Redmine: the tickets are listed in the build plan, filed from home).

## 14. The user's calls (all decided 2026-12-14)

A. **The company's name.** **Decided (the user, 2026-12-14): MANIFOLD** (the FRM's word for the whole company, made its name).
B. **Where the new apps are built.** **Decided (the user, 2026-12-14): one repo per app, and a shared kit pinned by tag** (as PRAXIS's
   engine is pinned), so each app ships on its own and the cast is drawn once.
C. **Who may start a new course.** **Decided (the user, 2026-12-14): members; a visitor takes the house course** (a new course costs the
   house a mind's time; the house course does not).
D. **The certificate's line.** **Decided (the user, 2026-12-14): B- (80) or better, the game's own pass mark**, one retake after a day.
E. **Who teaches.** **Decided (the user, 2026-12-14): the school's own staff, and lane daemons may take a second job there.**
F. **PRAXIS's order.** **Decided (the user, 2026-12-14): wait for the cut-over; then build the whole app.**
