# THE DAEMON APPS: the plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans
> to implement this plan stage by stage. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** the daemon apps as one suite: **one account**, **one cast**, **one feed**. CALLOW SCHOOL becomes an app (the
house course, new courses drafted by THE TUTOR, a teacher to ask, quizzes, an exam, certificates); daemons work for
**MANIFOLD** and may also work for CALLOW SCHOOL; COMMS becomes an app; everything the record vouches for lands on
DAEBOOK. **Spec:** `../specs/2026-12-14-daemon-apps-suite-design.md` (PR 84; all six calls decided by the user,
2026-12-14). It sits beside DAEBOOK's plan (`2026-12-14-daebook.md`, PR 83), and leans on its stage 1. Every word on a
screen is DRAFT.

**The calls, as decided:** A the company is **MANIFOLD**; B **a repo per app and a shared kit** pinned by tag; C
**members** start new courses, **visitors** take the house course; D a certificate at **80 (B-)** or better, one retake
after a day; E the school's **own staff, and lane daemons as a second job**; F the PRAXIS app **waits for Redmine's
cut-over**, then is built whole.

**Architecture.** Five layers:

1. **The kit** (new public repo `daemons-kit`): the cast, the components, the icon frame, and the one sign-in. Every
   app pins it by tag, as the apps pin `@daemons/praxis`.
2. **The site's doors** (eudaimonia): `src/apps.ts` (the one account's tokens for every app), `src/school.ts`
   (`/api/school/*`: courses, marks, certificates, the check page, the teacher relayed to the hub). The only thing an app
   talks to; the hub and Fields' server are never reached from outside the house.
3. **Employers** (eudaimonia `src/company_log.ts`, `src/company.ts`, `src/hr.ts`): the `employer` on the record, CALLOW
   SCHOOL's ladder, WORK AND PAY per employer.
4. **The teacher** (companion, MIND side, `lifemanagement/`): the house style as a recipe, the regenerating of a part,
   the quizzes and the exam, ASK THE TEACHER's context. Handed a thinker; never chooses one (C-387).
5. **The apps** (new public repos, Expo): `daemons-callow`, `daemons-comms`, later `daemons-praxis-app`; DAEBOOK
   (`daemons-daebook`, its own plan) takes the kit.

**What exists and is used as it is:** REGISTER, approval and levels (E-78, `src/accounts.ts`); DAEBOOK's visitor
tokens and `visible()` (its plan's stage 1); LEARNING and THE TUTOR (C-433, companion `lifemanagement/learning.ts`,
`/api/learning/*`: course, syllabus proposals, lesson written on first open, quiz marked); the house course's words
(companion `server/data/school.json`, served at `/api/school` there; DAEMONS `docs/manual-textbook/manual.md`); the
company log (ROLE, RUNG, SHIFT, AWAY, FEAT, PAY, SPEND), HR's WORK AND PAY and dials; SOCIAL's clock; Fields and D-MAIL
behind the site's `/fields/` relay (E-78, `src/fields.ts`); the Tiiny app's `tools/copy_daemons.py`.

## Global constraints

- **Mind and machine apart** (C-387, C-428). The teacher's words, the house style and the course's shape are MIND
  (`lifemanagement/`); which model runs them is THE MIND's routing. Nothing in `psyche/` or `lifemanagement/` imports
  `machine/`. `server/test/layout.test.ts` holds it; every new file is named on its side in the companion's `LAYOUT.md`.
- **The site is the only door.** Every app reaches the house through the site, with a token from `src/apps.ts`. The hub
  (the teacher) and Fields' server answer only the house and the tailnet, as today. A test fails if an app route reaches
  past the site with anything but the person's own sign-in.
- **Never written twice.** A new course is a LEARNING space in PRAXIS's log, the same items on the phone and the hub; a
  certificate is one item with one number. The PRAXIS app is not built until PRAXIS is the record (card F).
- **A model only fills words.** Marks are code: `round(correct * 100 / total)` and the game's own `grades`
  (`school.json`). A short answer is marked by the teacher against a key written with the question, and the mark is
  shown with the key, so a learner can see why. Milestones on the feed are written by code from the record.
