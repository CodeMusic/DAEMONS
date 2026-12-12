# ONE MIND: the shared core of a daemon's personality and mood -- design

*T-831 (C-789, C-790, T-820 and T-821 fold into it). The user, 2026-12-09: "One mind for every daemon on every platform.
Personality is OCEAN, each trait -10 to 10, fixed per species from its types, INDEX entries, quotation and song, and
changed only slowly by long strong moods or a trauma. Mood is eight values, -10 to 10 ... plus RESTLESS as a drive. One
shared core, with input and output adapters per platform ... Replace the three mood models that run apart today. Design
first, for my approval; no code before it."*

**DRAFT, for the user's approval. Nothing here is built.** Where this document chose something the user has not, it says
**[call]**; where it guessed at what the user meant, **[guess]**. The questions it cannot answer alone are in the last
section, most important first.

## Intent

A daemon should be one creature wherever it is met. Today it is three: the game feels in GLAD, MAD, SAD and CALM on
0..100 and forgets why; the companion feels in the same four plus RESTLESS, keeps every cause, and stores nothing; the
Tiiny app feels in the eight moods the user chose, over an OCEAN personality, and is the only one with a nature at all.
A daemon sent from the game to the companion arrives with its feelings thrown away, and the same species is a different
temperament on each screen.

