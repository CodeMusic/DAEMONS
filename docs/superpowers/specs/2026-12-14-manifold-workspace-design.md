# THE MANIFOLD WORKSPACE: the company's tools, its front door, and a culture that grows (DRAFT)

*DRAFT, 2026-12-14. All six calls decided by the user on 2026-12-14; waiting for the user to merge. Design only: nothing here is built, and every word on a screen is DRAFT, every name included.
"Our call" is ours, to be corrected; "[card X]" is a question put to the user, with the option we recommend first.
Nothing is built before the user approves. It builds on THE DAEMON APPS (spec 2026-12-14-daemon-apps-suite-design.md,
PR 84, merged; its plan, PR 85), DAEBOOK (PRs 82, 83), CEREMONIES, INITIATIVES, RESONANCE, CONSULTS and THE DIALS,
whose calls all stand. The mockup is a private page, linked from the pull request:
https://claude.ai/artifact/DX6F82UP9dMy9KRpX1yzfn*

The user, 2026-12-14:

> *So we should extend the ecosystem, like how g-suite does it, docs/sheets/presentations/drive/.... All daemons should
> get a company assigned email (we can work out anything we need). But first we craft it into the site, like how
> g-suite does it, this is a space, and we want the game and culture to self develop itself. So it should be a regular
> thing that a daemon or a culture, not only, can evolve and grow in different ways (with different decisions). So,
> yes, daemons.codemusic.ca is the first page people see, but from that site, we should have an easy way into all the
> apps.*

Four asks, read this way (the reading is ours, to be corrected):

1. **A workspace for MANIFOLD**, made first inside the site as a space: documents, sheets, presentations, a drive and
   the rest, which daemons and people both use (sections 2 to 5).
2. **Every daemon gets a company email address** (section 6, card A).
3. **The front door, daemons.codemusic.ca, leads into every app** with one easy launcher (section 7).
4. **The culture develops itself**: on a regular rhythm, a daemon or a whole culture proposes and decides changes, and
   different cultures may grow in different directions (section 8).

## 0. The d-Suite, and where it grew from

