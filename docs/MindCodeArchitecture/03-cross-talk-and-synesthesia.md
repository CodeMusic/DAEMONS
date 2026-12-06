# 3. Cross-talk -- modules, PARALLAX, and how much the parts should hear each other

*DRAFT, 2026-12-05 (C-742). A context file for THE MIND'S MAP project: how the code's parts are connected, using the
same two kinds of link the FRM uses for a company, and what goes wrong with too little or too much talk between them.*

## The brain, the company and the code: one shape

The FRM (`FRM/README.md`) and EUDAIMONIA's core (`companion/docs/PROJECTS.md` section 14, idea 4) already name **two
kinds of LINK**:

| | In a company | In a brain | In the code |
|---|---|---|---|
| **The tree** -- one to one, what reports to what | the reporting line: a team reports to an area, an area to the company | local wiring: a region's neurons talk mostly to their neighbours and to the region above; this is what makes a **module** | a module imports what is below it and is called by what is above it |
| **PARALLAX** -- across the tree, between parts that do not report to each other | the PARALLAX meeting: *perspective with return* (the user) -- each side experiences the other's world and comes back with a new way to see | long-range connections: association fibres within a hemisphere, the **corpus callosum** between the two | a deliberate, named channel between modules that do not own each other -- THE BRAIN's relay and signals, and the corpus callosum of file 1 |

The tree gives **specialisation** (each part good at one thing). PARALLAX gives **integration** (the parts able to
use what the others know). A mind -- or a company, or a codebase -- needs both, in the right amount.

## Too little cross-talk: understanding that will not generalise

When modules only talk up and down their own tree:

- **Brittle understanding.** Each part knows its own case and nothing near it, so **change one detail and the
  understanding is gone** -- the part has memorised, not understood. In machine learning this is overfitting; in a
  company it is a silo; in a brain the extreme case is the split brain, where each hemisphere acts on what it alone saw
  and the speaking half confabulates a reason for what the other did.
- **Duplication.** Two modules solve the same problem twice, differently, because neither can see the other (the
  continuity review of 2026-12-04 found exactly this: HANDS built twice with two rules for asking, C-462 and B-8).
- **No transfer.** What the music module learned about mood cannot reach the dream module that needs it.

## Too much cross-talk: synesthesia

When everything talks to everything:

- **Senses bleed into each other.** In people, synesthesia -- hearing colours, seeing numbers as having colour, tasting
  words -- is linked to *extra* connection between regions that are usually kept apart (the cross-activation account,
  Ramachandran and Hubbard, 2001; less pruning of early connections in development). It is not an illness, and it can be
  a gift: many synesthetes describe it as a richer world. But it is involuntary and fixed.
- **In code**, excess cross-talk is a tangle: any change ripples everywhere, nothing can be tested alone, and a module's
  behaviour depends on everything else's state.
- **The design lesson: make synesthesia deliberate.** The companion *wants* crossings between senses -- a picture given
  a voice, a picture made into a song, a mood made into music. Those should be **named, one-way translators** that sit
  on the PARALLAX links, not accidental bleed through shared state. Then the richness is kept and the tangle is not.

## A rule of thumb for the architecture

1. **Inside a cortex**: talk freely (the tree).
2. **Between cortices in one hemisphere**: through named association links, few and visible.
3. **Between hemispheres**: only through the corpus callosum.
4. **From one sense into another**: only through a named translator (below), so every crossing can be listed, tested
   and switched off.
5. **Measure it.** A cross-talk count per module (how many other modules it reaches) is the codebase's own
   connectome; the project can set a range for it -- too low and it is a silo, too high and it is a tangle.

## The companion's synesthesia today

**SYNESTHESIA is already one of THE BRAIN's five modes** (`machine/brain/signal.ts:13`: perception, cognition,
expression, proprioception, synesthesia -- "RoverByte's five"), and the app has a page of it (`app/damagotchi/
Synesthesia.tsx`, *"one sense given as all the others"*). Every crossing from one sense into another, as built (paths in
`companion/server/src/` unless marked):

