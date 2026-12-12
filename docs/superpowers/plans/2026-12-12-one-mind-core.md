# ONE MIND, part 1: the core and its shared cases -- Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build ONE MIND's core in the companion, `server/src/psyche/mind/`: pure functions from (mind, event, clock, config) to a new mind, and from (mind, clock, config) to State out. It has no caller yet. It comes with one file of shared cases that the game's C port will later run too.

**Architecture:** The Tiiny's `app/src/mind/` is the starting point. Its curve, drift and thought logic is ported, with its tests, onto the spec's wider mind. The spec adds causes, RESTLESS, trauma, healing, per-trait bending, State out (valence, arousal, blend, day) and the compact packing. Every function is pure, and the caller brings the clock (ms since the epoch). Nothing imports `machine/`, and nothing calls a model.

**Tech Stack:** TypeScript (the companion server's own `tsc` and `vitest`), Node 22.13 or later. It is also run on the phone (no `node:*`, no `fs`).

**Spec:** DAEMONS `docs/superpowers/specs/2026-12-09-one-mind-design.md` (T-831; approved and merged 2026-12-12, PR 58, with its [call]s standing).

**This is part 1 of 5.** Each later part gets its own plan once this one lands: 2. the Tiiny moves onto the core; 3. the companion's `feelings.ts`, expressions and portal move onto it; 4. the game's C port, packing and migration; 5. SEND and CALL HOME carry the mind.

## Global Constraints

- Every file in `server/src/psyche/mind/` starts with the C-290 line: `// C-290: this file runs on the phone too (C-111) ... keep it free of Node-only APIs (node:*, fs).` It also cites `T-831`.
- MIND side (C-387, C-428). Nothing in the folder imports from `server/src/machine/`. `server/test/layout.test.ts` must pass.
- The folder is named in `LAYOUT.md` in the same commit that creates it (C-292).
- Values: traits and moods are -10..10; restless is 0..10; valence and arousal are -1..1. Times are ms; compact stamps are 10-minute ticks mod 2048.
- Axis order is fixed everywhere, including packing: `glad, mad, sad, afraid, companionship, belonging, engagement, excitement`. Trait order is `O, C, E, A, N`.
- Every number in `DEFAULT_CONFIG` and `PUSHES` is DRAFT. Say so in a comment at the top of each.
- No player-facing words. `why` strings are for the code and for models, never shown in the game.
- DAEMONS is said DAY-mons. Never write the other spelling.
- `npm test` and `npm run typecheck` in `server/` are both clean before every commit. Commit messages cite T-831.

## Review Focus

1. **The clock goes backwards** (a phone's time corrected). The mind stays sound: no value is outside its range, nothing waits on a future stamp, and drift is not double-counted. This is the Tiiny's `settle` rule, carried over. Test it in Task 5.
2. **A stored mind from an older build or a damaged record** (missing fields, NaN, unknown axis). `mindNormalize` makes it sound and never throws. Test it in Task 2.
3. **A model's scored shifts are junk** (strings, NaN, 99, unknown axes). Junk is ignored and 99 is clamped to 3. Test it in Task 4.
4. **The compact stamp wraps at 14 days.** A mind packed, then unpacked 14 days plus 1 hour later, reads at base. It must not read as freshly felt. Test it in Task 9.
5. **A trauma when the trait is already at the fence of 4, or has already moved today.** Nothing moves past the fence, and only one point per trait per day. Test it in Task 5.

---

## File Structure

All of it lives in `daemons-companion/server/src/psyche/mind/`. The tests live in `server/test/mind/`.

| File | Responsibility |
|---|---|
| `types.ts` | `Trait`, `Axis`, `Nature`, `Mood`, `Mind`, `MindEvent`, `Cause`, `State`, `MindConfig`, `DEFAULT_CONFIG` |
| `curve.ts` | clamp, `mindNormalize`, the straight line to base, `track`, `valueAt`, `extremeSpans` (ported from the Tiiny's `curve.ts`) |
| `nature.ts` | `natureOf`, `baseMood`, `bend` |
| `pushes.ts` | `PUSHES`: every event kind's shifts and flags, DRAFT |
| `push.ts` | `mindNew`, `mindPush`: events in, causes, thought, trauma |
| `settle.ts` | `mindSettle`: extremes, drift along the timeline, healing, ends of thoughts, stamps put right (ported from the Tiiny's `drift.ts`) |
| `restless.ts` | `restlessAt`, `engagementDrag` |
| `read.ts` | `mindRead` gives State; `mindDay` |
| `hand.ts` | `mindSetValues`, `mindSetSpecies`: changes made by hand (Settings > Mind) |
| `pack.ts` | `mindPack`, `mindUnpack`, `fromFeelings` |
| `index.ts` | re-exports the public API only |
| `server/test/mind/cases.json` | the shared cases |
| `server/test/mind/*.test.ts` | one test file per source file, plus `cases.test.ts` |

---

### Task 1: The folder, its types and config, named in LAYOUT.md

**Files:**
- Create: `server/src/psyche/mind/types.ts`, `server/src/psyche/mind/index.ts`
- Modify: `LAYOUT.md`: add `src/psyche/mind/` under `src/psyche/` ("ONE MIND's core, T-831: a daemon's nature and mood, the same rules on every platform; MIND whole"). If the MIND table lists files one by one, add each new file to it as later tasks create them.
- Test: `server/test/mind/types.test.ts`

**Interfaces (Produces):**
```ts
type Trait = 'O'|'C'|'E'|'A'|'N';            const TRAITS: readonly Trait[]
type Axis = 'glad'|'mad'|'sad'|'afraid'|'companionship'|'belonging'|'engagement'|'excitement';  const AXES: readonly Axis[]
type Nature = Record<Trait, number>;  type Mood = Record<Axis, number>;
type Cause = { kind: string, why: string, at: number, axis: Axis, size: number };
type Thought = { axis: Axis, why: string, rounds: number, since: number };
type Mind = {
  v: 1, species: Nature, drift: Nature,                 // nature = species + drift
  m: Record<Axis, { v: number, at: number }>,
  thought: Thought | null,
  extreme: { axis: Axis, sign: 1|-1, from: number, to: number }[],
  drifted: Partial<Record<Trait, number>>,              // when each trait last moved (drift, trauma or healing)
  together: number,                                      // last time anything was done together (RESTLESS)
  causes: Cause[],                                       // at most cfg.causesKept
  seen: number,
};
type MindEvent = { kind: string, at: number, shifts?: Partial<Mood>, why?: string,
  together?: boolean, trauma?: boolean, resolved?: boolean, novel?: boolean };
type State = { nature: Nature, species: Nature, mood: Mood, base: Mood, restless: number,
  strongest: Cause|null, causes: Cause[], thought: { axis: Axis, why: string }|null,
  valence: number, arousal: number, blend: 'homesick'|'in awe'|'hurt'|null };
type MindConfig = { returnHours, eventMost, ruminate, maxRounds, thoughtAt, thoughtEndWithin,
  drift, driftAt, driftHours, driftDays, driftEvery, driftMost, healDays,
  restlessAfterH, restlessPerH, restlessDragAt, restlessDragPerH, causesKept, blendAt }   // all number | boolean
```
`DEFAULT_CONFIG` = `{ returnHours: 4, eventMost: 3, ruminate: true, maxRounds: 3, thoughtAt: 6, thoughtEndWithin: 2, drift: true, driftAt: 8, driftHours: 6, driftDays: 3, driftEvery: 1, driftMost: 4, healDays: 14, restlessAfterH: 2, restlessPerH: 1.2, restlessDragAt: 6, restlessDragPerH: 1, causesKept: 3, blendAt: 4 }`.

- [ ] **Step 1: Write `types.test.ts`.** `AXES` and `TRAITS` equal the orders in Global Constraints. `DEFAULT_CONFIG` equals the object above.
- [ ] **Step 2: Run it.** `cd server && npx vitest run test/mind/types.test.ts`. Expected: FAIL (the module is missing).
- [ ] **Step 3: Write `types.ts` and `index.ts`, and update `LAYOUT.md`.**
- [ ] **Step 4: Run it, then `npx vitest run test/layout.test.ts` and `npm run typecheck`.** Expected: all PASS.
- [ ] **Step 5: Commit.** `T-831: ONE MIND's core, its types and config (psyche/mind/, named in LAYOUT.md)`

### Task 2: The curve, ported from the Tiiny

**Files:**
- Create: `server/src/psyche/mind/curve.ts`
- Test: `server/test/mind/curve.test.ts`

**Interfaces:**
- Consumes: Task 1's types.
- Produces: `clamp(n: unknown, fallback?, lo?, hi?): number`; `mindNormalize(mind: unknown, now: number, base: Mood): Mind`; `track(mind, axis, base: Mood, T: number): Seg[]`; `valueAt(mind, axis, base: Mood, now, T): number`; `extremeSpans(segs, sign, extreme, lo, hi): [number, number][]`; `HOUR`, `DAY`.

These are the Tiiny's `curve.ts` functions, with one change. The base mood is passed in, because it comes from the nature (Task 3) and is not stored. `mindNormalize` also fills `species`, `drift` (each drift within ±`driftMost` of 0), `together` (default `now`) and `causes` (only well-formed entries, at most 10). Bad input never throws.

- [ ] **Step 1: Port the Tiiny's curve cases.** Take the cases from the Tiiny's `mood.test.ts` that test only the curve (straight line to base over 4 h, a thought holds its axis, a value before its stamp is the stored value). Then add these:
  - `mindNormalize({}, 1000, zeroMood)` returns a mind with every axis at 0, stamped 1000, with `causes: []` and `together: 1000`.
  - `mindNormalize({ m: { glad: { v: NaN, at: 'x' } }, drift: { O: 99 } }, 5, zeroMood)` gives `m.glad = { v: 0, at: 5 }` and `drift.O = 4`.
  - `mindNormalize(null, 0, zeroMood)` does not throw.
- [ ] **Step 2: Run it.** Expected: FAIL.
- [ ] **Step 3: Write `curve.ts`.** Port the code from `the-tiiny-daemons/app/src/mind/curve.ts`, keeping its comments and adding `// T-831: ported from the Tiiny (C-794)`.
- [ ] **Step 4: Run it.** Expected: PASS.
- [ ] **Step 5: Commit.** `T-831: the curve, the straight line back to base (from the Tiiny's)`

### Task 3: Nature, base mood and bending

**Files:**
- Create: `server/src/psyche/mind/nature.ts`
- Test: `server/test/mind/nature.test.ts`

**Interfaces (Produces):** `natureOf(mind): Nature` (species + drift, clamped); `baseMood(n: Nature, bond = 0): Mood`; `bend(shifts: Partial<Mood>, n: Nature, novel: boolean, eventMost: number): Partial<Mood>`.

Rules from the spec:
- **`baseMood`.** glad = r(-N/3), afraid = r(N/3), companionship = r(A/3), engagement = r(O/3), excitement = r(E/3). The other moods are 0, except belonging = r(bond / 2). `bond` (0..10) is the platform's friendship, which stays its own bond and only raises belonging's resting value (the user's decision, 2026-12-12, in the adapters thread). The game's adapter passes friendship / 25.5 [plan call, DRAFT]. `r` rounds half away from zero, as `tools/copy_daemons.py`'s `round_half_away` does. `Mind` gains `bond: number` (default 0), which `mindNormalize` fills and `mindSetBond(mind, bond, now, cfg)` in Task 8 changes, fading to the new base as `mindSetSpecies` does.
- **`bend`.** First clamp each shift to ±eventMost. Then multiply it:
  - unpleasant shifts (mad, sad or afraid going up; any other mood going down) by 1 + N/20;
  - companionship, either way, by 1 + E/40;
  - mad going up by 1 - A/40;
  - engagement going up, only when `novel`, by 1 + O/40.
  
  The factors multiply together. Junk (NaN, a non-number, an unknown axis) is dropped. A shift of exactly 0 is dropped.

- [ ] **Step 1: Write the tests.**
  - `baseMood({...zero}, 10).belonging` is `5`.
  - `baseMood({O:6,C:0,E:-3,A:4,N:5})` deep-equals `{glad:-2, mad:0, sad:0, afraid:2, companionship:1, belonging:0, engagement:2, excitement:-1}`.
  - `bend({sad: 2}, {...zero, N: 10}, false, 3).sad` is `3`.
  - `bend({mad: 2}, {...zero, N: 10, A: 10}, false, 3).mad` is `2 * 1.5 * 0.75`.
  - `bend({glad: 2}, {...zero, N: 10}, false, 3).glad` is `2` (pleasant, so it is not bent).
  - `bend({glad: -2}, {...zero, N: -10}, false, 3).glad` is `-1`.
  - `bend({engagement: 2}, {...zero, O: 10}, false, 3).engagement` is `2`; with `novel: true` it is `2.5`.
  - `bend({sad: 99, nope: 1, glad: NaN, mad: '3'} as any, zero, false, 3)` deep-equals `{sad: 3}`.
- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Write `nature.ts`.**
- [ ] **Step 4: Run them.** Expected: PASS.
- [ ] **Step 5: Commit.** `T-831: a daemon's nature, its base mood, and how it bends a push`

### Task 4: PUSHES, and events in

**Files:**
- Create: `server/src/psyche/mind/pushes.ts`, `server/src/psyche/mind/push.ts`
- Test: `server/test/mind/push.test.ts`

**Interfaces:**
- Consumes: `bend`, `natureOf`, `baseMood` (Task 3), `valueAt`, `mindNormalize` (Task 2), `mindSettle` (Task 5). Until Task 5 lands, call a stub that only normalizes.
- Produces:
  - `PUSHES: Record<string, { shifts: Partial<Mood>, together?: boolean, trauma?: boolean }>`
  - `mindNew(species: Nature, now: number): Mind`
  - `mindPush(mind: Mind, e: MindEvent, now: number, cfg: MindConfig): Mind`

**PUSHES** takes every game constant in `pokefirered-daemons/include/daemons_feelings.h` (FEEL_*), and every row of `sItemFeelings` in `src/daemons_feelings.c`, keyed by lower-case kind (`won`, `lost`, `faint`, `faint-hard`, `level`, `hof`, `item:<ITEM_CONST>`, ...).
- Rescale each value by a tenth. CALM becomes afraid with the sign flipped: `FEEL_LOST_CALM -10` becomes `afraid: 1`.
- Add the companion's `PUSHES` from `psyche/feelings.ts`, rescaled the same way. `step` and `walk` (glad 15) become glad 1.5. `sleep` (calm 20) becomes afraid -2.
- Add `chat: { shifts: {} }`. Its shifts always come with the event.
- `together: true` goes on feed, water, train, step, walk, routine, met, sleep, woke, chat, and the game's walk, won and played.
- `trauma: true` goes on `released`, `remnant-unveiled`, `traded`, `whiteout-fainted` and `abandoned`. For `whiteout-fainted`, use FEEL_LOST and FEEL_FAINT together. For `abandoned`, use sad 3 and belonging -3.
- **Belonging is new** [plan call, DRAFT]. Care pushes it: feed, water and sleep +0.5; missed-meal -1; alone-at-night -1.

**`mindPush`**, in order:
1. Settle to `now`.
2. Take `shifts` from the event, or else from `PUSHES[kind]`. An unknown kind with no shifts changes nothing except `together`.
3. `bend` them by the current nature.
4. If `e.at < now`, the event is late. Scale every shift by `max(0, 1 - (now - e.at) / T)`.
5. Apply each shift to `valueAt(now)`, clamp, and re-stamp `{v, at: now}`.
6. Thought (the Tiiny's rules). A shift that leaves its mood at least `thoughtAt` from base, pushed further out, with a non-empty `why`, starts a thought of `round((N + 10) / 20 * maxRounds)` rounds. A stronger one replaces it. `resolved`, or comfort that brings the mood within `thoughtEndWithin` of base or past it, ends it.
7. Causes. Each applied shift with |d| ≥ 1 is offered as `{kind, why: why ?? '', at: e.at, axis, size: d}`. Keep the `causesKept` with the largest `|size| * left(now)`, where `left = max(0, 1 - (now - at) / T)`.
8. If `together` (from the event or from PUSHES), set `mind.together = max(mind.together, e.at)`.
9. Trauma is applied in Task 5's `applyTrauma`. Call it last when `trauma` is true and the event is not `chat`.

`mindNew` returns the normalized mind: species as given, drift 0, every mood at its base stamped `now`, `together = now`.

- [ ] **Step 1: Write the tests.**
  - The PUSHES spot checks: `PUSHES.hof.shifts` deep-equals `{glad: 1.5, afraid: -1}`; `PUSHES.lost.shifts.afraid === 1`; `PUSHES.released.trauma === true`; `PUSHES.chat.shifts` deep-equals `{}`.
  - Push `{kind: 'won', at: 0}` at 0 onto a zero mind: glad is 0.8. At 2 h, `valueAt` glad is 0.4.
  - Junk `shifts: {sad: 99}` from a `chat` event gives sad 3.
  - A late event: `{kind: 'chat', shifts: {sad: 2}, at: 0}` pushed at 2 h moves sad by 1.
  - Two pushes of sad 3 with `why: 'left'` on N = 10 reach sad 9 (or more) and start a thought of 3 rounds. A third push with `resolved: true` ends it.
  - Five events of different sizes leave exactly 3 causes, the largest now first.
  - `{kind: 'feed'}` sets `together`. `{kind: 'nope'}` changes no mood.
- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Write `pushes.ts` (with a `// DRAFT, T-831: every number` header) and `push.ts`.**
- [ ] **Step 4: Run them.** Expected: PASS.
- [ ] **Step 5: Commit.** `T-831: events in -- one PUSHES table for every platform, causes and the thought`

### Task 5: Settle, drift, trauma and healing

**Files:**
- Create: `server/src/psyche/mind/settle.ts`
- Test: `server/test/mind/settle.test.ts` (port the Tiiny's `drift.test.ts` first, then add the cases below)

**Interfaces (Produces):** `mindSettle(mind: Mind, now: number, cfg: MindConfig): Mind`; `applyTrauma(mind: Mind, shifts: Partial<Mood>, at: number, cfg: MindConfig): Mind`; `DRIFT` (the spec's table, as the Tiiny has it).

- **Drift** is the Tiiny's `settle` and `driftAlong`. A trait moves by changing `mind.drift[t]`, never `species`. The fence is |drift| ≤ `driftMost`. The base passed to the curve is `baseMood(natureOf(mind))`, worked out again after each point of drift.
- **Trauma.** Find the axis with the largest |shift| and the sign of that shift. Move every trait in that `DRIFT` row by one point at `at`, and record `drifted[t] = at`. Skip a trait that moved less than `driftEvery` days before, or that would pass the fence.
- **Healing.** In settle, a trait with drift ≠ 0 whose `drifted[t]` is at least `healDays` days before `now` moves one point toward 0, with `drifted[t] = drifted[t] + healDays` days. Repeat while that holds.

- [ ] **Step 1: Write the tests.** Port the Tiiny's `drift.test.ts`. Then add:
  - `applyTrauma` with `{afraid: 3}` moves N +1 and E -1.
  - On a trait already at drift 4, `applyTrauma` leaves it at 4.
  - Two traumas 1 h apart move N once.
  - A drift of N +2 made at time 0 has healed to +1 after settling at 14 days, and to 0 at 28 days.
  - Clock backwards: settle at 10 h, then at 5 h. Every value is in range, no stamp is after 5 h, and `drift` is the same as after the first settle.
- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Write `settle.ts` (ported, with comments kept), and replace Task 4's stub.**
- [ ] **Step 4: Run all of `test/mind/`.** Expected: PASS.
- [ ] **Step 5: Commit.** `T-831: settle -- drift from long moods, a trauma's point at once, and healing after 14 days`

### Task 6: RESTLESS

**Files:**
- Create: `server/src/psyche/mind/restless.ts`
- Modify: `curve.ts`: `valueAt` for `engagement` subtracts `engagementDrag`, then clamps
- Test: `server/test/mind/restless.test.ts`

**Interfaces (Produces):** `restlessAt(mind, now, cfg): number`; `engagementDrag(mind, now, cfg): number`.

- `restlessAt = clamp((h - restlessAfterH) * restlessPerH * (1 + E/40 - C/40), 0, 0, 10)`, where `h` is the hours since `mind.together` and E and C come from `natureOf(mind)`.
- `engagementDrag` = `restlessDragPerH` times the hours since restless first reached `restlessDragAt`. That moment is solved from the same line. The drag is 0 before it.

- [ ] **Step 1: Write the tests.** With a zero nature and together at 0:
  - restless is 0 at 2 h, 1.2 at 3 h, and 10 at 12 h.
  - With E 10 and C -10, it is 1.8 at 3 h.
  - At 9 h, restless is 8.4. It crossed 6 at 7 h, so the drag is 2, and a zero-base engagement reads -2.
  - A `feed` event at 9 h sets restless to 0 and the drag to 0.
- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Write `restless.ts` and the `valueAt` change.**
- [ ] **Step 4: Run all of `test/mind/`.** Expected: PASS.
- [ ] **Step 5: Commit.** `T-831: RESTLESS, the drive, and the engagement it drags down`

### Task 7: State out

**Files:**
- Create: `server/src/psyche/mind/read.ts`
- Test: `server/test/mind/read.test.ts`

**Interfaces (Produces):** `mindRead(mind, now, cfg): State`; `mindDay(mind, from, to, cfg): { from, to, moods: [Mood, number][], causes: Cause[] }`.

**Plan calls, each DRAFT** (the spec names the inputs but not the formula):
- **What a reader sees is a blend** (the user's decision, 2026-12-12): each mood is read as `0.5 * raw + 0.5 * (raw - base)` before valence, arousal and restless go in. Call that `seen(x)`.
- `valence = clamp((seen(glad) + seen(companionship) + seen(belonging) - seen(sad) - seen(mad) - seen(afraid)) / 30, 0, -1, 1)`
- `arousal = clamp((seen(excitement) + seen(afraid) + seen(mad) + (2 * restless - 10)) / 30, 0, -1, 1)`
- `blend` reads each mood as a deviation from its base, `d(x)`, and returns the first match:
  - `hurt` when d(mad) ≥ blendAt and d(sad) ≥ blendAt;
  - `homesick` when d(sad) ≥ blendAt and d(companionship) ≤ -blendAt;
  - `in awe` when d(afraid) ≥ blendAt and d(engagement) ≥ blendAt;
  - otherwise `null`.
- `strongest` is `causes[0]` after re-sorting by strength now, dropping any whose strength now is 0.
- `mindDay` samples the curve every hour from `max(from, earliest stamp)` to `to`. Its causes are those with `at` in [from, to]. It is the minimal form, and the social feed's plan extends it.

- [ ] **Step 1: Write the tests.**
  - A zero mind reads valence 0, and arousal (0 + 0 + 0 - 10) / 30.
  - Glad 10 on a zero base gives valence 1/3. On a base of glad 4, glad 10 gives seen 8, so valence 8/30.
  - sad +5 and mad +5 give `hurt`.
  - sad +5 and companionship -5 give `homesick`.
  - `mindRead` never returns a value out of range for a mind made of random pushes. Use 200 seeded random events with a small LCG in the test, not `Math.random`.
  - `mindDay` over 3 h returns 4 samples.
- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Write `read.ts`.**
- [ ] **Step 4: Run them.** Expected: PASS.
- [ ] **Step 5: Commit.** `T-831: State out -- valence, arousal and the one feeling several make`

### Task 8: By hand (Settings > Mind)

**Files:**
- Create: `server/src/psyche/mind/hand.ts`
- Test: `server/test/mind/hand.test.ts`

**Interfaces (Produces):**
- `mindSetValues(mind, change: { p?: Partial<Nature>, m?: Partial<Mood> }, now, cfg): Mind`. This is the Tiiny's `setValues`. A trait set by hand writes `drift[t] = value - species[t]`, with no fence: the hand is above the fence.
- `mindSetBond(mind, bond: number, now, cfg): Mind`: belonging's base moves, and the mood fades to it from where it stands.
- `mindSetSpecies(mind, species: Nature, now, cfg): Mind`. This is the Tiiny's `rebase`. Drift is kept within the fence, and moods fade to the new base from where they stand.

- [ ] **Step 1: Port the Tiiny's `setValues` and `rebase` cases from `mood.test.ts` and `minds.test.ts` onto the new names.**
- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Write `hand.ts`.**
- [ ] **Step 4: Run them.** Expected: PASS.
- [ ] **Step 5: Commit.** `T-831: changes by hand, for Settings > Mind`

### Task 9: The compact mind

**Files:**
- Create: `server/src/psyche/mind/pack.ts`
- Test: `server/test/mind/pack.test.ts`

**Interfaces (Produces):**
```ts
type Packed = { contest: number[] /* 6 bytes: cool, beauty, cute, smart, tough, sheen */,
                filler: number /* u16; bit 0 is the game's own */, ribbons: number /* 15 bits */ };
mindPack(mind, now, cfg, keep: { beautyTop: 0|1, fillerBit0: 0|1 }): Packed
mindUnpack(p: Packed, species: Nature, nowTick: number, now: number, cfg): Mind
fromFeelings(f: { glad: number, mad: number, sad: number, calm: number }): Partial<Mood>
```

**The layout** (the spec's "Full and compact"; use BigInt):
- **contest.** The 47 usable bits are the 48 bits of the six bytes read little-endian, skipping bit 15 (beauty's top bit, which is kept as given). Bits 0-35 hold `Σ (round(v_i) + 10) * 21^i` over the axis order. Bits 36-46 hold the stamp, `floor(now / 600000) mod 2048`.
- **filler.** Bit 0 is kept. Bits 1-15 hold the first 15 bits of the extra word.
- **ribbons.** The last 15 bits of the extra word.
- **The extra word (30 bits).**
  - bits 0-15: drift, `Σ (drift_t + 4) * 9^t` over the trait order;
  - bits 16-18: the thought's axis index;
  - bits 19-20: rounds left, 0 to 3 (0 means no thought);
  - bits 21-26: ticks since `together` at the stamp, capped at 63;
  - bit 27: the format bit, 1 meaning "ONE MIND's";
  - bits 28-29: 0.
- **Unpack.** A stamp `age = (nowTick - stamp) mod 2048` ticks old. If age × 10 min is at least `returnHours`, every mood is at its base [plan call: the wrap caveat accepted by the spec]. Otherwise the moods come back stamped `now - age * 600000`. The format bit 0 means a pre-ONE-MIND daemon: read its contest bytes with `fromFeelings`, drift 0, no thought. A thought comes back with `why: ''`.
- **`fromFeelings`.** glad, mad and sad are divided by 10; afraid = -calm / 10; each is rounded half away from zero.

- [ ] **Step 1: Write the tests.**
  - A round trip of a mind with every mood set, a drift of (4, -4, 0, 2, -1) and a thought keeps every whole value.
  - `beautyTop` 1 survives the round trip.
  - Filler bit 0 survives the round trip.
  - Unpacking at the stamp's tick + 2048 + 6 (14 days and an hour later) reads at base.
  - `fromFeelings({glad: 55, mad: 0, sad: 15, calm: -100})` deep-equals `{glad: 6, mad: 0, sad: 2, afraid: 10}`.
  - Every packed value fits: contest bytes ≤ 255, filler < 65536, ribbons < 32768.
- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Write `pack.ts`.**
- [ ] **Step 4: Run them.** Expected: PASS.
- [ ] **Step 5: Commit.** `T-831: the compact mind -- 47 bits in the contest bytes, 30 beside them`

### Task 10: The shared cases

**Files:**
- Create: `server/test/mind/cases.json`, `server/test/mind/cases.test.ts`
- Modify: `server/src/psyche/mind/index.ts`, so it exports the whole public API: `mindNew`, `mindPush`, `mindSettle`, `mindRead`, `mindDay`, `mindSetValues`, `mindSetSpecies`, `mindSetBond`, `mindPack`, `mindUnpack`, `fromFeelings`, `PUSHES`, `DEFAULT_CONFIG`, the types.

**The format:**
```json
{ "version": 1, "cases": [ { "name": "...", "species": {"O":0,...}, "config": {...partial},
  "steps": [ { "at": 0, "event": { "kind": "won" } }, { "at": 7200000, "expect": { "mood.glad": 0.4, "restless": 0 } } ] } ] }
```
`expect` keys are dotted paths into `mindRead`'s State. Numbers are compared to within 0.01. The game's C port will read the same file in part 4. Keep the events and expectations within what the compact profile holds, or mark a case `"full": true`.

- [ ] **Step 1: Write at least 12 cases**, one for each of:
  - a fade;
  - a late event;
  - personality bending;
  - a thought started and resolved;
  - drift after 6 h at 9;
  - a trauma;
  - healing;
  - restless and the drag;
  - valence and arousal;
  - each blend;
  - the clock going back;
  - a pack and unpack round trip.
- [ ] **Step 2: Write `cases.test.ts`.** It loads the JSON, runs each case through `index.ts` only, and reports the case name on a failure.
- [ ] **Step 3: Run the whole server suite and the typecheck.** `cd server && npm test && npm run typecheck`. Expected: all PASS, layout included.
- [ ] **Step 4: Commit.** `T-831: ONE MIND's shared cases, the file every port must pass`
- [ ] **Step 5: Push the branch and open a PR in daemons-companion.** The PR names this plan and the spec, says there is no caller yet, and lists the plan calls (the valence and arousal formulas, the blend thresholds, belonging's care pushes, `mindDay`'s minimal form) for the user to check.
