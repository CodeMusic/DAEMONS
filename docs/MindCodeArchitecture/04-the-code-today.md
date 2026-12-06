# 4. THE BRAIN as built -- where the code stands on 5 December 2026

*DRAFT, 2026-12-05 (C-742). What exists in `CodeMusic/daemons-companion`, read from the code (paths under `server/src/`
unless marked), so the project starts from facts. The nightly refactor that was moving files into this shape (C-518,
`docs/BRAIN.md` 10) is **held** until this project decides the architecture.*

## The two documents

- **`docs/BRAIN.md`** -- THE BRAIN's design: 1 where the vocabulary comes from; 2 two roads (the low road and the high
  road); 3 one signal, the same everywhere; **4 hemispheres and the corpus callosum** (*a host is a hemisphere*; hosts
  meet only through the CORPUS CALLOSUM, `SynapticPathways`; the Pi Zero and the LLM630 kit are the plainest pair); 5 the
  regions, one by one, and 5.9 later regions (Default Mode Network, somatosensory and vestibular, Psychic Cortex,
  Emotional Regulation, Bicameral Perspectives); 6 which hosts run which region; 7 what happens when a part is missing;
  8 where the code lives; **9 decided -- "neuroscience for the machine, psychology for the mind": a MIND module is handed
  a region and never imports one**; 10 the nightly refactor.
- **`docs/BRAIN-MAPPING.md`** -- the research behind the regions, the machine-learning side, and **the mapping, file by
  file** (server, HANDS, phone, firmware, seer, DAEMONS `ai/`, engineAi), then the review and each night's scope.

## The signal (`machine/brain/signal.ts`, which runs on the phone too)

- **Five MODES**: perception, cognition, expression, proprioception, synesthesia.
- **Three RINGS**: body < home < world. Anything that carries a person (self, journal, dream, speech) is *home at most*.
- **Twelve REGIONS**, each with its verbs:

| Region | Verbs | Notes |
|---|---|---|
| brainstem | vitals, reflex, sleep, wake | |
| hypothalamus | drives, clock | |
| thalamus | relay, attend, gate | the router (`candidates`, `relayThrough`, `relay`) |
| salience | appraise, affect, tag | "the low road, System One, with the amygdala" |
| cortex.prefrontal | think, plan, hold | |
| cortex.language | speak, comprehend | Broca / Wernicke |
| cortex.auditory | hear, imagine | |
| cortex.visual | see, imagine | |
| cortex.motor | voice | |
| hippocampus | encode, recall, consolidate, navigate | |
| basal_ganglia | repertoire, select, act, stop | THE HANDS |
| cerebellum | predict, learn, tempo | `class Cerebellum`: a forward model of each host and region over its last 20 calls |

- **The doors**: `brain/connectome.ts` (`GET /api/brain/connectome`) and `brain/door.ts` (`POST /api/brain/signal`, which
  serves only cortex.language speak and cortex.auditory hear today).
- **The router**: `machine/thoughtroute.ts` (the thalamus): each mind's power (the Tiiny 40, an endpoint 30, a phone 8,
  a module 2), private jobs kept home, a mind resting after three failures, paid minds last.

## Which files carry which region today (their `// BRAIN:` header lines)

