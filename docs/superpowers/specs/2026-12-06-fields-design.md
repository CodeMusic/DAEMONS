# FIELDS: talking with the Engineers of the Band -- design

*DRAFT, 2026-12-06. Designed with the user in one session (brainstorming). **Built so far**: the text app (Challenges 2 to 5), in `~/Projects/daemons-fields`,
running on roverbyteseer, port 4743 (T-788): its daemons answer through the hub, remember a long comm as a summary, and know
their role from THE COMPANY's log (T-791; THE SCORE waits for a source). D-Mail and its real email run there too (T-793). **Not
built**: the embedded chat and voices (E-28, then T-792), which wait for the demo page (E-27, T-648); Hermes's route (C-767); the companion screen (C-768). Every in-app word is
DRAFT. When the repo exists this file moves to `daemons-fields/docs/DESIGN.md` and this copy points there.*

## 0. Words (the user, 2026-12-06)

This design uses the user's words, as `FRM/README.md`, *The company's words*, has them on main (DAEMONS pull 29). That ruling replaces this draft's earlier "one lane is one Field". **Nothing in the other docs or in Redmine is renamed yet** (the user: "only so
we're using the same words"), so today's names are given beside them.

| Word | Means | Today's name |
|---|---|---|
| **Manifold** | the whole: every Band and the space they work in | -- |
| **Band** | all the Fields of one discipline. Engineering is the only Band so far | -- |
| **Field** | a team: **several lanes, always more than one**, inside a Band. Three: **Worlds** (game, story, audio, art), **Companions** (app, esp32, pi-zero, body), **Platform** (hub, playground, docs, ops, and comms once it exists) | -- |
| **Lane** | one daemon's seat in a Field | a lane |
| **Engineers of the Field** | whoever works its lanes, human or AI | the lanes' daemons |
| **Engineers of the Band** | everyone across a Band's Fields, which together are the **unified Field** | -- |
| **Quest** | a project | a Redmine project |
| **Challenge** | a ticket | a ticket (T-, C-, E-, B-) |
| **Waystep** | a sub-task | a sub-task |

**A comm** (*our word*) is one conversation in the app: a 1:1, a group, a ceremony's chat. It is named for the user's
own *Single Field Comms*, and it keeps a conversation from being confused with a Field.

## 1. Intent

The user, 2026-12-06: a **single app for communication**, named **FIELDS**. It holds two things:

- **D-Mail**: slow, kept messages, run in the background on a stronger local model with no hurry. A sibling session
  designs it, together with notifications and the HR tab. That design is not repeated here; this one only leaves room
  for it (section 9).
- **Fields' comms**: instant talk in the spirit of Teams. You can talk to **any Engineer of the Band** and ask what it is
  working on, how its capacity is, and which teams it is on. Then talk to **several at once**: pick a Field and two of
  its Engineers. The picker starts on the chosen Field's Engineers. A toggle goes from **Single Field Comms** (one Field)
  to **Entangled Fields Comms** (Engineers across Fields), and on to the **unified Field**, where everyone takes part.

**Why.** Each lane is worked by Claude Code sessions and represented by a daemon with a persona and a voice. Today
the user meets them in pieces: a sentence on THE DASHBOARD (E-29), a question in a Challenge (E-31), and a chat on a
demo that is specified but not built (E-28). Fields is one place to *talk* with them. The same chat code serves the
demos and THE OFFERINGS, so the separate chats grow toward the unified Field.

**Also from the user, 2026-12-06** (THE SCORE and THE METRONOME in `FRM/README.md` on `claude/conductor-design`;
T-771, T-772):

- **Fields is near real time**: an answer within a reasonable time. D-Mail is the slow one.
- **Both get a minimal version in the companion app.**
- **1:1s start as text.** Audio comes first to the other ceremonies (the demos, THE OFFERINGS), then to 1:1s, with the
  sprite of the daemon you are talking to.