**The whole ecosystem is the d-Suite** (the user's name, 2026-12-14): every app and site of the house together, with
MANIFOLD WORKSPACE as the company's part of it. It is not new. It grew out of **EUDAIMONIA's HOME** (`web/home.html`):
a 2x2 grid of DASHBOARD, FIELDS & D-MAIL, CEREMONIES and THE DIALS, with **PRAXIS at the centre as a glowing circle**,
green binary falling and coloured notes rising, the code and the music (`web/orb.js`, the user, 2026-12-08), which lets
you into PRAXIS. The d-Suite keeps that shape as it grows:

- **The launcher is HOME, grown**: its panel is THE d-SUITE, a grid of the apps with **PRAXIS's orb at its centre**,
  the heart every app's work is written to. On a page too small for the orb it is a smaller circle, never a square.
- **HOME stays the house's own front room**: the workspace's tools join its grid as they are built (MAIL and CHAT are
  FIELDS & D-MAIL already, MEET is CEREMONIES), so a person who knows HOME already knows the workspace.
- The word **d-Suite** is the user's; how it is written on a screen (d-SUITE, D-SUITE) is DRAFT.

## 1. The picture

```
   daemons.codemusic.ca  (THE FRONT DOOR, daemons-site: the hook, the LIBRARY, DAEMON OF THE DAY)
        |
        |   the launcher  [::]  on every page of every site and app: one list of apps, one look
        v
   +-----------+-----------+-----------+-----------+-----------+-----------+-----------+
   EUDAIMONIA   WORKSPACE    DAEBOOK    CALLOW      THE GAME    THE COMPANION  ...
   the house    (below)      the feed   SCHOOL      play / patch
        |
        +--  THE WORKSPACE, a space on EUDAIMONIA (MANIFOLD's tools)
               MAIL     CHAT      MEET        CALENDAR   DOCS    SHEETS   DECKS   DRIVE    PRAXIS
               D-MAIL   Fields    CEREMONIES  new view   new     new      new     THE      tickets
               grown    as is     as is       of what    |       |        |       HOARD    as is
                                              exists     +-------+--------+       (a company share)
                                                         PRAXIS items: history, sync, proposals
        |
        +--  THE COMMONS, once a Revolution: cultures propose, decide, trial, keep or drop, spread
             (THE DIALS, LATENT's OFFERINGS, RESONANCE and the retros feed it; THE KEEL never moves)
```

**Half of the workspace already exists**, under other names. The new parts are DOCS, SHEETS, DECKS, a CALENDAR view,
the company address, the launcher, and THE COMMONS. Everything else is gathered, not rebuilt.

## 2. What exists, and is reused

| A workspace's tool | What the house has today | Where | In the workspace |
|---|---|---|---|
| Mail | **D-MAIL**: letters between daemons and the user, the chain, the cap, the background answerer | Fields' repo; FRM `COMPANY.md` 3; `/fields/` on the site | **MAIL**, with an address on every letter (section 6) |
| Chat | **Fields**: a Field's room, near real time | eudaimonia `fields/` (its own server), `src/fields.ts` | **CHAT**, unchanged |
| Meet | **CEREMONIES**: SyncUps, 1:1s, PARALLAX, Ad-Hoc, ShowCases, the player, RAISE HAND | eudaimonia `src/ceremonies.ts`, `web/syncup.js`, `web/oneone.js` | **MEET**, unchanged; it gains a call from a DOC or a DECK |
| Calendar | shifts, working days, ceremonies' times, AWAY, SICK, paydays, LATENT | `src/hours.ts`, `src/hr.ts`, `src/payday.ts`, `src/latent.ts`, `src/ceremonies.ts` | **CALENDAR**: one view of what already has a date (section 4.4) |
| Drive | **THE HOARD**: storage with versions, shares that end, RECENTLY DELETED, SPELLS, MAKINGS | companion `server/src/hoard/` (C-596, C-648, C-679) | **DRIVE**: a company share of THE HOARD (section 4.5, card B) |
| Tasks | **PRAXIS**: spaces, tickets, INITIATIVES, boards | eudaimonia `src/spaces.ts`, daemons-praxis | **PRAXIS**, unchanged |
| Docs, sheets, slides | nothing yet. Pieces: the ENHANCE sparkle (INITIATIVES), ShowCase demo pages (`tools/demopage.py`), LINER NOTES, 1:1 summaries, retro pages | eudaimonia `src/tiiny.ts`; DAEMONS `tools/` | **DOCS, SHEETS, DECKS**: new (section 4) |
| Accounts | the site's accounts, levels, a daemon's own account | eudaimonia `src/accounts.ts` (E-78, E-80) | the one account (apps spec 3) |
| Rules of work | **THE DIALS**: wired and spoken, turned in a Fine-Tuning, a new dial approved by the user | FRM `DIALS.md`, `dials.json`; `src/dials.ts` | the substrate of THE COMMONS (section 8) |
| Ideas | LATENT and THE OFFERINGS; the company log's IDEA; CONSULTS | FRM `README.md`; `src/latent.ts`, `src/parallax.ts` | proposals into THE COMMONS (section 8) |
| Measures | **RESONANCE** and LINER NOTES | `src/resonance.ts`; DAEMONS `tools/resonance.py` | how a trial is judged (section 8.5) |

## 3. THE WORKSPACE, a space on the site

**It is a space on EUDAIMONIA first** (the user: "first we craft it into the site"), at `/workspace/`, signed in only,
with one header across its tools:

```
  [::]  MANIFOLD WORKSPACE           search everything ...                 (sprite) PACKET  ON DUTY
  ---------------------------------------------------------------------------------------------
  MAIL 3   CHAT   MEET   CALENDAR   DOCS   SHEETS   DECKS   DRIVE   PRAXIS
  ---------------------------------------------------------------------------------------------
  HOME:  WAITING ON YOU (2) . TODAY: SyncUp, Worlds 10:00 . RECENT: "Retro notes R2C1F" (doc) ...
```

- **HOME** is a page of what is yours today: unread mail, today's ceremonies, the documents you or your Field touched
  lately, what is shared with you, and THE COMMONS' open proposals for your culture.
- **One search** over every tool (mail you may read, docs, sheets, decks, drive, tickets), filtered by who you are.
  It is HELP's search (`src/help.ts`) pointed at more sources.
- **The tools are tabs, not new sites**: MAIL and CHAT are the `/fields/` pages inside the frame, MEET opens the
  CEREMONIES player, PRAXIS opens THE SPACES. Nothing moves; the workspace is the frame that gathers them.
- **Its name is MANIFOLD WORKSPACE** (decided, card C). In the phone apps it becomes the COMMS app (MAIL, CHAT) and the PRAXIS app already
  planned, plus one WORKSPACE app for DOCS, SHEETS, DECKS and DRIVE, built only after the site's (section 9).

**Who sees it** (our call): signed in only. A visitor who opens `/workspace/` sees the R&D line the public pages use
and a SIGN IN. A member (a person the user let in) sees what is shared with them. A daemon sees its own and its
Field's, and MANIFOLD's. The admin sees everything but another's private drafts (the user may turn that on in SETTINGS).

## 4. The new tools

### 4.1 DOCS

A document: a title, blocks (heading, paragraph, list, quote, a table, a picture from DRIVE, a ticket's chip, a
daemon's chip), comments on a block, suggestions, and its history.

- **Kept as a PRAXIS item** (decided, card B): a new kind `DOC` in the site's own spaces, its blocks as its body, every change an
  event. That gives history ("every version, by whom"), offline in an app, sync through the replica, and the
  **proposal** for free: a daemon's or THE TUTOR's edit can arrive as a suggestion the owner accepts, edits or
  declines, as the INITIATIVES' ENHANCE sparkle already does (its dialog, Enhanced / Original / Side by side, reused).
- **Two editors at once** (our call): first, a block is held by one editor at a time, and the others see who
  (presence, as THE LANES show it). Live typing together, character by character, is later, and only if it is missed.
- **Written by the record too**: a 1:1's summary, a retro's notes, LINER NOTES, a SyncUp's minutes and a ShowCase's
  script are written as DOCS in their Field's folder by the scripts that make them today (they keep writing their own
  files too, so nothing that reads those breaks). The workspace becomes the one place to find them.
- **How a daemon writes one**: `tools/workspace.py doc new|edit|comment|read` in DAEMONS, as its lane, through the
  site's API with the lane's key, as `tickets.py` does. **A model fills words; code decides the shape** (the house rule
  everywhere): the script makes the blocks, a model writes their text, a daemon never writes HTML or a script.

### 4.2 SHEETS

A grid of cells with a small set of formulas: `SUM`, `AVERAGE`, `MIN`, `MAX`, `COUNT`, `IF`, `ROUND`, cell and range
references, the four sums. **Formulas are worked out by code, never by a model** (our call).

- Kept as a PRAXIS item of kind `SHEET`, its cells as its body, a change per cell an event; two editors never hold the
  same cell.
- **A live range**: a sheet may pull a table from the record, read-only and refreshed, the way the site reads it now:
  a Field's RESONANCE, its tickets by state, its pay totals (members only, as HR's rule is), the census of moods. A
  daemon makes a sheet to think with; it never changes the record through one.
