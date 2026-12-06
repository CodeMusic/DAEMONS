# 1. The two hemispheres -- and the code's two halves

*DRAFT, 2026-12-05 (C-742). A context file for THE MIND'S MAP project: what the code's left and right halves would each
hold, and what joins them. It is a shape to build with, not a claim about brains -- the bible's own rule (0.5): "the
hemisphere reading -- McGilchrist most prominently -- is a live argument and not a settled result, and this project
uses it as a shape to build with, never as a citation."*

## Why the code should have two halves

The project already makes this claim three times in three media:

- **The game**: every pair it is built on -- REASON / INSTINCT, CONTENT / CONTEXT, the northern and southern
  hemispheres of its world, the two editions -- is one argument, and the type chart lets neither side win outright
  (bible 0.5, "Why two is better than one, which is the whole point": *neither perspective is the correct one and
  neither is the supervisor*).
- **Penphin** (2024-25, `docs/lineage.md`): a logic model and an emotion model that must agree before acting -- the 2013
  plan for *Serial and Parallel Processing in relation to Logic and Emotion*.
- **Perspective Thinking** (the FRM's language): a logical perspective and a creative perspective, held together.

The companion's code says it in places but not in its shape (file 4 has the detail):

- **The pattern is built, for six tasks.** `machine/perspective.ts` writes dreaming, symbolism, dream signs, memory,
  meetings and the journal three ways -- IN ORDER, AT ONCE, then WHOLE -- and the dream ledger names those parts "the
  left hemisphere's telling", "the right hemisphere's telling" and "the two made whole" (`api.ts:1858`).
- **THE BRAIN uses "hemisphere" for something else.** `companion/docs/BRAIN.md` 4 says *a host is a hemisphere*: a
  machine, joined to others only through a corpus callosum (`SynapticPathways`). Its twelve regions (`signal.ts`) sit in
  one flat table with no sides.
- **In the code, `Hemisphere` means the seasons**: `type Hemisphere = "north" | "south"` (`psyche/months.ts:16`).

**The proposal: two hemisphere folders, cortices as the level beneath them (where today's modules sit), and a corpus
callosum between them that is the only way across** -- which means deciding what to do with BRAIN.md's host meaning
and the seasons' type name (open question 5).

## The two lists

| LEFT -- REASON, CONTENT, the logical perspective | RIGHT -- INSTINCT, CONTEXT, the creative perspective |
|---|---|
| **language**: words, grammar, naming, the literal sense | **music**: melody, rhythm, tone of voice, prosody |
| **time**: sequence, order, before and after, schedules | **the whole at once**: everything arrives together, no steps |
| **bottom-up**: built from parts, each licensed by the last | **top-down**: the gestalt first, the parts read from it |
| **linear, serial**: one thing at a time | **non-linear, parallel**: many partial things at once |
| **logic**: proof, consequence, rules, counting | **emotion**: feeling, valence, mood, the felt sense |
| **literal**: what was said | **metaphor**: what it is like; free association |
| **analysis**: taking apart, categorising, the known | **synthesis**: putting together, the novel, the unexpected |
| **detail**: the focused beam of attention | **context**: the broad, open field of attention |
| **explicit**: can show its working, can be replayed | **implicit**: arrives whole, cannot show its working |

The bible's own sentence for the pair (0.5): *receiving many partial things simultaneously is not a degraded version of
receiving one complete thing; it is a different faculty, and it is the one we call perception -- associative,
top-down, arriving whole, unable to show its working* (CONTEXT). *Serialising the same material -- putting the partials
in an order, one at a time, each licensed by the last -- is the other faculty* (CONTENT read through LOGIC). **An order
is a before and an after, so a mind that works serially is a mind that has time in it.**

## The dream, as the first place to build it

A daemon's dream already has three parts (`damagotchi/dreams.ts`: `LENS.left`, *"tell it in order, as it went"*;
`LENS.right`, *"tell it as it arrived: all at once, the whole of it before any part"*; `mergeAsk`, *"now tell it once,
whole ... and let each correct the other"*). Today they are three prompts in one file. The proposal maps them:

| Part of the dream | Hemisphere | What the code there does |
|---|---|---|
| **The reason dream** | LEFT | shapes the prompt and reads the result as sequence, cause and meaning: what happened, in order, and what follows |
| **The instinct (intuition) dream** | RIGHT | shapes the prompt and reads the result as image, feeling and association: what it was like, what it rhymes with |
| **The integration** | **CORPUS CALLOSUM** | takes both and makes one dream out of them, without either one supervising the other |

So the dream module would *call into* the left hemisphere for its reason half and the right for its instinct half, and
the corpus callosum would hold the integration. Every other feature that has two halves (a meeting's summary against
its day-dream, a journal's facts against its mood, a song's words against its music) could be built the same way.

## The corpus callosum is a rule, not just a folder

- **Nothing crosses except through it.** A left cortex never imports a right one directly. That is what makes the
  halves real rather than decorative, and it is the place to log, test and limit cross-talk (file 3).
- **Neither half supervises.** The integration is a third thing, not the left half correcting the right (or the
  reverse). The bible's rule for the editions, and Penphin's rule for its two models: both speak before it acts.
- **When the halves disagree, the disagreement is kept.** *Merge Conflicts of the Mind* (`docs/lineage.md` 4.5) reads
  mental illness as git desync: hemispheric branches that stop merging, and confabulation as a hotfix -- *"It doesn't
  restore reality -- it just restores cohesion."* An integration that silently papers over a conflict is that hotfix.

## Open, for the project to settle

1. Which cortices go on which side, and which sit in neither (the relay, memory, the body's senses)?
2. Does the corpus callosum carry *data* (both halves' results) or *signals* (THE BRAIN's existing signal format,
   `signal.ts`)? The second reuses what is built.
3. Is every feature two-halved, or only the ones with a real reason/instinct split (dreams, meetings, journal, music)?
4. Where do REASON and INSTINCT (the game's words) appear in the code's names, and where the anatomical ones?
   (`perspective.ts` keeps a rule today: *never "left" or "right brain" to the thinker* -- the models are never told.)
5. BRAIN.md calls a **host** a hemisphere and the link between machines the corpus callosum. Keep that meaning and find
   new words for the two ways of processing, or move the hemispheres to mean the two ways and call hosts something
   else? And `Hemisphere` (north/south) in `psyche/months.ts` would want a new name either way.
