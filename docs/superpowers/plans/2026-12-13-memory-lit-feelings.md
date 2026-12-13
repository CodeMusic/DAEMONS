# MEMORY-LIT FEELINGS: AT ONCE, IN ORDER and the corpus callosum -- Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Give ONE MIND's core a memory it is read through. Build `server/src/psyche/mind/lit/` in the companion: traces and gist kept beside a mind, two readings of every event (AT ONCE, the quick free-associative one; IN ORDER, the slow time-bound one), and the corpus callosum that makes one push of them for the core's `mindPush`. Then the hub's lane daemons and the Tiiny call it.

**Architecture:** A new folder beside the core, MIND side, pure, phone-safe. `litPush(mind, memory, event, now, who, config)` = IN ORDER's factor + AT ONCE's colour, joined by the callosum into one ordinary `MindEvent` (`shifts` set), handed to the core's own `mindPush`, then `remember`. The core does not change. With an empty memory, `litPush` gives exactly the mind `mindPush` gives: every case in `cases.json` proves it.

**Tech Stack:** TypeScript (the companion server's `tsc` and `vitest`), Node 22.13 or later. Runs on the phone and on the Tiiny (no `node:*`, no `fs`, no imports outside `mind/`).

**Spec:** DAEMONS `docs/superpowers/specs/2026-12-12-memory-lit-feelings-design.md` (T-831's follow-up, PR 60; approved by the user 2026-12-13, "all designs approved", with its [call]s standing).

**Its two open questions** were put to the user on 2026-12-13 as cards. This plan builds the recommended answers and changes if the user picks otherwise:
- Q5, the player's lean: **species only for now.** The weights come from the species' two types; `who.tilt` (default 0) is the hook a later part can feed from MARKS.
- Q6, excitement: **excitement widens PARALLAX.** While arousal is 0.6 or more and excitement carries it, the dial is raised by half. The noise rule still caps it.

## Global Constraints

- Every file in `lit/` starts with the C-290 line and cites T-831. It imports only from `../` (the core) and its own folder, never `lean.ts`, `synesthesia.ts` or anything else in `psyche/`: the Tiiny copies the folder whole. What it needs from outside (a type's side, a sense's key) the caller hands in.
- MIND side (C-387, C-428): nothing imports `server/src/machine/`; no model. `LAYOUT.md` names the folder and each new file in the same commit (C-292); `server/test/layout.test.ts` passes.
- Determinism: no `Date.now`, no `Math.random`. The only chance is `chance(seed, at, salt)`, a 32-bit hash. The same memory and events give the same mind on every machine.
- A memory never leaves the machine that made it. It is never packed for the cartridge (0 B on the game) and never synced.
- Every number lives in `LIT_CONFIG` and is DRAFT; say so at its top. No player-facing words: `why` and the split's names are the code's, never printed in the game (craft rule 1).
- DAEMONS is said DAY-mons. `npm test` and `npm run typecheck` in `server/` are clean before every commit; commit messages cite T-831.

## Review Focus

1. **The core is untouched.** `cases.json` through `litPush` with an empty memory equals `mindPush`, to the last digit (Task 7).
2. **No mood moves further than the core allows.** Colour is capped at +-1 a mood, the factor at 0.5..1.5, and the joined push clamped to +-3 before the core bends it (Task 6).
3. **Nothing holds forever.** Every trace fades and is folded or let go; kept traces are 24 at most; likenesses 7 (Task 2).
4. **A damaged or older memory** (missing fields, NaN, unknown kinds, 10 000 traces) is made sound by `memoryNormalize` and never throws (Task 1).
5. **The clock going backwards** neither lights a trace from the future nor folds one twice (Tasks 2, 4).
6. **Personality bends once.** A trace keeps the push before nature bent it; lighting it again is bent once, in the core (Task 3).

---

## File Structure

| File (in `server/src/psyche/mind/lit/`) | Responsibility |
|---|---|
| `types.ts` | `Trace`, `Gist`, `Likeness`, `Memory`, `LitWho`, `Split`, `LitState`, `LitConfig`, `LIT_CONFIG` |
| `memory.ts` | `memoryNew`, `memoryNormalize`, `remember`, `fold` (the night), `fade`, `chance` |
| `inorder.ts` | `inOrder(memory, event, row, now, cfg)` gives `{ factor, why }`: streak, habit, contrast, the Day hook |
| `atonce.ts` | `atOnce(memory, event, row, now, who, gate, cfg)` gives `{ colour, lit, crossed, noise }`: kin, PARALLAX by shape, likenesses, senses |
| `callosum.ts` | `weights(who)`, `gate(state)`, `join(row, factor, colour, w, cfg)` gives `{ push, split }` |
| `index.ts` | `litPush`, `litRead`, `litFold`; re-exports the types |
| `server/test/mind/lit/*.test.ts` | one test file per source file |
| `server/test/mind/lit-cases.json` + `lit-cases.test.ts` | the shared lit cases (the Tiiny runs them on its copy) |

---

### Task 1: The folder, its types and config, a sound memory

**Files:** create `lit/types.ts`, `lit/memory.ts` (`memoryNew`, `memoryNormalize`, `chance` only); test `server/test/mind/lit/memory.test.ts`; modify `LAYOUT.md`.

```ts
export type Trace = { kind: string; at: number; push: Partial<Mood>; tags: string[]; kept?: true };
export type GistRow = { n: number; mean: Mood; hours: number[]; every: number };   // hours: 6 bands of 4 h; every: minutes
export type Likeness = { a: string; b: string; shape: Mood; seen: number; at: number; crossings: number[] };
export type Memory = { v: 1; traces: Trace[]; gist: Record<string, GistRow>; likenesses: Likeness[]; pending: Crossing[]; noise: { at: number; v: number }[]; folded: number };
export type Crossing = { a: string; b: string; shape: Mood; at: number };
export type LitWho = { seed: number; sides: ("REASON" | "INSTINCT")[]; tilt?: number };
export type Split = { axis: Axis; atOnce: number; inOrder: number; at: number };
export type LitConfig = { tracesMost; keptMost; foldDays; keptAt; fadeDays; keptFadeDays; litMost; share; colourMost;
  parallaxBase; parallaxPerInstinct; parallaxShape; excitedWiden; likenessAfter; likenessDays; likenessesMost;
  factorLeast; factorMost; streakUp; streakWear; streakMost; habitFelt; surpriseFelt; contrastFelt;
  splitAt; gateArousal; gateReason; senseHalf; noiseAt; noiseDrag; tagsMost; tagLength };
```

- [ ] Test: `memoryNormalize` of `null`, `{}`, a record with NaN stamps, unknown kinds, 10 000 traces and over-long tags returns a sound memory (64 traces at most, tags 8 at most of 24 chars, lowercase words) and never throws.
- [ ] Test: `chance(seed, at, salt)` is in 0..1, the same for the same inputs, and spreads (1000 draws, mean within 0.45..0.55).
- [ ] Implement; `LIT_CONFIG` holds the spec's numbers (64, 24, 7 d, push 2, fade 7 d / 30 d, 7 lit, share 0.2, colour 1, dial 0.10 + O/100 + 0.03 an instinct type, shape 0.8, excited x1.5, 3 in 30 d, 7, 0.5..1.5, 0.15 / 0.1 / 1.5, 0.8, 1.2, 1.1, split 0.5, gate 0.6 and wR 0.2, senses half, noise 1 an hour drags engagement 0.5).
- [ ] Name the folder and both files on the MIND side of `LAYOUT.md`. Run `npm test` and `npm run typecheck`; commit "T-831: memory-lit feelings, the memory's types and config".

### Task 2: Remembering and the night's fold

**Files:** `lit/memory.ts` (`remember`, `fold`, `fade`); test `lit/memory.test.ts`.

- `remember(memory, event, push, now, cfg)`: a trace for an event whose push (before nature) moved any mood; kept when any |push| >= 2 or a trauma. Traces stay sorted by `at`; past 64 the oldest unkept goes first.
- `fade(trace, now, cfg)`: halves every 7 days (kept: 30); a trace stamped after `now` fades as if made now (never brighter than new).
- `fold(memory, now, cfg)` (the night): traces older than 7 days fold into their kind's gist (running mean, hour band counted, `every` the mean gap) and are let go, unless kept; kept traces past 24 go weakest first. Pending crossings of the same pair, 3 or more within 30 days, become a likeness (mean shape, `seen` counted); past 7, the least seen goes. `folded` stamps the night, so a fold at or before it does nothing.
- [ ] Tests: a 2-push is kept and outlives the fold, a 1-push folds into gist; gist's mean after three meals; the 65th trace drops the oldest unkept; three crossings in 30 days make one likeness, three over 40 days make none; an eighth likeness drops the least seen; folding twice the same night changes nothing; a clock gone back a day folds nothing again.
- [ ] Implement, test, typecheck, commit "T-831: memory-lit feelings, remembering and the night's fold".

### Task 3: IN ORDER, the slow reading

**Files:** `lit/inorder.ts`; test `lit/inorder.test.ts`.

`inOrder(memory, event, row, now, cfg) -> { factor, why }`, reading only traces before `event.at` and gist.
- **Streak**: the run of the latest traces of the same kind, or of kinds whose push points the opposite way (cosine <= -0.8). A good event after n bad: x(1 + 0.15n), to 1.5. A bad in a bad streak: x(1 + 0.1n), to 1.5.
- **Habit**: gist has 5 or more of this kind; this hour band holds a quarter or more of them and the gap is within 1.5 x `every`: x0.8. Out of its bands, or the gap past 2 x `every`: x1.2 (C-653's surprise).
- **Contrast**: the last trace's valence and this row's have opposite signs: x1.1.
- **Day**: `event.day?: number` (a factor C-713 may send later) multiplies, else 1.
- The product held to 0.5..1.5. `why` is the strongest part in plain words (DRAFT, code's only): "after 3 missed meals", "as usual", "out of its hours", "straight after a bad turn".
- [ ] Tests: a meal after three missed meals gives 1.45 and "after 3 missed meals"; the fourth breakfast at 8 gives 0.8; a meal at 3 a.m. gives 1.2; a win straight after a loss 1.1; nothing remembered gives exactly 1 and no why; a trace stamped after the event is not read.
- [ ] Implement, test, typecheck, commit "T-831: memory-lit feelings, IN ORDER".

### Task 4: AT ONCE, kin and PARALLAX

**Files:** `lit/atonce.ts`; test `lit/atonce.test.ts`.

`atOnce(memory, event, row, now, who, gate, nature, cfg) -> { colour, lit, crossed, noise }`.
- **Kin**: traces of the same kind, or of a kind a likeness joins to it. Light = likeness to this event (1 + shared tags / 4, +0.25 for the same hour band, needed 1 or more; halved under the gate) x fade. The 7 brightest are lit.
- **PARALLAX**: if `chance(seed, event.at, "parallax") < dial`, one trace of another kind is lit: the brightest whose push has cosine >= 0.8 with the row. `dial = 0.10 + O/100 + 0.03 x instinct sides`, x1.5 when excitement carries arousal >= 0.6 (Q6), 0 under the fear gate. The crossing `{a, b, shape, at}` goes to `pending`. A new kind with no kin still finds one this way.
- **Colour**: each lit trace adds `light x 0.2 x push`, summed per mood, capped at +-1.
- [ ] Tests: three meals colour a fourth toward their mean, never past +-1; a lit set is at most 7; the same seed and time cross the same way every run; a seed that does not cross gives no PARALLAX; a dial of O=10 with two instinct types crosses more often over 1000 events than O=-10 with none (about 0.26 against 0.00); excitement widens it; the fear gate shuts it; a likeness makes its pair kin.
- [ ] Implement kin and PARALLAX; test; commit "T-831: memory-lit feelings, AT ONCE's kin and PARALLAX".

### Task 5: AT ONCE, senses and noise

**Files:** `lit/atonce.ts`; test `lit/atonce.test.ts`.

- An event's sense tags are `music`, `picture`, `colour`; a key tag is `key:<pitch><m?>` (the caller reads it from `psyche/synesthesia.ts`; `lit/` never imports it). A sensed event lights traces carrying the same key tag, as kin, one-way.
- **Helpful**: a sense's colour that agrees in sign with the kin colour adds, inside the same +-1 cap.
- **Distracting**: a sense's colour that disagrees, or senses past half of the event's colour, is dropped and counted as noise (its size). Noise of 1 or more within an hour adds `{ engagement: -0.5 }` to the colour.
- [ ] Tests: a song in the daemon's own key steadies (agreeing colour added); a clashing one is dropped and counted; two clashing songs in an hour drag engagement 0.5; noise older than an hour no longer counts.
- [ ] Implement, test, commit "T-831: memory-lit feelings, senses helping and distracting".

### Task 6: The corpus callosum and the gate

**Files:** `lit/callosum.ts`; test `lit/callosum.test.ts`.

- `weights(who)`: both REASON 0.65 / 0.35, one each 0.5 / 0.5, both INSTINCT 0.35 / 0.65; none known 0.5 / 0.5; `tilt` (Q5's hook, default 0) adds to wR within 0.2..0.8.
- `gate(state)`: shut when arousal >= 0.6 and afraid is the largest of afraid, excitement and mad above base. Shut: wR = 0.2, PARALLAX off, kin likeness halved. `excited(state)` for Q6.
- `join(row, factor, colour, w, cfg)`: `push = wR x row x factor + wI x (row + colour)`, each mood clamped +-3. A **split** `{ axis, atOnce, inOrder }` when colour and IN ORDER's change (`row x (factor - 1)`) pull one mood opposite ways, each by 0.5 or more; the larger split wins.
- [ ] Tests: the weights for every side pair; a push never past +-3 with a 1.5 factor and a full colour; a bittersweet split kept (glad: colour -0.8, IN ORDER +0.6); no split below 0.5; the gate under fear, not under excitement.
- [ ] Implement, test, commit "T-831: memory-lit feelings, the corpus callosum".

### Task 7: `litPush`, `litRead`, `litFold`, and the proof

**Files:** `lit/index.ts`, `mind/index.ts` (adds `export * from "./lit/index.js"`); tests `server/test/mind/lit/index.test.ts`, `server/test/mind/lit-cases.json`, `lit-cases.test.ts`.

```ts
export function litPush(mind: Mind, memory: Memory, e: MindEvent & { tags?: string[]; day?: number }, now: number,
  who: LitWho, config: MindConfig, lit: LitConfig = LIT_CONFIG): { mind: Mind; memory: Memory; split: Split | null; why: string | null };
export function litRead(mind: Mind, memory: Memory, now: number, config: MindConfig): State & LitState;  // + split?, noise, lit?
export function litFold(memory: Memory, now: number, lit?: LitConfig): Memory;
```

- `litPush`: settle; read the state (for the gate); row = `e.shifts ?? PUSHES[e.kind].shifts`; if the memory is empty, hand `e` to `mindPush` **unchanged** (so the core's own path, rounding and all, is the one taken); else `mindPush(mind, { ...e, shifts: push, why: e.why ?? why }, now, config)`; then `remember` with the joined push before nature. A kind with no row and no shifts goes straight to `mindPush`.
- The memory keeps the last split while its push is felt (its strength through the core's `left`); `litRead` reports it, the hour's noise, and the kinds lit last.
- [ ] Test: every case in `cases.json` through `litPush` with `memoryNew()` gives the same State as `mindPush` to 0.01 (`lit-cases.test.ts`, first block).
- [ ] Write `lit-cases.json` (same step shape as `cases.json`, plus `memory`, `who` and `tags` per step): a meal after missed meals; a PARALLAX walk; a likeness forming over three crossings and a night; the gate shutting PARALLAX; excitement widening it; a split kept and read; senses helping and distracting.
- [ ] Implement, `npm test`, `npm run typecheck`; commit "T-831: memory-lit feelings, litPush and its shared cases".

### Task 8: The hub's lane daemons use it

**Files:** `server/src/psyche/lanemind.ts`, `server/src/api.ts` (the lane mind route, line about 4481); test `server/test/lanemind.test.ts`.

- The lane mind's setting keeps `{ mind, memory }` (a bare Mind, as kept today, still reads: memory starts empty). `laneMind` calls `litPush` with `who = { seed: hash of the lane's name, sides: TYPE_SIDE of the species' two types }` (`lean.ts` is read here, in the adapter, never in `lit/`), and tags from SOCIAL's event (`liked`, `ignored`, who did it).
- The hub folds each lane's memory at its first push after the night's wake (`memory.ts`'s `lastWake`).
- State out for the lane gains `split`, `noise` and `lit`.
- [ ] Tests: an old kept bare Mind still loads; a second "ignored" in a row feels heavier than the first; the memory survives the JSON round trip.
- [ ] Implement, test, commit "T-831: lane daemons' minds are memory-lit".

### Task 9: The Tiiny uses it

**Repository:** the-tiiny-daemons. **Files:** `tools/copy_daemons.py` (copies `src/psyche/mind/lit/*.ts` and `lit-cases.json`), `app/src/mind/core.ts`, `app/src/mind/minds.ts`; tests `app/src/mind/minds.test.ts`, a lit-cases runner beside the core's.

- `Kept` becomes v3: `{ ..., memory }`; a v2 kept reads with an empty memory.
- A chat's tags are its topic words, found by pattern (the words the chat already scores against), never by a model. `who.sides` from `app/data/daemons.json`'s types where the daemon's species is known, else none (0.5 / 0.5). `who.seed` is the daemon's number.
- The fold runs at the first chat after 4 a.m. local.
- [ ] Run `tools/copy_daemons.py`; the shared lit cases pass on the copy; a v2 mind loads; commit "C-794 / T-831: the Tiiny's minds are memory-lit" and open its PR.

### Task 10: Words and the record

- [ ] DAEMONS: bible 0.3's ONE MIND paragraph gains a line that memory-lit feelings are built (bump the version, CHANGELOG, PDF, README row); the wiki's mind page, if any, names it. The public teaser's held paragraph (*the colour of context*) may go up now, saying psychology-based, not neuroscience.
- [ ] Tickets (from a session on the tailnet): one `C-` (`app`) per Task 1-7 group under T-831, C-653 closed into IN ORDER's habit, C-713's Day row noted. A cloud session writes them into the handoff.

---

## Out of scope

The game (no memory on the cartridge), SEND and CALL HOME (memory stays where it was made), the companion's own daemon (it moves onto the core in ONE MIND part 3; it calls `litPush` there, its tags place, who and sense), the player's lean tilting weights (Q5's hook only), and a model writing a likeness's words.