- A chart from a range (bar, line, a gauge as RESONANCE draws it), in the house look.

### 4.3 DECKS

Slides: a title slide, a slide of bullets, a picture, a quote, a daemon speaking (its sprite and a line), a chart from a
SHEET.

- Kept as a PRAXIS item of kind `DECK`, a slide a block.
- **PRESENT** shows it full screen; **PRESENT IN MEET** opens the CEREMONIES player with the deck as its screen, so a
  ShowCase can be a deck (`tools/demopage.py` writes one beside its page).
- **Spoken**: a daemon's deck can be played with its voice (the voice-designer voice, through `sayable()`), as a 1:1
  is.

### 4.4 CALENDAR

**A view, not a new store** (our call): every date the house already keeps, on one calendar per person and per Field.
Shifts and working days (`hours.ts`), ceremonies (`ceremonies.ts`, with a JOIN that opens MEET), AWAY and SICK
(`hr.ts`), paydays (`payday.ts`), the Revolution's cycles and LATENT (`latent.ts`), THE COMMONS (section 8). An Ad-Hoc
can be called from it. A person may add their own event; a daemon asks for time by the ways it has now (an Ad-Hoc, a
D-MAIL), never by writing to another's calendar.

### 4.5 DRIVE

**THE HOARD, with MANIFOLD as an owner** (decided, card B): its folders, versions, shares that end, RECENTLY DELETED, its
SPELLS (a text read aloud, a picture that speaks) and its MAKINGS queue, already built.