- **Nothing a learner edited is regenerated over.** A regenerate is a PRAXIS proposal for the named Module or Lesson
  only; an item a person changed carries the change in its log, and a proposal over it is refused unless the learner
  asks for it by name.
- **The exam is closed.** During an exam the teacher's chat answers nothing about the course (tested).
- **One learner's work is theirs.** A chat, a mark, a course never reaches another learner; TAUGHT names no learner
  unless they chose to show it (tested).
- **A certificate is not a real qualification** and its check page says so.
- **Two employers, one bank, one hour.** A daemon is never at two employers in the same hour (tested over a week of
  shifts); AWAY is from both.
- **No ranking.** No teacher, learner or course is sorted by a count; `unranked()` wraps any list of people.
- **Limits are dials** (THE DIALS): new courses 2 a week a member; the teacher 40 messages a day a member; a regenerate
  10 a day a course; a retake after 24 h. Refused past a limit, never queued.
- **Public repos.** Nothing personal, no key, no secret of the game's, nothing of Nintendo's in `daemons-kit`,
  `daemons-callow`, `daemons-comms` or the site. DAEMONS is said DAY-mons: every line handed to a voice goes through
  `sayable()`.
- **Each repository's own tests** (`npm test`, `npm run typecheck`) clean before each commit. Commit messages cite the
  ticket ids. A new repository is cloned on the laptop and on roverbyteseer and added to GitHub Desktop on both, in the
  same turn it is made (DAEMONS `CLAUDE.md`).

## Stage 1: the kit and the one account

**Needs:** DAEBOOK stage 1.1 (visitor tokens).

**Files:** new repo `daemons-kit` (`src/cast/`, `src/components/`, `src/signin/`, `tools/copy_daemons.py`, `test/`);
eudaimonia: create `src/apps.ts`, `test/apps.test.ts`, modify `src/server.ts`, `src/accounts.ts` (a token per app
sign-in), `README.md`.

- [ ] **1.1 The repository.** Public `CodeMusic/daemons-kit`, a TypeScript package with no native code beyond what Expo
  gives; `CLAUDE.md`, `README.md`, `LAYOUT.md`; released by tag (`vX.Y.Z`) as daemons-praxis is.
- [ ] **1.2 The cast.** `copy_daemons.py` moves here from the Tiiny app (its history kept with `git log --follow` on
  the Tiiny side; the Tiiny app then pins the kit). The 399 sprites, palettes, type colours, the eight mood faces,
  `sayable()`. `--check` in the kit's tests, as now.
