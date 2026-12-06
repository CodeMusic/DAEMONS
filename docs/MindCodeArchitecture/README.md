# THE MIND'S MAP -- the companion's code as a brain

*DRAFT, 2026-12-05 (C-742; the user, 2026-12-05, answering C-518). The context for a Claude project where the companion's
code architecture is settled before THE BRAIN's nightly refactor (C-518, now held) moves anything. **Discuss and decide
there; implement afterwards.** The project's name, description and instructions are in [PROJECT.md](PROJECT.md).*

## The idea, in one paragraph

The game is built on pairs -- REASON and INSTINCT, CONTENT and CONTEXT, the northern and southern hemispheres, a
logical and a creative perspective -- and on the claim that a mind is the argument between its halves. The code should
have the same shape: **a left and a right hemisphere** (language, time, sequence, logic, the literal; music, the whole
at once, emotion, metaphor), **cortices** beneath them where today's modules sit, a **corpus callosum** that is the only
way across (the dream's reason telling, instinct telling and their integration are the first place to build it), **three
layers by age** (reflex, feeling, reasoning; black and white, colour, many dimensions; the older able to override the
newer), and a deliberate amount of **cross-talk**: too little and understanding will not generalise, too much and
everything bleeds into everything -- so the crossings between senses become named translators, a SYNESTHESIA of its
own.

## Read in this order

1. [The two hemispheres](01-the-two-hemispheres.md) -- the left and right lists, the dream's three parts, the corpus
   callosum as a rule.
2. [The three brains](02-the-three-brains.md) -- reptilian, mammalian, human; proto-emotions, emotions, abstraction;
   override (excitement, agitation, fear; arousal underneath).
3. [Cross-talk and synesthesia](03-cross-talk-and-synesthesia.md) -- the FRM's tree and PARALLAX links as the brain's
   local wiring and its long-range fibres; too little and too much; every crossing between senses in the code today.
4. [THE BRAIN as built](04-the-code-today.md) -- the signal, the twelve regions, which file carries which, the two-way
   pattern already built, the feelings.
5. [The project](PROJECT.md) -- its name, description and instructions, and how to make it.

## For review: the files to add to the project

From **`CodeMusic/daemons-companion`** (public):

| File | Why |
|---|---|
| `docs/BRAIN.md` | THE BRAIN's design, its decisions (9) and the refactor's nights (10) |
| `docs/BRAIN-MAPPING.md` | the research, and the mapping file by file |
| `LAYOUT.md` | where every kind of code lives today |
| `server/src/machine/brain/signal.ts` | the signal: modes, rings, regions, the cerebellum, the relay |
| `server/src/machine/thoughtroute.ts` | the router (the thalamus) |
| `server/src/machine/perspective.ts` | IN ORDER, AT ONCE, WHOLE for six tasks |
| `server/src/damagotchi/dreams.ts` | the dream's three tellings |
| `server/src/psyche/feelings.ts` | the feelings |
| `server/src/psyche/synesthesia.ts` | the Synesthesia class |
| `server/src/hoard/spells.ts` | the HOARD's SPEAK, RECITE, WEAVE and ASK -- called spells today, to become conjurings (C-624) |
| `docs/PROJECTS.md` (section 14) | the two kinds of LINK: the tree and PARALLAX |

From **`CodeMusic/DAEMONS`** (public):

| File | Why |
|---|---|
| `docs/MindCodeArchitecture/` | this folder |
| `FRM/README.md` | the FRM: cycles, a ticket's way, the words |
| `docs/vision.md`, section 0 (0.1 to 0.6) | the craft rules, the CFM's loop (0.3), the two perspectives (0.5) |
| `docs/lineage.md` | Penphin's two hemispheres, *The Stereo Mind*, *Merge Conflicts of the Mind* (4.5) |
| `embodied/CLAUDE.md` (`CodeMusic/daemons-embodied`) | the oldest layer in practice: STOP outside any model, reflexes with no model |

*The bible is long (over 9,000 lines). If the project's knowledge fills, add only section 0 by uploading an extract.*

## What happens after

The project's decisions come back as tickets (C-742's children), BRAIN.md is rewritten to match, and C-518's nights are
re-planned against the new shape -- each one small, reversible and pinned by tests that show behaviour is unchanged.