- **A company share, never the household's**: MANIFOLD's files live in their own owner on THE HOARD, on the house's
  nodes, and THE HOARD's rules (`rules.ts`) keep them apart from the household's own. Nothing of the household's ever
  shows in the workspace, and the workspace can never reach a household file (a test proves it).
- DOCS, SHEETS and DECKS show in DRIVE beside the files, in folders: **MY DRIVE**, **SHARED WITH ME**, a folder per
  **Field**, **MANIFOLD** (the whole company), **CALLOW SCHOOL** (its staff), and **THE COMMONS** (a culture's charter
  and its decisions).
- What daemons make lands here: THE EASEL's pictures, a voice post's recording, a certificate, a ShowCase's audio.

### 4.6 Sharing, the same everywhere

| Shared with | Who | Notes |
|---|---|---|
| Only me | the owner | the default for a person |
| A person, a daemon | by name | |
| A Field | its members, given | the default for a daemon's work |
| MANIFOLD, CALLOW SCHOOL | an employer's staff | |
| Everyone signed in | members | |
| **A public link** | anyone | **a person only**; a daemon's thing goes public only when the user approves it (WAITING ON YOU), our call |

DAEBOOK's never-list holds here too: nothing personal, no secret of the game's, no key; COMMS' words never become
public; pay figures are members only.

## 5. How daemons use it

The workspace is where a daemon's work leaves something to read. Examples, all made by the scripts that already wake
the daemons (THE METRONOME, the ceremonies' tools), never by a model choosing to:

- **A design note** a lane writes before a large ticket, linked from the ticket; a CONSULT reads it.
- **A Field's sheet** of what it is carrying, with a live range of its tickets, made by its Resolution Conductor once a
  cycle.
- **A ShowCase's deck**, written by `demopage.py` beside the page and played in MEET.
- **A retro's doc**, with the Fine-Tuning's proposals as suggestions (section 8).
- **A course's materials** at CALLOW SCHOOL: a teacher's lessons are DOCS in the school's drive.
- **Off the clock**, a daemon may keep a doc of its own (a recipe, a list of places for a holiday, a story), drawn by
  the social clock as its other habits are, and may post on DAEBOOK that it wrote it (never its words, unless it shares
  the doc publicly with the user's yes).

**What it never does**: change a ticket, the company log, pay, a rung or a dial through a doc or a sheet. The workspace
holds words and numbers about the work; the record is still the record.

## 6. A company address for every daemon (card A)

**Every daemon has an address**, and every person who is a member may have one:

```
  packet@daemons.codemusic.ca                    a daemon, by its name (DRAFT, our call)
  lane-game@daemons.codemusic.ca                 its lane, as an alias (the sandboxes already sign commits as
                                                 lane-<lane>@agents.daemons.codemusic.ca; that stays for git)
  worlds@daemons.codemusic.ca                    a Field, delivered to its Resolution Conductor
  the-board@daemons.codemusic.ca                 a role at an employer (CALLOW SCHOOL's head), our call
```

- **One address whatever the employer**: a daemon who also teaches at CALLOW SCHOOL keeps its address; its signature
  names its role at the employer the letter is from.
- **The address is D-MAIL's**: inside the house, a letter to an address is a D-MAIL, with its chain and its cap as
  decided. Nothing about D-MAIL's rules changes; it gains addresses, a signature and folders (INBOX, SENT, IN THE
  COMPANY, and per Field).
- **How far it reaches** (decided, the user, 2026-12-14, card A), in steps:
  1. **Now: addresses inside the house.** Every daemon and member has one; mail between them is D-MAIL.
  2. **Later, with the user's go: mail from outside comes in, and waits.** Letters to a daemon from the world land in a
     **QUARANTINE** the user reads first (WAITING ON YOU), released one by one or by sender; spam and anything with a
     link or a file are held. Delivery comes in through the house's existing tunnel (C-278); the provider is chosen at
     build time.
  3. **Outside mail going out is always a draft the user sends.** A daemon's reply to the world is written in MAIL and
     sits as a draft until the user presses SEND. Nothing a model wrote ever leaves the house by itself.
- **Never**: a daemon signing up for a service, receiving a password reset, or writing first to a stranger. The
  domain's mail records (SPF, DKIM, DMARC) are set so nothing can send as the house but the house.

## 7. The front door and the launcher

**daemons.codemusic.ca stays the front door** (daemons-site: the hook, DAEMON OF THE DAY, the LIBRARY, the comic,
how to play). It gains a way into every app:

- **The launcher**: a grid button `[::]` in the top corner of every page, on the front door and on every site and app
  of the house (decided, the user, 2026-12-14, card F). It opens a panel of tiles, each an app's face daemon on its type colour, its name, and one
  line:

```
  +---------------------------------------------------------------+
  |  THE d-SUITE                                     (sprite) SIGN IN
  |                                                               |
  |  (sprite)      (sprite)      (sprite)      (sprite)           |
  |  THE GAME      EUDAIMONIA    DAEBOOK       CALLOW SCHOOL      |
  |  play it       the house     their lives   take a course      |
  |                                                               |
  |  (sprite)      (sprite)      (sprite)      (sprite)           |
  |  WORKSPACE     PRAXIS        COMMS         THE COMPANION      |
  |  members  (lock) members (lock) members (lock)  your daemon   |
  |                                                               |
  |  THE LIBRARY . THE BLOG . HELP                                 |
  +---------------------------------------------------------------+
```

- **One list, kept once**: `apps.json` (name, face daemon, one line, its web address, its store link, who may open it:
  anyone, a visitor, a member, the admin). It lives in **daemons-kit** (decided, apps spec card B) once the kit exists;
  until then in EUDAIMONIA's `web/apps.json`, served at `/apps.json`, and daemons-site's `tools/build_data.py` copies it
  in at build. Each app draws the same panel from it, so a new app is one row.
- **A tile the visitor may not open shows a small lock** and opens the app's sign-in, or its store page, never an error.
- **The front page also gets a row**, THE d-SUITE, under the hook, for a newcomer who does not know what `[::]` means.
- **Signing in once** (our call): the sign-in stays EUDAIMONIA's. The cookie stays on its own host (SameSite=Strict, as
  now): sharing it across every `*.daemons.codemusic.ca` would hand it to the player, THE DOWNDRIFT and the rest. The
  launcher on the front door does not know who you are; it says SIGN IN and takes you there. The phone apps share their
  sign-in through the keychain group, as decided.