| Region / kind | Files |
|---|---|
| interface | `machine/brain/signal.ts` |
| thalamus | `machine/thoughtroute.ts`, `tiinyfirst.ts`, `talkjobs.ts`, `procmesh.ts`, `brain/door.ts`; `app/platform/mesh.ts`; `seer/make.py` |
| cerebellum | `machine/mindlog.ts` |
| brainstem | `machine/tiinykeep.ts`; `firmware/llm630/kitd.py` |
| hypothalamus | `firmware/pizero/src/kit/policy.*` |
| cortex.prefrontal | `machine/schedule.ts` |
| cortex.language | `machine/llmtalker.ts` |
| cortex.visual | `machine/seeing.ts`, `machine/comfy.ts` |
| cortex.auditory | `machine/hotwords.ts`, `machine/musicdoor.ts`; `seer/stt/whisper_server.py` |
| cortex.motor | `machine/say.ts` |
| basal_ganglia | `commands.ts`, `site/jobs.ts`, `site/hands_main.ts`; `firmware/pizero/src/hands*` |
| host | `machine/module.ts`, `house.ts`, `tiiny.ts`; `app/platform/mind.ts`, `lend.ts`; the ESP32 and Pi Zero kits |
| connectome | `machine/endpoints.ts`, `discover.ts`, `brain/connectome.ts`; `app/platform/endpoint.ts` |
| bridge | `machine/stackflow.ts`; the Pi Zero's `kit/stackflow.*` |
| pathway | `hoard/makings.ts`; the ESP32's `talk.cpp`, the Pi Zero's `pages/talk.cpp`; `seer/n8n/make_workflows.py` |
| none | `meetsafe.ts`, the rest of `hoard/` and all of `aether/`, the voice, song, sleep and drift files, `machine/perspective.ts` ("a region only by a night the user approves"), and more |

**Where the mapping doc and the headers disagree** (seven): `thoughtroute.ts` (doc: relay, attend; header: relay,
gate); `songs.ts`, `voice.ts`, `voicebank.ts` (doc: cortex.motor; header: none); `sleeptracks.ts` (doc: cortex.auditory;
header: none); `tasks.ts` (doc: salience; header: none); the Pi Zero's `kit.h` (doc: corpus callosum; header: host);
`discover.ts` (doc: thalamus; header: connectome). **The MIND -- `psyche/` and `damagotchi/` -- carries no BRAIN tag at
all, deliberately** (BRAIN.md 9).

## The two-way pattern, already built

- **The dream** (`damagotchi/dreams.ts`, run by `tellDream` in `api.ts:1838`): a written dream at once (`keepNight`);
  then, when a home mind is up and the household's perspective setting asks for both ways, `dreamTwice` tells it **in
  order** (`LENS.left`) and then **all at once** (`LENS.right`), one after the other because the Tiiny answers one at a
  time, and `mergeAsk` makes **one whole dream** of the two, *"and let each correct the other"*. The ledger names the
  parts "the left hemisphere's telling", "the right hemisphere's telling", "the two made whole". The app shows them red,
  blue and purple (`app/damagotchi/Dreams.tsx:46`). How much of its own song the daemon knows (C-486) tilts the telling
  toward its type's side.
- **Generalised** in `machine/perspective.ts`: IN ORDER, AT ONCE, WHOLE for six tasks -- dreaming, symbolism, dream
  signs, memory, meetings, journal -- with the rule *never "left" or "right brain" to the thinker*.
- **REASON and INSTINCT in the code**: `psyche/lean.ts` (each of the 18 types on a side, 9 each; CONTENT -> REASON,
  CONTEXT -> INSTINCT; the player's balance), `game/save/profile.ts` (the player's title choice), `psyche/arcana.ts`,
  `psyche/voiceof.ts`, and the app's dream, battle and card screens.

## The feelings (the three brains' raw material)

- **`psyche/feelings.ts`** (C-120, built): five axes -- glad, mad, sad (0..100), calm (-100..100), restless (a drive that
  builds with idle time). Each event kind gives a fixed push that **decays to neutral** with a three-hour half-life;
  the strongest push names the cause. Feelings are derived from the record, never stored.
- **Read by**: `core.ts:451` `daemonFeelings` (with care: days of hunger or thirst add sadness), `damagotchi/
  expressions.ts` (the strongest past its threshold -> the sprite's face), `damagotchi/self.ts` (feelings -> words),
  `psyche/intuition.ts` (the Subtle Layer's CLOSURE, ATTUNEMENT and VOLTAGE), and the voice, paint and sleep-sound moods.
- **Not built**: C-653 (a push scaled by surprise against what was expected for that person and hour) and C-713 (a
  feeling as the gap between the day the daemon expected and the day that came; REVIEW FIRST).

**For file 2**: there is one set of feelings, read by many consumers, with no layers and no override. The salience
region (*the low road, with the amygdala*) exists in the signal but no feeling code is tagged to it.
