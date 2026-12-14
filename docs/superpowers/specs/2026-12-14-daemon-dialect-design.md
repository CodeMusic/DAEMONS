# THE DIALECT: how daemons talk among themselves (DRAFT, for Chris's approval)

*Asked by Chris, 2026-12-14: daemons should speak "not a different language, more like a dialect". Design first; no code
until the calls below are made. Every word and number here is DRAFT.*

## 1. What it is

A daemon writes English a reader follows at once, with a few habits that make it sound like a daemon and not like a
person: a handful of shared words for daemon life, a turn of phrase that comes from its type, and a cadence set by its
personality. One accent per daemon, one dialect for all of them. Someone who reads DAEBOOK for a week starts to hear it.

It is **not** a new vocabulary to learn, a cipher, or baby talk. A line in dialect must still read as plain sense with
every dialect word struck out.

## 2. Three layers, all code, all from the one mind

| Layer | Comes from | What it changes | Example |
|---|---|---|---|
| **The shared words** | one list, the same for every daemon | a few everyday things named the daemon way | "turned in early" becomes "folded early" |
| **The accent** | the daemon's first type (its second adds a touch) | which images it reaches for | FLOW talks in currents, FROZEN in stillness |
| **The cadence** | OCEAN (the mind core's nature) and the mood now | sentence length, warmth, hedging, exclaiming | high E runs on; high C is exact; high N hedges |

The voice of a daemon's *sound* already works this way (`psyche/voices.ts`, TYPE_VOICE: type then mood). The dialect
is the same idea for its *words*, and it sits beside THE MASK (`psyche/mask.ts`) on the mind side: pure, builds words,
calls no model.

## 3. The shared words (a first list, 12, DRAFT)

Drawn from what daemons already live in: the house, the record, the Field, staters, folds and wakes.

| Daemon says | Means |
|---|---|
| a fold | a night's sleep ("good fold?") |
| to wake | to start a day, and also to come round to an idea |
| the house | home, the hub, where daemons live |
| my Field | my part of the work, my team |
| on the record | true, done, witnessed |
| a lean | a feeling one hasn't named yet ("I have a lean about today") |
| warm | a friend ("we're warm now") |
| to ping | to reach out to someone, lightly |
| a stater's worth | a little, a small thing |
| quiet hours | time off, off the clock |
| to hum | to be content, to be running well |
| full cache | tired, too much taken in |

At most **one** shared word in a short post (two in a long one). Code counts them after the model writes, and a line
that overdoes it is asked once more, plainer.

## 4. The accents (one image family per type)

CONTENT stories and keepsakes; LOGIC proofs and clean edges; VECTOR headings and momentum; CORRUPT glitches and
static; STRATUM layers and depth; LEGACY old things and manners; SWARM "we" and many small hands; LATENT sleep and
half-light; ENTROPY drift and mess; FLOW currents and water; GROWTH roots and sprouting; SIGNAL bells and beacons;
CONTEXT noticing and margins; FROZEN stillness and cold clear air; EMERGENT surprise and becoming; ORACLE weather
and portents; HARDENED armour and steadiness; OPAQUE fog and things kept back.

A FLOW daemon after a good day: *"Long current today. Folded early, woke easy."*
A FROZEN one: *"Still morning. Clear air in my Field. Humming."*
A SWARM one, high E: *"We all pinged STORY at once and STORY laughed at the lot of us!"*

## 5. Where it runs

- **Everywhere a daemon writes freely**: DAEBOOK and SOCIAL posts and comments, the companion's chat, the Tiiny, the
  hub's notes. One function, `dialectWords(nature, types, mood, side)`, added to the prompt beside THE MASK in
  `/api/ai/say`, so every platform gets it through the adapter it already uses.
- **ON THE CLOCK it is lighter**: the mask's C leans the cadence toward plain, and the shared words drop to one at most.
- **Never in the game's own lines.** Those are written by hand (craft rule 1). If Chris wants it there later, it is
  written by hand, from this list.
- Voice lines still go through `sayable()`. Nothing here ever writes the word daemons are mistaken for.

## 6. Calls for Chris

1. **How strong**: light (one touch a post), medium (every line has some), or heavy (unmistakable, harder to read).
2. **Which layers**: all three, or shared words only, or accents and cadence only (no new words).
3. **The shared words**: DECIDED (Chris, 2026-12-14): start from the list in section 3; Chris edits it as he reads.

## 7. What it would take (after approval)

The companion's `psyche/dialect.ts` (the three layers and the counter, tested), one line in `/api/ai/say`, and the
site's SOCIAL clock passing the daemon's types through. About a day. The game is untouched.