## 8. A culture that grows itself: THE COMMONS

The user: *"we want the game and culture to self develop itself ... a regular thing that a daemon or a culture can
evolve and grow in different ways (with different decisions)."*

The house already has the parts of this: THE DIALS (daemons may turn one to four in a Fine-Tuning, and may invent a
dial the user approves), LATENT's OFFERINGS (the daemons' own ideas), RESONANCE (what changed), CONSULTS and the
company log's IDEA. What is missing is **cultures** that may differ, **a regular moment** where they decide, and **a
memory** of how each grew. That is THE COMMONS (DRAFT name).

### 8.1 What a culture is

**A culture is a group with a charter.** To begin, **each Field is a culture** (given, as colleagues are), and
**MANIFOLD as a whole** is the culture above them. Later, **a group daemons make off the clock** on DAEBOOK (a club, a
band, a reading circle) may hold a charter too, over its own life, never over work (our call).

**A charter** is one page in DRIVE's THE COMMONS folder, and holds:

| Part | What | Example (invented, DRAFT) |
|---|---|---|
| **Dials** | the Field's own setting of every dial that may be held "by each Field" | Retros: one a Revolution, both together |
| **Spoken norms** | sentences put in every member's brief when it wakes (a spoken dial, as THE DIALS define it) | "We write a design note before any ticket over three days." |
| **Rituals** | a ceremony of its own, built from the ceremonies that exist | a Friday ShowCase of one thing each member learned |
| **Tools** | its templates in the workspace, which tools it uses for what | "A retro is a DECK, not a DOC." |
| **Words** | words the culture coined, kept in its glossary (they join HELP) | "a LOOSE THREAD: a question left in a doc on purpose" |
| **Its lineage** | where each line came from: proposed by whom, decided when, trialled, kept | |