One core fixes that: **one set of rules**, written once, that every platform feeds with what happened and reads back for
what it shows. The platforms keep doing what they are good at (the game's moments, the companion's care and clock, the
Tiiny's talk); none of them decides how a daemon feels any more.

## Goals

1. **One nature per species.** OCEAN, five traits, -10..10, the same numbers on every platform, from one exported table.
2. **One mood model.** Eight moods, -10..10, each returning to the daemon's own base, plus RESTLESS as a drive.
3. **Personality that moves, slowly.** Long strong moods, or a trauma, move a trait a point at a time, within limits.
4. **The mind knows why.** The strongest feelings carry their cause, so a daemon answers *what happened*, not a number.
5. **Events in, state out.** Every platform talks to the core in the same two shapes; an adapter is the only
   platform-specific part.
6. **It travels.** A daemon SENT to a device takes its mind with it, and brings it home on CALL HOME.
7. **The three models retire.** `daemons_feelings.c`, `psyche/feelings.ts` and the Tiiny's `app/src/mind/` become
   adapters over the core, each shown to behave as the core says by shared test cases.

## Non-goals

- **The social feed** (a daemon's life outside work). It is the next design. This one only makes sure the core can
  feed it (State out: `day`).
- **How each species' OCEAN numbers are written.** T-821's job: from types, INDEX entries, quotation and song, reviewed
  by the user. The core takes the table as given. (Until it lands, the Tiiny's DRAFT type table stands in.)
- **Care.** REST, HUNGER, THIRST and WEIGHT stay the companion's care layer. Care *events* reach the mind (a missed meal
  is an event); care itself is not a mood.
- **New words a player sees.** The core has none. Every word an adapter shows stays DRAFT and the adapter's.
- **The body's own manner.** The body reads valence and arousal out of the core (State out) and keeps `manner.py`.

## Anti-goals (it fails even if it works, if...)

- **A feeling is named on a screen in the game.** Craft rule 1 holds: the core has names for the code; the game shows.
- **A model's words decide a number unchecked.** A model may *propose* shifts (the Tiiny's scorer); the core clamps them
  like any other event, and a model is never inside the core. (The companion's rule C-387: psyche never calls a model.)
- **A daemon is stuck.** No mood, thought or drift without an end: every hold has a limit, every trait a fence.
- **It grows a save.** The game's mind stays in the bytes it already has (0 B of new save).
- **Personality swings.** A trait never moves more than one point a day, never more than 4 from its species.

## What exists, and what it decides

| | The game | The companion | The Tiiny app |
|---|---|---|---|
| Where | `pokefirered-daemons` `src/daemons_feelings.c` | `daemons-companion` `server/src/psyche/feelings.ts` | `the-tiiny-daemons` `app/src/mind/` |
| Personality | none | none | OCEAN -10..10, DRAFT base from types |
| Moods | GLAD MAD SAD 0..100, CALM -100..100 | the same | the eight, -10..10, each with a base |
| RESTLESS | none | 0..100, built by idle time | none |
| Fade | 3 h half-life, summed | 3 h half-life, each event apart | straight line to base over 4 h |
| Cause | forgotten | every event kept; the largest now is the cause | one thought, with its why |
| Stored | 6 contest bytes per daemon | nothing: derived from the log | JSON per daemon, SQLite |
| Drift | none | none | 6 h at 8+ within 3 days moves a trait 1, 1/day, 4 at most |
| Inputs | ~70 items, battles, walks, box, trade, HoF... | care, steps, walks, routines, met, sleep, the clock | a model scores each chat exchange |
| Outputs | SUMMARY page 4, THE SUBTLE LAYER (T-454) | expressions on every host, the MIND portal, persona | words in the model's prompt |

The Tiiny's is the newest, follows the shape the user set on 2026-12-07, and is tested (`mood.test.ts`, `drift.test.ts`).
**It is the starting point.** From the companion the core takes the two things the Tiiny lacks: **causes** and
**RESTLESS**. From the game it takes the **compact form** (a mind in six bytes) and its long list of real moments.

## Approaches

Three ways to make "one mind", sketched:

1. **One server holds every mind; platforms ask it.** One source of truth, no drift between copies. Fails the GBA
   outright (no network) and the Tiiny and phone offline. Ruled out.
2. **The mind as a fold over an event log, synced like PRAXIS.** Every event kept, the mind worked out from them (the
   companion's way, and PRAXIS's). Causes for free, merges well. But a GBA cannot keep a log in six bytes, and a log
   grows; the game would need a second model anyway.
3. **A small state, stamped, with its rules shared; events in, state out.** [call, recommended] The mind is a few
   numbers with the time they were true (the Tiiny's way), plus a short list of causes. Every rule is a pure function
   of (state, event, clock, config). It fits in six bytes at its smallest and in a JSON row at its largest; it travels
   with the daemon as one small record. The companion keeps its log for everything else and feeds the core from it.

Approach 3 is the rest of this document.

## The core

### Nature (personality)

```
Nature = { O, C, E, A, N }         each an integer -10..10
```

- **The species' nature** comes from one table, exported with the species (`tools/companion_export.py` into
  `species.json`, and into the ROM as a 5-byte row per species, about 2 KB). T-821 writes it; until then the Tiiny's
  DRAFT type table is used everywhere, so the platforms agree while they wait.
- **A daemon's nature** is its species' plus its drift (below), each trait within 4 of the species'. A daemon that
  evolves keeps its drift on top of its new species' nature [call].
- **The base mood** is worked out from the nature (the Tiiny's rule: glad -N/3, afraid N/3, companionship A/3,
  engagement O/3, excitement E/3, the rest 0) [call: kept as the Tiiny has it]. It is where every mood returns to.

### Mood

```
Mood = { glad, mad, sad, afraid, companionship, belonging, engagement, excitement }   each -10..10
```

The meanings are the Tiiny spec's table (glad: joyless .. delighted; companionship: lonely .. close to you; belonging:
uncared for .. cared for, at home; and so on). Old values map across once: GLAD, MAD and SAD 0..100 become 0..10;
CALM's far side becomes **afraid** (afraid = -CALM / 10, rounded half away from zero: CALM -100 is afraid 10; CALM 100 is afraid -10; GLAD, MAD and SAD
likewise divide by 10).

**How a mood moves.** Each mood is kept as `(value, at)`. Read at any moment, it lies on a straight line from `value`
at `at` to the base, reached after **4 hours** (the user's number for the Tiiny, 2026-12-07) [call: the Tiiny's
straight line over the game's and companion's 3-hour half-life; see question 2]. An event adds its shift to the value
read now, clamps, and re-stamps. Nothing runs while nobody looks: the clock does the fading. Drift's time at an
extreme is measured on this same line (the Tiiny's `extremeSpans`), so if question 2 chooses the half-life instead,
drift's measure changes with it: the crossing of 8 is then a logarithm, not a straight-line solve.

**How personality bends a push** [guess: the Tiiny has only the first row]:

| The push | Bent by | How |
|---|---|---|
| Unpleasant (mad, sad, afraid up; the others down) | N | times 1 + N/20 |
| companionship, either way | E | times 1 + E/40 |
| mad up | A | times 1 - A/40 |
| engagement up, from something new | O | times 1 + O/40 |

So a trait at 10 makes its push at most half again as large; at -10, half as small (N), or a quarter (the rest).

**One event, small.** An event's shifts are clamped to -3..3 per mood before they are bent [call: the Tiiny's limit].
The game's pushes are rescaled once, by a tenth (FEEL_HOF_GLAD 15 becomes 1.5).

