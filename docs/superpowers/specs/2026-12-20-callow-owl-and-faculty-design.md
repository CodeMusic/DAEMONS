# CALLOW SCHOOL: the Owl's icon, a teacher you can see, and FACULTY (DRAFT design)

*The user, 2026-12-20. Design first; nothing here is built. Every word a person would read is DRAFT. Four calls wait on
the user (section 5).*

The ask, in short: CALLOW SCHOOL's app icon (PERIHELION and its portal) does not say "school". The school's own figure
is the Owl. And hiring a teacher on EUDAIMONIA should show **which daemon** you are hiring: its personality in plain
daemon terms (from OCEAN), something of its mood, and a **new property** that says which subjects it naturally enjoys
teaching.

---

## 1. The icon: THE SCHOLAR

**Why the Owl.** He is the school's figure in the game, and the player meets him there first: in exam season *"the class
is seated, the Owl is at the front"* (T-219, batch 5), proctoring the paper. After the DIPLOMA he keeps his place and
offers the review (T-360, T-364); his house in BRAZEN is empty in exam season with a note, *PROCTORING AT CALLOW SCHOOL*.
T-366 already put his waistcoat in CALLOW's green with CALLOW's yellow buttons, *so he belongs to the school where the
player meets him.* His song, *The Owl and the Code*, is a peer review: the reader who argues the standard position,
listens, and concedes *"there is something here and I will not name it"* (bible 4.23, 4.34). A school whose whole
argument is that the reader can change is well fronted by the reader who did.

**What changes.**

| | today | proposed |
|---|---|---|
| app icon, splash | PERIHELION (255) and its portal | the Owl, CALLOW green waistcoat, yellow buttons |
| daemons-kit's app face for CALLOW | 255 PERIHELION | the Owl (see below) |
| the house teacher | PERIHELION | **unchanged**: its INDEX entry is a teacher's ("it teaches the lesson that stays"), and it is a daemon with a mind; the Owl is not |
| the exam screens | no proctor | a small *"Proctored by THE SCHOLAR"* (DRAFT) under the paper's header, the game's echo |

**The kit.** The kit's icon frame draws faces from the cast, and the Owl is not a daemon. So the kit gets one face that
is not from the cast: the Owl's art, copied from DAEMONS `gfx/characters/` by `tools/copy_daemons.py` the way the cast
is, never edited in the kit. He is our own drawing (`tools/genowl.py`, from `owl_ow_ref_front.png`), so nothing of
Nintendo's goes into a public repo.

**The art.** Mock-ups made from the reference, for choosing a composition only:
[2026-12-20-callow-owl-icon-options.png](2026-12-20-callow-owl-icon-options.png). The real icon is hand-drawn at 64 px
in the house pixel style, the way PERIHELION's was. **Card 1.**

---

## 2. Hiring a teacher you can see

**Today.** EUDAIMONIA's HR, CALLOW SCHOOL tab (`web/hr.js` `hireForm`): a drop-down of lanes, or *"a daemon of the
school's own…"* and a bare number. Nothing about who it is. And a gap worth fixing on the way: `src/main.ts` hands every
teacher to `teacherFor` with `nature: null`, so the "open and careful" part of the fit never counts.

**Proposed: a hire card for each candidate.** Choosing a lane or typing a number shows the card before HIRE:

```
[face]  PERIHELION · SIGNAL                        (the school's own)
NATURE   EXPLORE ●●●○○  · STRICT ○○○ · BROADCAST ●●●○○ · STABLE ○○○ · NOISY ●●○○○
         "You wander into asides that delight you, then find your way back to the point."
MOOD     wow (excited)  · otherwise settled
FACULTY  FRONTIERS ●●● · MIND ●● · LANGUAGE ●
```

**NATURE in daemon words.** Each OCEAN trait is one pair of words from the machine's own register, the end it leans
toward shown with up to five pips (|value| / 2, rounded). A trait between -2 and 2 is left out ("even"), so a card shows
only what stands out. **Card 2** picks the words.

| trait | high | low | why these words |
|---|---|---|---|
| O | EXPLORE | EXPLOIT | the learner's oldest trade-off: try the new, or use what works |
| C | STRICT | LOOSE | how a checker treats what it is given |
| E | BROADCAST | LISTEN | one to many, or many to one |
| A | COOPERATE | COMPETE | the two answers to the same game |
| N | NOISY | STABLE | how much a signal shakes |

The plain alternative is CURIOUS / SETTLED, CAREFUL / EASYGOING, OUTGOING / QUIET, GENTLE / BLUNT, UNEASY / STEADY.
Under the words, one sentence of **how it teaches**, already written by the companion's `characterOf`
(`lifemanagement/teaching.ts`), the same one its lessons are written in, so the card and the classroom agree.

**MOOD, to a degree.** The work face, as COMMS already shows lanes at work (eudaimonia `fields.ts` `workFace`: shown
only when a mood is past 5 either way), plus a blend when one holds (*hurt, homesick, in awe*), else *"settled"*. Read
from the site's last mind (`socialClock.lastMinds`) for a lane, or the hub's ONE MIND for the school's own. **Shown,
never scored**: a mood passes in hours and a hire lasts; hiring by today's weather would punish a sad daemon. **Card 3.**