- **Through Hermes** the user can ask a **Navigator** about **THE SCORE** (the year's roadmap) or a Quest, or hold a
  text 1:1 with a daemon (what it is working on, its capacity). It starts with one daemon; **which one is open**
  (section 11). **One 1:1 engine serves Hermes and Fields.**
- **Roles**: the Conductors are daemon roles. There is **one Navigator for all the Fields, and for now it is the user**;
  that is a setting. The scheduler once called THE CONDUCTOR is now THE METRONOME. The
  user is the **stakeholder**.

**Context only, not designed here.** All of this is inside one Band, **Engineering**. Later another Band (Product:
designing Challenges, running the backlog) may join the same comms. The design must not rule that out (section 8),
and builds nothing for it.

## 2. Goals, non-goals, anti-goals

**Goals**
1. A 1:1 comm with any Engineer that answers truthfully from its lane's real state: what it is working on and how its
   capacity is. **Text first**; its voice and sprite follow (section 6, step 4). **Near real time**: *our number*, the
   first words within about 15 seconds on the house's hot models, with a thinking mark at once.
2. **One 1:1 engine** behind Fields and Hermes. A text to Hermes asking for a daemon
   reaches the same engine and the same comm as the web app (section 6a).
3. A group comm: you plus two or more Engineers, with best-suited turn-taking.
4. Single and Entangled Fields Comms, and one standing **unified Field** comm holding every Engineer of the Band.
5. Comms kept like Teams channels: named, listed, reopened, remembered.
6. **One chat element** that E-28 ("Ask about this feature") and THE OFFERINGS' "Ask about this offering" embed.
   E-28 is built *as* a Fields comm, never beside it.

**Non-goals (for now)**
- A full phone app. Web first. The companion gets a **minimal** Fields screen over the same API (ticket 9).
- Feeding talk back into the work. A comm never writes a Challenge, a note or a lane's working memory (the user chose
  "kept", not "fed back").