### RESTLESS, the drive

```
restless   0..10
```

Not a mood: it does not return to a base, it **builds**. After 2 hours awake with nothing done together it rises by 1.2
an hour (the companion's 12 on 0..100), to 10; anything done together sets it back to 0 at once. [guess] Personality
bends the rate: times 1 + E/40 - C/40 (an outgoing, loose daemon fidgets sooner). While RESTLESS is 6 or more, it also
pulls **engagement** down by 1 an hour [guess: the user listed it beside the moods, so it should be felt in them]. It
is read from the last *together* stamp and the clock, so it needs no storage of its own beyond that stamp.

### Causes, and the one thought

The companion's best idea was that a daemon knows *what* it feels about. The core keeps it, small:

```
causes: up to 3 of { kind, why?, at, axis, size }      the largest pushes still being felt
thought: { axis, why, rounds, since } or none           the one thing it is stuck on
```

- **Causes.** Each event that moves a mood by 1 or more is offered to the list; the list keeps the three whose push is
  largest *now* (size times what is left of it on the line to base). `strongest` in State out is the first. [call: three]
- **Rumination** is the Tiiny's: a push that leaves a mood 6 or more from its base, with a why, starts a thought; it
  holds that mood for `round((N + 10) / 20 * 3)` rounds of 4 hours (0 to 3, so 12 hours at most); talking it through
  (`resolved`) or comfort that brings it within 2 of base ends it. One thought at a time; the stronger replaces it.

### Drift, and trauma

**Long strong moods** move a trait exactly as the Tiiny does now: time at 8 or beyond (either way) is recorded; **6
hours of it within 3 days** moves a trait one point by the table below, at most **one point a trait a day**, never more
than **4** from the species.

| Long at the high end of | moves | | Long at the high end of | moves |
|---|---|---|---|---|
| afraid | N +1, E -1 | | sad | N +1 |
| excitement | E +1 | | glad | N -1 |
| mad | A -1 | | engagement | O +1 |
| companionship, belonging | A +1 | | (the low ends do the reverse) | |

**A trauma** [guess at what the user meant; question 4]: an event the platform marks `trauma` moves a trait **one point
at once**, by the same table read from the mood it pushed hardest, and counts as that trait's point for the day. It
obeys the fence of 4. Proposed traumas, all DRAFT: a partner released from the party; the REMNANT unveiled; arriving
by trade into a stranger's hands; a white-out with this daemon fainted; being abandoned (no care for 3 days on a
device). Nothing a model scores is ever a trauma.

**Healing** [guess]: a trait that has drifted comes back one point toward its species after **14 days** with no
extreme pushing it further, so a daemon recovers, slowly, as it was hurt.

## The contract: events in, state out

### Event in

```
Event = {
  kind:     string,                       // "won", "fed", "chat", "missed-meal", "released", ...
  at:       time,                         // when it happened (not when it arrived)
  shifts?:  Partial<Mood>,                // a scored event's own; otherwise the kind's row in PUSHES
  why?:     string,                       // a few plain words, for a cause and a thought (DRAFT, never shown in the game)
  together?: boolean,                     // resets RESTLESS (the kind's row says so by default)
  trauma?:  boolean,                      // the kind's row says so; a scored event never is
  resolved?: boolean                      // ends the thought (talk only)
}
```

- **PUSHES** is one table of every kind, shared by every platform, DRAFT like the game's own: the game's ~70 items and
  moments, the companion's care and clock events, and the Tiiny's `chat`. One table means a meal on the phone and a
  meal in the game feel the same.
- **A scored event** (`chat`) carries its own `shifts`, clamped -3..3. The scoring model lives in the adapter, on the
  machine side (C-387), never in the core.
- **The clock's events** (a missed meal, a night alone, woken) stay where the clock is known, in the companion's
  adapter, which offers them as events at their own `at`.
- **Late events.** An event older than the mind's last stamp is applied at the moment it arrives, with the fade it would
  have had [call]: simpler than replaying, and the difference is gone within 4 hours.

### State out

```
State = {
  nature:    { O, C, E, A, N },            // the daemon's, with drift
  species:   { O, C, E, A, N },            // what it was born with
  mood:      Mood,                         // now
  base:      Mood,
  restless:  number,
  strongest: Cause | null,                 // and `causes`, the three
  thought:   { axis, why } | null,
  valence:   -1..1,  arousal: -1..1,       // for the body, the faces, the room's weather
  blend:     string | null,                // the one feeling several make: homesick, in awe, hurt (the Tiiny spec's)
  day?:      { from, to, moods: [Mood, at][], causes: Cause[] }   // asked for a span: how the day went, for the social feed
}
```