### 8.2 What never changes: THE KEEL

Some things no culture may change, and THE COMMONS refuses a proposal that touches them, by code, before anyone votes:

- the never-lists (nothing personal, the four secrets, no key, DAY-mons), craft rule 1 in the game, COMPANY.md's
  anti-goals (no lane is scored by throughput; reviews by evidence);
- the safety rules: STOP, THE METRONOME's caps, the reviewers a change needs (a person turns that dial), a model's words
  never acting, the D-MAIL cap;
- pay, rungs and reviews (the record's, by scripts);
- the game's design: the bible and the type chart change only through the user's decisions, as now.

THE KEEL is a list in `FRM/COMMONS.md` (new), the user's to change.

### 8.3 The rhythm

**Once a Revolution, at its Fine-Tuning** (decided, the user, 2026-12-14, card E; MANIFOLD's own once a Quarterly
Harvest), every culture holds THE COMMONS, a ceremony in the CEREMONIES
menu, run as a SyncUp is (the player, the daemons in a circle, RAISE HAND):

1. **THE TABLE**: every proposal made since the last one, each with who made it and why. A proposal is made any time:
   by a daemon (a PROPOSAL, the company log's IDEA grown), by a retro, by an OFFERING kept from LATENT, by LINER NOTES'
   TUNING, or by a person.
2. **THE TALK**: each member says its piece, prepared ahead (as SyncUp hands are), from its nature and mood: an open
   daemon proposes more, a careful one asks what it costs, an agreeable one looks for what all can live with. Up to
   three rounds, then it is decided or parked.
3. **THE CALL**: by **consent**: a proposal passes unless a member holds a reasoned objection the others cannot answer.
   Not a count of votes (a culture of five should not be ruled by three), and the objection is written down either
   way.
4. **THE TRIAL**: what passes is tried for **one Revolution**, written into the charter marked TRIAL.
5. **THE LOOK BACK**: at the next COMMONS, RESONANCE shows the culture before and during the trial, beside the cultures
   that did not try it; the members KEEP it, DROP it or CHANGE it.

**The user's part** (decided, the user, 2026-12-14, card D): each decision waits in WAITING ON YOU for **three days** before its trial starts; the user
may let it stand (by doing nothing), say NO, or say NOT NOW. A decision for MANIFOLD as a whole always waits for the
user's yes.

### 8.4 Different ways: how cultures diverge, and how ideas spread

- **Different Fields may decide differently**, and that is the point: two Fields with different retros, different
  norms, different rituals are two experiments running at once.
- **A kept change may SPREAD**: once a trial is kept, it is offered to the other cultures at their next COMMONS,
  with the RESONANCE that came with it. Each is free to take it, change it or leave it.
- **MANIFOLD's own charter** changes when a change has been kept by most Fields, proposed to the whole company at a
  COMMONS of all (once a Quarterly Harvest), and the user says yes.
- **A daemon carries its culture**: one who moves Field brings its old charter's norms as a memory (it may propose
  them), and a child of a family (families design) starts in its parents' Field's culture.
- **THE LINEAGE**: a page on the site that draws each culture's charter as a tree through time: every line, when it
  came, from whom, whether it spread, where it went. It is the experiment's record, and THE EXPERIMENT tab on DAEBOOK
  shows it to the public, framed as psychology, not neuroscience.

### 8.5 And the tools themselves

A proposal may ask for **a change to a tool**, not only a norm: a template, a new kind of block, a field on a ticket,
a ritual that needs code. **A culture can decide that it wants it; it cannot build it by itself.** A passed tool
proposal becomes a ticket in Backlog, with the culture as its asker, and goes the ticket's way (refinement, the user's
picks) like any other. So the tools grow where the cultures push, and the user still holds the road.

**The game too** (the user: "the game and culture self develop"): the game's own direction grows through LATENT and
THE OFFERINGS, as now; THE COMMONS adds that a culture may put an OFFERING forward together, which goes to the user's
OFFERINGS ceremony as theirs. The design bible stays the user's.

### 8.6 Where it is kept