| Function | File | From -> to |
|---|---|---|
| **`Synesthesia`** (`day`, `month`, `note`, `hz`, `colourWords`, `beatIn`, `daemon`) | `psyche/synesthesia.ts:102` | time, day, month -> a note -> a colour -> a frequency -> a number; a daemon -> its three notes (key, day, month) |
| **SPEAK** (a conjuring, C-624) | `hoard/spells.ts:20`, `hoard/makings.ts:347` | a picture -> a voice, its words, a moving mouth (a video) |
| **RECITE** | `hoard/spells.ts`, `makings.ts:305` | text -> a voice |
| **WEAVE** | `hoard/spells.ts`, `makings.ts:356` | several pictures -> a film with music |
| **ASK** | `hoard/spells.ts`, `makings.ts:407` | a picture, sound, text or creation -> an answer in its own voice |
| `seen`, `speaking` | `hoard/makings.ts:260, 274` | a picture -> a description; a voice and a mouth -> a lip-moving video |
| `SEE_PROMPT`, `imagineAsk`, `textVoiceAsk`, `askedAsk` | `psyche/photovoice.ts:36, 86, 108, 121` | a picture -> its tag, colours, mood and mouth; a seen picture -> a voice; a text's facts -> a voice; a file -> answers as itself |
| `sequenceSongAsk`, `underscoreCaption` | `psyche/photovoice.ts:131, 142` | scenes -> song words and style; moods -> a music caption |
| **PERSONA**: `buildPersona`, `personaOf`, `personaVoice` | `psyche/persona.ts:77`, `psyche/personaof.ts:104, 129` | the day's facts and weather -> a persona; facts -> a persona; a persona -> a voice |
| **VOICE**: `moodOfVoice`, `ownVoice`, `voiceRecipe`, `playerVoice`, `voiceOf` | `psyche/voices.ts:46, 73, 95`, `psyche/voiceof.ts:47, 109` | feelings -> how it speaks; a species -> a voice's touch; a daemon -> a voice design; a save and its REASON / INSTINCT choice -> the player's voice; any speaker -> a voice |
| `nowSensed`, `paintPalette`, `museOf` | `psyche/muse.ts:50, 57, 70` | time and season -> words; month and notes -> a palette; persona, journal and dream -> a creative context |
| `moodOfPaint`, `paintStyle`, `imagePromptOf`; `comfyPaint` | `psyche/easel.ts:53, 65, 116`; `machine/comfy.ts:32` | feelings -> colours; type, species and mood -> a painting style; a scene -> a picture |
| `moodBand`, `sleepRecipe`, `reverieRecipe`; `musicPiece` | `psyche/sleepsound.ts:76, 99, 150`; `machine/musicdoor.ts:13` | feelings -> a mood band; a daemon's mood -> music (key, tempo); words -> music |
| `singAsk`, `captionOf` | `psyche/sing.ts:15, 46` | a persona and a request -> song words; a style and a voice -> a music caption |
| `carrierOf`, `bandWord` | `psyche/drift.ts:37, 74` | a musical key -> a binaural carrier (Hz); a frequency -> a brainwave band |
| `stimTarget`, `lightTarget`, `rateOf` | `psyche/entrain.ts:82, 119, 144` | a drift or beat -> the stimulator's level; a beat -> light; a colour or note -> a rate |
| `reverieAsk`, `driftFromMind` | `psyche/reverie.ts:28, 113` | a described sound -> a drift timeline |
| `daemonPalette`, `monthOf` | `psyche/palette.ts:36`, `psyche/months.ts:48` | notes -> rows of colour; a month -> a hue and a chord |
| `leanPan` | `psyche/lean.ts:66` | the player's REASON / INSTINCT balance -> stereo pan |
| app | `app/sound/{binaural,entrain,ownSong,noteVoices}.ts` | the phone's side of the above |

**What the table shows for the architecture.** There are more than forty crossings, nearly all in `psyche/`, each
written as its own small function and none of them passing through THE BRAIN (almost all are tagged `none`, or not
tagged at all; MIND files carry no BRAIN tag by design, BRAIN.md 9). They are already **named, one-way translators** --
the rule above -- but they are not gathered in one place, not listed as links between senses, and not countable. The
project can decide whether SYNESTHESIA becomes a place in the tree (a folder of translators on the PARALLAX links), or
stays a mode that any cortex may use.