**Valence and arousal** [call: a projection, so every reader with two numbers reads the same two]: valence from glad,
companionship and belonging against sad, mad and afraid; arousal from excitement, afraid, mad and restless against
their calm ends. This is also the user's ladder in THE MIND'S MAP: one arousal, read as excitement, agitation or fear
by which mood carries it.

**What a face shows** (the user's decision, 2026-12-12): a blend, half the raw mood and half its distance from the
daemon's own base. The body, the faces and valence and arousal all read it. **Friendship** stays its own bond and only
raises belonging's resting value. **SUMMARY page 4's grid** becomes valence across, arousal down, with the same 16 lines.

### The API (every implementation the same)

```
mindNew(species, now)                -> Mind
mindPush(mind, event, now, config)   -> Mind
mindRead(mind, now, config)          -> State
mindSettle(mind, now, config)        -> Mind     // drift, ends of thoughts, stamps put right; run on any read or write
mindPack(mind) / mindUnpack(bytes)   -> the travelling record (below)
```

Pure functions, the clock brought in by the caller: the Tiiny's discipline, which is why it has tests that hold.

## The adapters

| Platform | In | Out | Profile |
|---|---|---|---|
| **The game** | its existing `Feelings_On...` hooks, now pushing events | SUMMARY page 4, THE SUBTLE LAYER | compact |
| **The companion** (hub, and the phone alone) | its log: care, steps, walks, routines, met, sleep; the clock's events; chat (C-795) | expressions, the MIND portal, persona, `self.ts`'s words | full |
| **The Tiiny app** | chat, scored | words in the prompt; Settings > Mind | full |
| **EUDAIMONIA (the site)** | none of its own today: it plays the ROM, so it reads the game's | the game's | (compact, read-only) |
| **The DAEMICOM** (later) | its own moments | its own | full |
| **The body** (later) | what the body senses, as events (picked up, dropped) | valence and arousal into `manner.py` | reads only |

### Full and compact

The **full** profile keeps everything above as a JSON record. The **compact** profile is the same rules on less: what
fits the game's six bytes.

The game's bytes (`cool, beauty, cute, smart, tough, sheen`: 48 bits, of which MAD's top bit is FEEBAS's, T-471, so
**47**):

| | bits |
|---|---|
| the eight moods, -10..10 whole, packed base 21 | 36 |
| the stamp, 10-minute ticks, wrapping at 14 days | 11 |
| **total** | **47** |

**Thirty more bits, outside those six bytes but in the same record** (so still 0 B of new save: 47 bits in the contest
bytes plus 30 in two other unused fields, 77 in all; found by the adapters design, checked in `include/pokemon.h`): Substruct0's `filler` bits 1-15
(bit 0 is read and written at `src/pokemon.c` 3499 and 3920) and the five contest ribbon ranks, `coolRibbon` to
`toughRibbon` (15 bits, never awarded or drawn in FRLG). Proposed there, and taken here as a [call]: drift packed base 9
(16 bits, the full fence of 4 for each trait), the thought's axis and rounds (5), time alone at the stamp for RESTLESS
(6), a format bit (1), 2 spare. A daemon traded in from a cartridge with contest ribbons would carry ranks there; the
format bit says whose they are, as T-471's bit does for BEAUTY. Before building, every read and write of these fields in
the engine is to be listed (`grep` for `filler` and each `*Ribbon`), as was done for `filler` bit 0. With these the game **does** ruminate (without the
why) and keeps its drift; it applies a trauma itself, and the companion works out slow drift at SYNC, where the clock
and the log are.

[call] A stamp that wraps at 14 days is safe because every mood is back at base 4 hours after its stamp; only a mind left
untouched for 14 days plus up to 4 hours could misread, and `mindSettle` on every withdraw rewrites it. **Not kept in
the compact profile:** causes, the thought's why, and the extreme-time record. Whole numbers mean the game's small pushes (a walk's 0.3) round away: the compact profile keeps a
fraction carry of the push in RAM per party slot [call], so eight walks still make a point. All of this must be
checked against `docs/engine.md` before it is built.

### Travelling (SEND and CALL HOME)

A daemon is in one place at a time (FIELD-GUIDE section 5). Its mind goes with it:

- **SEND.** The companion's SYNC reads the six bytes, unpacks a compact mind, and makes it full (no causes yet; a cause
  `"came from the game"` [guess]). From then on the companion is the mind's only writer.