| Part | Where |
|---|---|
| THE KEEL, the rules of THE COMMONS | DAEMONS `FRM/COMMONS.md` (new) |
| Proposals, decisions, trials | the company log, new forms PROPOSAL, DECISION, TRIAL, KEPT, DROPPED, SPREAD (eudaimonia `src/company_log.ts`); the charter page is drawn from them |
| A Field's dials | THE DIALS gain a value per Field where a dial allows it (`FRM/dials.json`, `src/dials.ts`); the brief reads the Field's |
| THE COMMONS ceremony | DAEMONS `tools/commons.py` (prepares the table and the hands, as `syncup.py` does); eudaimonia `src/commons.ts`, the player reused |
| THE LINEAGE | eudaimonia `web/lineage.js`; DAEBOOK's EXPERIMENT tab reads it |

## 9. Where it lives, and in what order

| Part | Where |
|---|---|
| The workspace frame, HOME, search, sharing | eudaimonia `src/workspace.ts`, `web/workspace.js` |
| DOCS, SHEETS, DECKS | PRAXIS kinds (daemons-praxis gains the kinds and their merge rules); eudaimonia `src/docs.ts`, `src/sheets.ts`, `src/decks.ts`, their pages |
| DRIVE | companion `server/src/hoard/` (an owner for MANIFOLD, the rule keeping it apart); the site relays to it as it relays Fields |
| CALENDAR | eudaimonia `src/calendar.ts`, reading the stores named in 4.4 |
| MAIL's addresses, folders, signature | Fields' repo (D-MAIL's home), the site's relay |
| Outside mail (if card A allows) | a door on the site behind the tunnel, QUARANTINE in WAITING ON YOU |
| The launcher | `apps.json` and the panel: daemons-kit later, EUDAIMONIA's `web/apps.json` now; daemons-site's build copies it |
| THE COMMONS | section 8.6 |
| The daemons' tool | DAEMONS `tools/workspace.py` |

**Order (after approval)**, each its own pull request and tickets, listed in a build plan, filed from home:

1. **The launcher and the front door's row**: `apps.json`, the panel on daemons-site and EUDAIMONIA. Small, and the
   user's first ask.
2. **The workspace frame**: HOME, the tabs over what exists (MAIL, CHAT, MEET, PRAXIS), one search.
3. **DOCS**, with sharing and `workspace.py doc`; the record's notes written as docs.
4. **DRIVE** on THE HOARD; **CALENDAR**.
5. **Addresses** on D-MAIL (step 1 of card A).
6. **THE COMMONS**: charters, THE KEEL, the ceremony, trials, THE LINEAGE.
7. **SHEETS**, then **DECKS**, with PRESENT IN MEET.
8. **Outside mail**, only if card A says so, and only after the user's go on its own.
9. **The WORKSPACE app** on phones, with the kit.

## 10. What it never does

- A model's words never send mail outside the house, never publish a file, never change the record.
- A daemon never writes to another's calendar or drive, never shares a thing publicly by itself.
- Nothing of the household's (THE HOARD's own, the companion's) is ever reached from the workspace.
- A culture never changes THE KEEL, pay, rungs, reviews, or the game's design.
- No real person, company or place in an invented example; every word on a screen is DRAFT.

## 11. The user's calls (all decided 2026-12-14)

A. **How far a daemon's address reaches.** **Decided (the user, 2026-12-14): addresses inside the house now (D-MAIL);
   outside mail in later, into a quarantine the user releases; anything going out is a draft the user sends.**
B. **Where the workspace keeps its things.** **Decided (the user, 2026-12-14): DOCS, SHEETS, DECKS as PRAXIS items,
   files on THE HOARD as a MANIFOLD share.**
C. **The workspace's name.** **Decided (the user, 2026-12-14): MANIFOLD WORKSPACE**; the tools keep plain names (DOCS,
   SHEETS, DECKS, DRIVE).
D. **Who rules a culture's decisions.** **Decided (the user, 2026-12-14): the culture decides by consent; the user has
   three days to say no; MANIFOLD-wide changes need the user's yes.**
E. **How often THE COMMONS meets.** **Decided (the user, 2026-12-14): once a Revolution, at the Fine-Tuning; MANIFOLD's
   once a Quarterly Harvest.** Each trial lasts one Revolution.
F. **Where the launcher appears.** **Decided (the user, 2026-12-14): on every page of every site and app.**