- Reaching the live Claude Code session. An Engineer answers as a **persona over its records** (the user's choice).
- Another Band, and humans talking with humans. The model allows people as members (section 8), but only the user
  talks in v1.

**Anti-goals: a failure even if it works**
- An Engineer that **claims to have done or to be doing** something its records do not show, or **promises to act**
  ("I'll fix that now"). It speaks only from its Challenges, notes, memory and presence. Asked to change the work, it
  says the work changes through a Challenge, and which one it would be.
- An Engineer that says it is at its keyboard when presence says it is away (E-48's rule).
- Anything personal, or any of the four secrets, in the public repo or in what a public page can read.
- A frightening word spoken aloud: every line handed to a voice is respelled *daymon* first (the hub's `sayable()`).
- More than one voice at a time.

## 3. Constraints (from the project as it is)

- **Repo**: its own, public, **CodeMusic/daemons-fields** (the user chose its own repo; the name is our call).
  Nothing personal goes in it, and no key. CLAUDE.md's new-repo rule applies: clone it into
  `~/Projects/daemons-fields` on the laptop and on roverbyteseer, add it to GitHub Desktop on both, and add a `fields/`
  symlink and a `setup.sh` line in DAEMONS. A `LAYOUT.md` map is kept true from the first commit.
- **Who builds it**: a new lane in Platform, **comms** (its own Redmine user, key and daemon), and a new Quest
  for the app. *Our proposal*: the Quest is **`fields`**, prefix **F-**, named for the app, so that a Quest and a
  lane never share a name. It is mirrored into the repo's `TODO.md`, the way `embodied` (B-) is (the user chose
  a Quest of its own, and comms as a lane in Platform, 2026-12-06).
- **Stack**: EUDAIMONIA's, so one person can work in both. Node 22.18+, TypeScript run directly
  (`node src/main.ts`), `node --test`, a plain `web/` front end with no framework, no package at run time.
- **Persona and voice are the companion's, never rewritten**: think through the hub's `POST /api/ai/say` and speak
  through `POST /api/ai/speak` with `voice: "daemon:<species>"`, exactly as EUDAIMONIA's `src/speak.ts` does. A daemon
  sounds the same everywhere.
- **Fields, their Engineers, Challenges, working memory and presence are EUDAIMONIA's**, read from its API
  (`/api/board`, `/api/lane/<lane>`, `/api/mind/<lane>`, presence; Redmine through its replica). Fields keeps no copy of
  Challenges.
- **Accounts are EUDAIMONIA's**: Fields has no sign-in of its own (section 7).
- **Reach**: this machine, a private network and the tailnet, like EUDAIMONIA.

## 4. Approaches considered

| | Shape | Trades |
|---|---|---|
| **A, chosen** | **One app holds every comm; EUDAIMONIA embeds its chat element.** `daemons-fields` runs its own server and web app on roverbyteseer with its own store, reads the Fields from EUDAIMONIA, and thinks and speaks through the hub. Demos and THE OFFERINGS load one `<fields-chat>` element served by Fields, opened on a comm seeded with the feature. | The demos depend on Fields being up. There is one chat and one history, and D-Mail sits beside it. The only approach where "the same code serves the demo chat, leading toward a unified Field" is literal. |
| B | The chat core as a package pinned by tag (like daemons-praxis), imported by EUDAIMONIA and a thin Fields app. | No runtime dependency, but histories split in two: a demo's chat is not a comm you can reopen. Every change is re-pinned in two repos. |
| C | Like A, with each message a PRAXIS event from day one. | Ready for phone sync, but the first build waits on new PRAXIS event kinds and a tagged release. Deferred: A's store sits behind one interface and can move to PRAXIS later without anything on screen changing. |

The user chose **A** (2026-12-06).

## 5. The model

```
Member   = { kind: "daemon", account }                   // a daemon by its Redmine account; its FIELD and ROLE are read
                                                          // from THE COMPANY's log on EUDAIMONIA, never kept here
         | { kind: "person", account }                   // the user, the stakeholder; others later (section 8)
           ROLE (THE COMPANY, FRM/COMPANY.md draft): Engineer | Resolution Conductor | Cadence Conductor | Navigator
           The Navigator is a setting: today the user's own account, so a person, never a daemon.
           A daemon with no lane (the Cadence Conductor) is a member like any other.
Comm     = { id, name, kind, members[], band: "engineering",
             entangled: bool,                             // Engineers from more than one Field
             via: "web" | "hermes" | "embed",
             seed?: { challenges[], feature?, demo?, offering? },   // what a ceremony's comm is about
             owner: account, made }
           kind: "direct" | "group" | "unified" | "demo" | "offering"
Message  = { id, comm, from: Member, text, at, mode: "fields" | "dmail",
             dmail?: { to, roleAtSend, kind, subject, links[], chain, countsAgainstCap },  // D-Mail's own (section 9)
             voice?: { state: "making" | "ready" | "none", ref },
             answering?: Member,                          // who the turn-taker picked, for the record
             cites?: string[] }                           // Challenge ids drawn on, shown under the bubble
```

- **An Engineer sits in one lane, and each lane is in one Field.** A lane's daemon is the one Redmine names
  (`lanedaemons.ts`). Species, name and sprite are looked up live, so when the user changes a lane's daemon in Redmine,
  the comm shows the new one; old messages keep the species they were said in. **A Field's other Engineers are the
  daemons in its other lanes**, so a Single Field comm has several to pick from. Which lanes make up a Field is read
  from THE COMPANY on EUDAIMONIA (E-59), never fixed here.
- **Entangled** is simply "Engineers from more than one Field". The unified Field comm holds every Engineer of the
  Band.
- **"Which teams is it on"** (*our reading*): its lane and Field, the comms it is a member of, and the lanes it shares open
  Challenges or reviews with (T-652, T-653). All of it is read, none of it is kept.
- **"Its capacity"** (*our reading*): its open Challenges in this cycle against its share of the cycle (FRM's
  Agent Field Load, what its Field finishes in a week divided by the Field's lanes, times the cycle's weeks), and what
  THE METRONOME says of it once that is built. It is read, never estimated by the model.
- **A role is read, not a member kind** (agreed with the D-Mail session, 2026-12-06). Asking for a role resolves to
  whoever holds it in THE COMPANY's log. The Conductors are daemons. **The Navigator is the user for now**, so no
  daemon answers as the Navigator unless that setting names one. Which daemon answers about THE SCORE and its Quests
  until then is open (section 11). Whoever does says so plainly while THE SCORE has no source to read.
- **The store** (*our call*): one SQLite file (`data/fields.db`, gitignored), through Node's built-in `node:sqlite`,
  behind a `Store` interface so C stays possible. History is append-heavy and read by ranges.
- **Who sees a comm** (*our call*): a comm belongs to the account that made it and is listed only for that account.
  The unified Field comm and a ceremony's comm are one per account. Sharing a comm comes later (section 8).
- **Credentials**: one secret, Fields' own **hub key**, in `~/.fields.env`. It needs no EUDAIMONIA account for the web:
  it reads as the asker. (Hermes's route will need one.) Fields decides whether an Engineer is told its working memory: only
  when the asker is signed in, so a signed-out embedded chat never is. **If EUDAIMONIA's API does not yet let an agent
  account read `/api/mind/<lane>` and presence, ticket 3 makes that EUDAIMONIA change first.**

## 6. How a turn works

1. The user sends a message to a comm.
2. **Who answers** (the user's choice: *best-suited, @ to pick*):
   - `@name`: that Engineer answers.
   - `@all`: each answers in turn, in the order they joined, one voice at a time. *Our call, for cost and time*: with
     more than four Engineers (the unified Field), `@all` is text only and only those with something to say on the
     question answer. Voices are made one at a time, never in parallel.
   - Otherwise **the turn-taker** picks the one best suited: a small hub call (the house's thinkers) given the
     message, the last few turns, and one line per member (its lane and Field, what it is working on now). A 1:1 has nothing to
     pick. If the call fails, whoever spoke last answers.
   - After the answer, one other member may add **one short line**, only if it has something the first did not say.
     The same call decides it. *Our call*, so a group neither goes quiet nor runs on.
3. **What the Engineer is told**: its persona (the hub builds it), this comm's recent history and its records. The records
   are its lane's Challenges in flight with their last notes, what waits on the user, its capacity, its working memory
   (only for a signed-in asker, as E-29 does) and its presence. The anti-goals in section 2 go in as plain instructions.
   *Our call*: it remembers the whole comm (recent turns, plus a summary once the comm is long), and nothing from
   one comm reaches another.
4. **The words are shown first, then the voice is made** (E-29's order): thinking dots while the words are made,
   play/HUSH once the voice is ready. **Audio comes in stages** (the user). **Stage one** is the ceremony comms (a
   demo's, an offering's). **Stage two** is 1:1s and groups, with the speaking daemon's sprite. Until a kind of comm is
   on, it is text only, with no speaker toggle. Each stage is switched on in Fields' settings.
5. **One voice at a time**: playing a bubble, a new reply arriving, or another comm speaking hushes whatever was
   playing, without asking. While one Engineer is still *preparing*, asking another follows E-29's dialog (*"<daemon> in
   the <area> lane is still preparing; if you proceed here, the other request will be stopped"*: **Proceed** or
   **Wait**).

## 6a. The one 1:1 engine, and Hermes

*Our call* (it follows from approach A): **the engine lives in Fields**, which already reads the Fields' records and
keeps the comms. It is one HTTP call, `POST /api/turn {comm | {member, via}, text, asker}`, which returns the answer's
words, and the voice later where that stage is on.

- **Hermes** is RoverByte with PERSPECTIVE now (the companion's `docs/HERMES.md`), in place of TEXTING's switchboard. There
  "talk to <name>" makes RoverByte take a daemon's form, so a lane has words of its own: "talk to the game **lane**".
  Agreed with the Hermes session before it is touched. A text asking for a lane, or about THE SCORE or a Quest, goes to Fields' `/api/turn` with
  `via: "hermes"`. The answer goes back as text, word for word. The game's own party daemons stay TEXTING's, as today.
- **A Hermes 1:1 is a comm**: the first text opens a direct comm, and later texts continue it. It is listed in Fields
  beside the web ones, so a talk begun by text can be read and carried on in the browser.
- **It starts with one daemon**: *our pick, easily changed*, the game lane's (section 11). The others follow once the first 1:1 works.
- Hermes only ever sends text, in keeping with "1:1s start as text".

## 7. What it looks like

```
┌ FIELDS ──────────────────────────── [ Single Field Comms ◐ Entangled ] ┐
│ COMMS               │  Game · Art                                        │
│  ● Unified Field    │                                                    │
│  # Game · Art       │  [sprite] ┌──────────────────────────┐             │
│  # demo: THE TELE…  │           │ I'm on T-761's reductions…│  Game       │
│  @ (first 1:1)      │           └──────────────────────────┘ cites T-761 │
│  @ Rover (Game)     │                  ┌───────────────────────┐ [monkey] │
│  + New comm         │                  │ what's blocking Art?  │          │
│ D-MAIL (sibling)    │                  └───────────────────────┘          │
│                     │  [ message…                              ]  send    │
└─────────────────────┴────────────────────────────────────────────────────┘
```

- **Bubbles** follow E-28: the asker's are **blue**, on the right, with the overworld monkey. An Engineer's are on the
  left with its sprite, in **a colour it chose**: unique among the comm's members, leaning to its type's colour.
- **The speaker toggle** (once the comm's audio stage is on) sits under the text box, with a note that the daemon will
  speak its reply. Muted, the replies are text only and the daemon is still shown.
- **New comm**: pick a Field, and its Engineers are listed. Choose one (a direct comm) or two or more (a group).
  **Entangled Fields Comms** lists every Field's Engineers, grouped by Field, so a group can span them. Name the comm,
  or take the name made from its members.
- **The unified Field** comm always exists and is pinned at the top.
- **Presence** shows on each sprite as THE DASHBOARD draws it (at its keyboard, coffee, window, asleep).
- **Sign-in**: EUDAIMONIA's accounts. *Built*: a cookie belongs to a host and not a port, so EUDAIMONIA's reaches Fields on the
  same machine (4743). Fields passes it to `GET /api/me`, and reads everything else as the asker too.
- **Signed out**: Fields' own pages need a sign-in. The **embedded** chat on a public demo is open to everyone, as FRM
  says. A signed-out asker gets a conversation **kept only in that page**: seeded the same way, never saved, never
  shown working memory, and held to a few new answers in ten minutes (E-29's public limit). A signed-in asker gets the
  kept ceremony comm.

## 8. The seam for later

- **Members can be people**: `person` members exist now, so human Engineers (and, later, another Band's) join without
  a migration.
- **`band` on every comm**: always `"engineering"` today. A Product Band's Engineers would be members whose records
  come from another source. The turn-taker and the rules above do not change.
- **Phone**: the store and the turn logic sit behind the HTTP API the web app already uses. The companion's screen
  calls the same API.

## 9. D-Mail, beside it

D-Mail is designed by the sibling session (*Design D-Mail, notifications and the HR tab*; `FRM/COMPANY.md` on
`claude/reverent-rosalind-6bb71e`). **Agreed split, 2026-12-06**: Fields' store holds **every message and thread**,
Fields' and D-Mail's alike. A D-Mail is a message with `mode: "dmail"`, answered in the background by the stronger
local model, and carries its own fields: to, the sender's role at the moment it was sent, kind (request, feedback,
complaint, compliment, offer, reply), subject, linked Challenges, thread, chain state, and whether it counts against
the weekly cap. Chain and cap rules are D-Mail's. **THE COMPANY's log stays on EUDAIMONIA**: ROLE, SHIFT, RUNG, PAY,
REVIEW, FEAT, ONEONE, NOTICE. Fields reads roles from it, and a granted offer writes a RUNG there. A lane writing a
D-Mail signs in with its own Redmine key, as presence and mind do. In the Fields app D-Mail is a second section of the
same sidebar, on the same server, sharing:

- **one member model** (an Engineer of a Field, a role, a person),
- **one store** (its own tables),
- **one voice rule** (one at a time across both).

**Decided by the user, 2026-12-06** (asked by the D-Mail session): D-Mail is read in Fields; EUDAIMONIA shows the unread
count and links there. A 1:1's notes go in THE COMPANY's log as `ONEONE`, when the user asks for them to be kept.

*To agree with that session*: whether a D-Mail can be sent from a comm ("send this as a D-Mail"), and whether a comm's
replies use its notification design. The shared-folder note carries this. **D-Mail does not hold up ticket 2**: the
member model is Fields'; D-Mail adopts it, or the two agree a change before D-Mail's store is written.

## 10. The build, in Challenges (to open once approved)

The comms lane's Challenges, in Quest `fields` unless marked. Each is about one Agent Field Load. In order:

0. **The lane and the Quest**: the `comms` Redmine user, key and daemon; the `fields` Quest (F-) in Redmine; and
   `tickets.py`, the mirror and `check_todo.py` taught both. *Until this lands, the Challenges below are filed in
   DAEMONS' Quest (T-) and moved after.*
1. **The repo**: daemons-fields made, cloned and added to GitHub Desktop on both machines; the DAEMONS symlink and
   `setup.sh`; README, LAYOUT, `bindFields.sh` and the login agent, matching EUDAIMONIA's.
2. **The model and store**: comms, members and messages in SQLite behind `Store`; the HTTP API (list, make, read a
   range, send); tests.
3. **An Engineer's answer, the 1:1 engine**: `/api/turn`; records read from EUDAIMONIA (and EUDAIMONIA's agent-read
   change, if needed); persona and words from the hub; the anti-goal instructions; the comm's memory and summary; tests
   with a stub hub.
4. **The web app, text**: sidebar, bubbles, colours, presence on sprites, sign-in through EUDAIMONIA; 1:1s in text.
5. **Groups**: New comm, the turn-taker (best-suited, @name, @all, one addition), Single/Entangled, the unified Field.
6. **Roles and THE SCORE**: a role resolved through THE COMPANY's log, with the Navigator setting (today the user);
   THE SCORE spoken of only once it has a source. Waits on section 11's question.
7. **Hermes's route** (Quest `companion`, with Hermes): its route to `/api/turn`, one daemon first
   (section 11).
8. **Audio stage one and the embedded chat**: the voice made after the words, one at a time, play/HUSH, Proceed/Wait,
   `sayable()` checked; `<fields-chat>` served by Fields; ceremony comms seeded from Challenges; the signed-out page-only
   conversation and its limit; a test page. **This is E-28.** The demo page (T-648, E-27) and THE OFFERINGS' screen
   are not built yet: each loads the element when it is, and E-28 closes with the first.
9. **The minimal companion screen** (Quest `companion`): a list of comms and a 1:1 in text, over Fields' API.
10. **Audio stage two**: voice and the speaking sprite in 1:1s and groups.
11. **D-Mail's place**: the sidebar section and the shared member model, once the sibling's design lands. It may become
    part of D-Mail's own Challenges.

## 11. Open, and left to the builder

**Open for the user** (asked at hand-over):
- **Which daemon comes first** for Hermes, now that the Navigator is the user? *Our pick, until the user says
  otherwise*: the game lane's. The web app reaches every lane from the start.

**Left to the builder**:
- The port (4743 is free in EUDAIMONIA's 474x run), the login agent's name, and the summary's length and timing.
- The turn-taker's prompt and model, within the house's own thinkers.
- How each Engineer's colour is chosen and kept: once, by the daemon through the hub, and stored in Fields.
- The element's packaging (one custom element in one script is the intent).