- **CALL HOME.** The companion packs the mind (moods and stamp) into the six bytes the writer already owns. Causes and
  the thought stay behind on the device, kept for the daemon's next visit [call]. Drift, if question 5 finds it bytes,
  goes too.
- **The Tiiny's daemons** are anyone in the INDEX: a species mind per phone, born at its nature, not the player's own.
  [guess] When the companion and the Tiiny meet (C-795's chat), an AWAY daemon could be chatted with *as itself*; that is
  question 6.

## Where the core lives

[call] **In the companion, `server/src/psyche/mind/`**, written to run on the phone (no `node:*`, as `feelings.ts`
already is), on the mind side of C-387: it imports no machine and calls no model. The Tiiny already copies the
companion's code with `tools/copy_daemons.py`, so it gains the core by the copy it already makes, and its `app/src/mind/`
becomes the adapter (scoring, SQLite, Settings). The game gets a **C port** of the same rules, and both are held to one
file of **shared cases** (`mind/cases.json`: a mind, an event list, a clock, the expected state), which the companion's
tests and a host-built C test both run. A separate package on the PRAXIS pattern was the alternative: cleaner to pin,
but a new repository for one folder of code, and the Tiiny would copy it from two places.

## What it replaces, in order

1. **The core and its cases**, in the companion, with no caller yet.
2. **The Tiiny** moves onto it: the closest already, and the one with tests to prove nothing changed.
3. **The companion** moves onto it: `feelings()` becomes events from the log into the core; `expressions.ts` and
   the portal read State out (its five FELT entries become the eight, plus RESTLESS).
4. **The game** moves onto it: the C port, the new byte packing, an old save's four values carried across once (the
   ribbon bit says whose they are), SUMMARY page 4's grid read from valence and arousal.
5. **SEND and CALL HOME** carry it.
6. **The body** reads valence and arousal; the social feed is designed on `State`.

Each step stands alone and leaves every platform working.

## Tickets this would file (Redmine was out of reach from this session)

T-831 (this design) and, on approval: the core (C-, `app`); the Tiiny's move (C-, `app`); the companion's move (C-,
`app`); the game's C port and packing (T-, `game`); travelling with SEND and CALL HOME (C-, `app`). T-820/C-789 and
T-821/C-790 are answered by it: the first closes into the core, the second keeps only *writing the numbers*, and both
are told -10..10.

## Questions for the user, most important first

1. **Is "one mind" one set of rules, or one daemon everywhere?** This design gives every platform the same rules, and
   carries the player's own daemon's mind across SEND and CALL HOME. It does *not* make the Tiiny's INDEX daemons the
   player's own. Is that the "one mind" you meant?
2. **The fade: a straight line back over 4 hours, or halving every 3?** The Tiiny's line (your number, 2026-12-07) ends
   cleanly and makes drift exact; the half-life lingers (an eighth after 9 hours) and is what the game and companion
   feel like now. This design takes the line.
3. **RESTLESS:** a drive of its own that also drags engagement down while high (this design), or kept apart from the
   eight entirely?
4. **What is a trauma?** This design lets a platform mark an event `trauma` and moves a trait one point at once. Which
   events, and should a trauma be allowed past the fence of 4?
5. **Drift in the game.** Thirty spare bits were found (above), so the game can keep drift and a thought. The one choice
   left: the game applies a trauma at once, but slow drift from long moods is worked out by the companion at SYNC.
   Fine, or should the game track time at an extreme itself (it has no bits left for that)?
6. **Chatting with your own daemon on the Tiiny.** When one is AWAY, should the Tiiny talk to *it*, with its mind, rather
   than its species?
7. **Care's COMPANIONSHIP (C-789).** This design keeps care's needs apart and lets them push moods (a night alone
   pushes companionship down). Does care's COMPANIONSHIP go, now that it is a mood?
8. **Healing.** Should drift come back toward the species with time (14 days a point), or stay where life put it?

## Left to the builder

The exact numbers marked [call] (all DRAFT and in one config), the PUSHES table's rescaling, the shared cases, the C
port's fixed-point arithmetic, and how each adapter shows what it shows. Nothing a player reads is decided here.