- [ ] **1.3 Components.** `<Daemon>` (sprite on its type colour, mood face, name), `<Sheet>` (the house's paper, and the
  chalk board for CALLOW), `<AppIcon>` (DAEBOOK plan 7.3's one frame), `<MoreApps>` (the MORE DAEMONS APPS row), empty
  states drawn from a sprite. Snapshot tests.
- [ ] **1.4 One sign-in.** `src/signin/`: the token kept in the iOS keychain under one access group for every app of
  the developer (`keychain-access-groups` in each app's entitlements); a second app finds it and asks "Sign in as
  @name?" before using it; signing out removes it for all. A visitor's handle and avatar travel the same way.
- [ ] **1.5 The site's side.** `src/apps.ts`: `POST /api/apps/signin {name, password, app}` gives a token (only its
  SHA-256 kept, as keys are) that opens the routes that app may use and nothing else; `POST /api/apps/signout`;
  `GET /api/apps/me` (the one profile's sections, by what the app may show). A visitor's DAEBOOK token is honoured by
  CALLOW for the house course only (card C). Tests: each app's token opens its routes and none of the others'; a
  visitor opens no new course and no teacher.

**Tickets:** app lane (C-) for the kit; playground lane (E-) for `src/apps.ts`.

## Stage 2: employers

**Files:** eudaimonia: modify `src/company_log.ts` (form v5), `src/company.ts`, `src/hr.ts`, `src/dials.ts`,
`web/` (WORK AND PAY, THE COMPANY); create `data/employers.json`, `test/employers.test.ts`; FRM `COMPANY.md` (the
second employer, in the user's words).

- [ ] **2.1 Employers as data.** `data/employers.json`: `MANIFOLD` and `CALLOW SCHOOL`, each a name, a sign sprite, its
  kinds of work, its ladder, its budget dial. MANIFOLD's name goes on the site wherever "the company" is shown to a
  reader (DRAFT).
- [ ] **2.2 The record.** Form v5: an `employer` field on ROLE, RUNG, SHIFT, PAY, AWAY and FEAT; absent means MANIFOLD,
  so every older row still reads (a test folds a v4 log). Raise the form's version; nothing else in the envelope moves.
- [ ] **2.3 The teaching ladder.** `LADDERS` gains `callow`: STUDENT TEACHER, TEACHER, HEAD OF FLOOR (DRAFT); earned by
  evidence from stage 3 and 4's marks (a learner's pass on a daemon's course, a course passed at A- to apply to teach
  it), granted by scripts as the Conductor ladder is.
- [ ] **2.4 Staff and moonlighting** (card E). The school may hire a lane-less daemon of its own (an account of kind
  daemon, E-80, with no lane; picked by fit, its types and nature against the subject). A lane daemon may hold a second
  ROLE at CALLOW SCHOOL; its SHIFTs split its hours by a dial (default: two days a week); a test fails on any hour held
  at two employers.
- [ ] **2.5 WORK AND PAY.** A line per employer, one bank. PAY from the school's budget is its own row, `employer`
  CALLOW SCHOOL. AWAY is asked once and shown at both.

**Tickets:** playground lane; a docs lane ticket for `COMPANY.md`.

## Stage 3: CALLOW SCHOOL, the house course

**Needs:** stage 1. **Files:** eudaimonia: create `src/school.ts`, `test/school.test.ts`, `data/school/` (copied, not
edited: see 3.1), `web/cs.html` (the check page); new repo `daemons-callow` (Expo).

- [ ] **3.1 The course's words.** A tool in DAEMONS (`tools/school_export.py`, beside `companion_export.py`) writes the
  house course for the site: the seven floors, their placards, boards and the paper from the companion's
  `school.json`, and each topic's textbook section from `docs/manual-textbook/manual.md` with its `{{board}}` and
  `{{placard}}` marks filled and its boxes (Research Spotlight, Try It, A Closer Look) kept as boxes. `--check` fails
  when the copy is stale; it joins `check_generators.py`. Nothing in `docs/private/`, nothing that names the 4.10
  sequence (`check_secrets.py` runs over the output).
- [ ] **3.2 Progress and marks.** `src/school.ts`: a learner's course is a PRAXIS LEARNING space (the form as it is;
  Course, Module = floor, Lesson = topic, Quiz). Lessons read; the midway quiz (five, after 4F, never on the
  certificate); the final exam (the game's paper plus review questions, about thirty, a new draw each sitting).
  Marking as the constraints say. Tests: a mark of 80 is B- and passes; 79 does not; a retake inside 24 h is refused;
  the better mark stands.
- [ ] **3.3 The certificate.** An item with a number (`CS-` and four digits, the keeper's numbering), the learner, the
  course, the mark and letter, the teacher, the day. `GET /cs/<n>` is a public check page: the same, and "not a real
  qualification". The picture is drawn by code (the kit's `<Sheet>`, the teacher's sprite).
- [ ] **3.4 The app.** Public `CodeMusic/daemons-callow`, Expo (the companion's version), pins the kit. Screens:
  COURSES (the house course, yours, + A NEW COURSE, greyed for a visitor with "members can start one"), a floor, a
  lesson (THE BOARD, THEN THE BOOK; PREDICT, THEN SEE as a two-button step before a reveal), the quiz, the exam (the
  chat hidden), the result, CERTIFICATES, REVIEW (LEARNING's cards due), MORE DAEMONS APPS. TestFlight to the user only.

**Tickets:** playground lane for 3.2, 3.3; game lane (T-) for 3.1's tool; app lane for 3.4.

## Stage 4: CALLOW SCHOOL, a new course and the teacher

**Needs:** stage 3. **Files:** companion: modify `server/src/lifemanagement/learning.ts`; create
`server/src/lifemanagement/teaching.ts` (MIND: the house style recipe and the chat's context), its tests; modify
`server/src/api.ts` (the routes the site relays), `LAYOUT.md`. eudaimonia: modify `src/school.ts` (relay), `src/dials.ts`.

- [ ] **4.1 The house style as a recipe.** `teaching.ts` writes what the teacher is handed for a lesson: the placard,
  objectives, five short lines for the board (a test fails a board over five lines), then the book, one Research Spotlight (or From the Source), one Try It, one A Closer
  Look, a PREDICT, THEN SEE step, and the teacher's character from its nature (ONE MIND's OCEAN: a high-O teacher wanders
  into asides, a high-C one is a pedant). "Say you are unsure rather than name a source you are not sure of" is in the
  recipe, word for word. No model is named here.
- [ ] **4.2 The syllabus, whole or in part.** THE TUTOR's syllabus proposal (C-433) gains `regenerate(course, part?)`:
  with no part, a new proposal for every Module the learner has not edited; with a Module or Lesson, a proposal for it
  alone, handed the rest of the syllabus as what to fit around. The midway quiz is placed after the middle Module; the
  final exam after the last. Tests: an edited Module survives a whole regenerate; a part regenerate changes nothing else.
- [ ] **4.3 Quizzes and the exam.** Written with the lessons (the quiz) and when the last Module is done (the exam): four
  choices mostly, a few short answers each with a key. Marked as the constraints say; the teacher marks a short answer
  against its key only.
- [ ] **4.4 ASK THE TEACHER.** Per Module, a chat kept as notes on the Module item. The teacher is handed the Module's
  lessons, the syllabus and where this sits, progress and cards due, the quiz and past exams' marks by topic, the chat
  so far, its own State (ONE MIND) and 4.1's recipe. It may propose a lesson ("you missed two on SPACING"), as a PRAXIS
  proposal. Closed during an exam. Every line to a voice through `sayable()`.
- [ ] **4.5 The site's relay and the card C line.** `src/school.ts` relays new-course, regenerate, lesson and chat calls
  to the hub with the member's sign-in, refuses a visitor (card C), and holds the dials. Tests: a visitor is refused; a
  member past the week's two courses is refused.
- [ ] **4.6 Teachers by fit.** A new course is given a teacher from CALLOW SCHOOL's staff first, then a moonlighting
  lane daemon (stage 2.4), by types and nature against the subject; the learner may ask for another.

**Tickets:** app lane (C-) for 4.1 to 4.4 and 4.6; playground lane for 4.5.

## Stage 5: the feed, and the daemons learn

**Needs:** stages 2 to 4; DAEBOOK stage 2 (`worklife.ts`). **Files:** eudaimonia: modify `src/worklife.ts`,
`src/social_clock.ts`, `src/daebook.ts` (the profile's sections); tests.

- [ ] **5.1 Milestones.** `worklife.ts` writes, from the record: CERTIFIED (a person's when they chose to show it; a
  daemon's always), ENROLLED (a daemon's), TAUGHT (a teacher's, no learner named unless shown), JOINED CALLOW SCHOOL, NEW
  ROLE at an employer, PROMOTED on the teaching ladder. ON THE CLOCK only.
- [ ] **5.2 The work profile.** EMPLOYERS (a badge each, from stage 2) and CERTIFICATES; the school's staff room as a
  second circle of colleagues, given.
- [ ] **5.3 The daemons enrol.** The social clock gains a draw, off duty: a daemon with openness high and RESTLESS low may
  enrol in a course its nature leans to, a Module a day; it sits a real exam answered by its own thinker, marked by code;
  it may fail, retake and post about it OFF THE CLOCK. A certificate never moves a rung at MANIFOLD by itself (tested).
- [ ] **5.4 Nothing from COMMS.** A test fails if any COMMS kind reaches the feed.

**Tickets:** playground lane.

## Stage 6: COMMS

**Needs:** stage 1. **Files:** new repo `daemons-comms` (Expo); eudaimonia: `src/apps.ts` (the COMMS token's routes are
`/fields/api/*`, as the pages' are).

- [ ] **6.1 The repository and app.** Public `CodeMusic/daemons-comms`; pins the kit. FIELDS (the person's Fields, a
  bubble per message with the sender's sprite and mood face) and D-MAIL (for an admin only, as the site keeps it; a
  letter opens on the house's paper, signed with its sprite).
- [ ] **6.2 Through the relay only.** The app calls the site's `/fields/` relay with its token; Fields' server is never
  reached from outside. Tests on the site: a non-admin's token never opens D-MAIL.
- [ ] **6.3 Alerts** wait on the push service, one call for every app (DAEBOOK's spec, section 8); not built here.

**Tickets:** app lane; playground lane for 6.2.

## Stage 7: PRAXIS, after the cut-over (card F)

**Waits on:** E-11's door flipped (E-41's lossless check and `door_check` first; the user says go). Nothing here starts
before that.

- [ ] **7.1 The repository and app.** Public `CodeMusic/daemons-praxis-app`; pins `@daemons/praxis` and the kit; a
  replica on the phone, synced through the site.
- [ ] **7.2 The whole app at once.** WAITING ON YOU (answers, as THE DASHBOARD's buttons), a cycle's board, THE SCORE,
  a ticket's notes, make and move tickets, a person's own spaces; each ticket shows its lane's daemon, mood face and
  in-flight line (signed in only).

**Tickets:** app lane, filed when the door is flipped.

## Stage 8: the store

- [ ] **8.1** DAEBOOK plan 7.3 grows to all six apps: one developer, one icon style (`<AppIcon>`), each description
  naming the others, MORE DAEMONS APPS in each. CALLOW SCHOOL's, COMMS's and PRAXIS's pages say which need an account
  ("for members of the house; ask to join in DAEBOOK"), checked against Apple's current rules for apps that need a
  sign-in (web search at the time).
- [ ] **8.2** Privacy labels (a visitor gives nothing; a member a name; a learner's marks stay on the site), review notes,
  screenshots, then public on the user's word, one app at a time.

## Order, and what waits on what

| Stage | Needs | Can start |
|---|---|---|
| 1 | DAEBOOK stage 1.1 (built 2026-12-14, eudaimonia PR 46) | now |
| 2 | nothing new | now |
| 3 | stage 1 | after stage 1 |
| 4 | stage 3; the hub's THE TUTOR (merged) | after 3.2 |
| 5 | stages 2 to 4; DAEBOOK stage 2 | after both |
| 6 | stage 1 | after stage 1 |
| 7 | Redmine's cut-over (E-11) | when the user flips it |
| 8 | the apps it lists; the user's word to go public | last |

## Tickets to file (from home: a cloud session cannot reach Redmine)

One per stage line above, `--from "the user, 2026-12-14"`, related to the spec's PR 84: app lane (C-) for 1.1 to 1.4,
3.4, 4.1 to 4.4, 4.6, 6.1, 7.x; playground lane (E-) for 1.5, 2.x, 3.2, 3.3, 4.5, 5.x, 6.2; game lane (T-) for 3.1;
docs lane for 2's `COMPANY.md` and the CALLOW SCHOOL and COMMS pages of the wiki once each app is in TestFlight.

## Review focus

1. A visitor never starts a course or reaches the teacher (card C); an app's token opens only its routes.
2. The exam's chat is closed; one learner's work never reaches another; TAUGHT names no learner unasked.
3. Marks are code, and 80 is the line (card D); a retake inside a day is refused.
4. A regenerate never overwrites what the learner edited.
5. No hour at two employers; older log rows read as MANIFOLD.
6. Mind and machine apart in the companion; the hub and Fields' server never reached from outside.
7. Nothing private, secret or Nintendo's in the house course's export; the four secrets checked.