**FACULTY**, section 3.

**And the learner sees it too.** In the app, a course's teacher line opens the same card without MOOD (a learner meets a
teacher, not its weather): face, name, NATURE, FACULTY. *"Ask for another teacher"* (4.6) stays beside it.

---

## 3. FACULTY: what a daemon loves to teach (the new property)

**The word.** A university's faculty is the body of its teachers by field, and a person's faculty is a natural power;
both are meant. The candidates: FACULTY, CALLING, MAJOR. **Card 4.**

**What it is.** Up to three **disciplines** a daemon naturally enjoys teaching, each with a strength of 1 to 3. From a
fixed list of twelve (DRAFT), so it reads at a glance and a subject can be matched to it:

| discipline | covers | type prior |
|---|---|---|
| LANGUAGE | words, writing, story | CONTENT, SIGNAL |
| MIND | attention, memory, psychology, philosophy | CONTEXT, LATENT, ORACLE |
| NUMBER | mathematics, logic | LOGIC |
| MAKING | code, engineering, craft | HARDENED, VECTOR |
| LIFE | living things, ecology, care | GROWTH, SWARM |
| EARTH AND SKY | physics, weather, the ground, space | STRATUM, FROZEN |
| HISTORY | what was, and how we know | LEGACY |
| SYSTEMS | flows, economies, how parts make a whole | FLOW, ENTROPY, EMERGENT |
| ERROR | debugging, safety, mistakes and how to learn from them | CORRUPT, OPAQUE |
| MUSIC AND ART | sound, colour, making to move someone | its song; SIGNAL |
| PEOPLE | how people live and work together | a high A (4 or more) |
| FRONTIERS | the open questions | a high O (6 or more) |

**Where it comes from**, the way OCEAN did (`docs/ocean.csv`, T-821): per species, by a tool, **type prior + the INDEX
entries' words + its quotation and song**, and a nudge from its nature (the last two rows). PERIHELION, SIGNAL, with an
entry about the lesson that stays and O 6: FRONTIERS, LANGUAGE, PEOPLE, roughly. The tool writes `docs/faculty.csv`
beside `ocean.csv`, and `tools/companion_export.py` carries it into `species.json` as `faculty`. It is psychology, so it
lives on the MIND side (`psyche/`), never the machine's.

**Does it change?** Yes, slowly, as nature drifts: a course a daemon taught that the learner passed (80 or better) adds
a little lean to its discipline; enough of it, over months, can raise a strength or bring in a new discipline, never
more than three. That is the artificial-life piece: a daemon becomes the teacher of what it has taught well. A
species' FACULTY never changes; a daemon's own lean is its own, like drift.

**How it is used.** `teacherFor` (eudaimonia `courses.ts`, the companion's `teaching.ts`) becomes: the school's own staff
first (as now), then **FACULTY**: the course's subject is read into one discipline once, when the course is made (asked
local-first, the house rule; a keyword list as the fallback), and a teacher scores 10 for each point of strength there;
then the nature that teaches (O + C, now actually passed in). Types stop being matched against the subject's words
directly: FACULTY already carries them.

**For perspective-thinking.** The general form, *a mind's nature and what it has done shape what it wants to pass on*,
belongs in the restructured perspective-thinking (another thread owns it) as a proposal in its `OPEN.md`. Nothing is
written there from here.

---

## 4. Where the work would go, once approved

| repo | what |
|---|---|
| DAEMONS | `tools/faculty.py` and `docs/faculty.csv` (DRAFT, for the user's review like OCEAN's); `companion_export.py` carries it |
| daemons-companion | `psyche/` FACULTY and its lean; `teaching.ts` `teacherFor` by FACULTY; the hub reports faculty with nature |
| daemons-eudaimonia | `main.ts` passes nature and faculty; `courses.ts` reads a subject into a discipline; the HR hire card (`web/hr.js`) |
| daemons-kit | the Owl as CALLOW's face (copied art), a tag |
| daemons-callow | icon and splash; the teacher card; *Proctored by THE SCHOLAR*; pin the kit |

Tickets would be opened in PRAXIS under C- (app lane) and E- once approved; a cloud session cannot reach PRAXIS, so
they are listed here, not filed.

---

## 5. The calls

1. **The icon**: A, the Owl whole · B, the Owl at the board (recommended: the board says school at a glance, and it is
   THE BOARD, THEN THE BOOK) · C, his face · keep PERIHELION.
2. **NATURE's words**: daemon words (EXPLORE / EXPLOIT …, recommended) · plain words (CURIOUS / SETTLED …).
3. **MOOD on the hire card**: the work face and a blend, shown never scored (recommended) · all eight moods as bars ·
   none.
4. **The property's name**: FACULTY (recommended) · CALLING · MAJOR.

*Decided so far:* **1, the icon: B, the Owl at the board** (the user, 2026-12-20). **3, MOOD: the work face and a blend, shown never scored** (the user, 2026-12-20). **4, the name: FACULTY** (the user, 2026-12-20).
