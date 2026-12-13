# ONE MIND, part 3: the companion on the core -- Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** The companion (the hub, and a phone hosting alone) feels by ONE MIND's core instead of `psyche/feelings.ts`. Its daemon's expressions, the MIND portal and the words a model is given all read the core's `State`. Every other reader keeps working.

**Architecture:** The companion keeps its log, and the core is fed from it (spec, "Approaches", 3). A new MIND file, `psyche/mindfeed.ts` (not `mindlog`: `machine/mindlog.ts` is THE MIND's traces), turns the log and the clock's events into core events. It replays them through `mindPush`, from a mind born at the species' nature at the start of a window, and reads `State` at now. Nothing new is stored, so a phone hosting alone and the hub work it out the same way, as they do today. The old five-number `Feelings` is kept for one release as a *bridge*, worked out from `State`, so the many readers that only want "the strongest feeling" (voices, the easel, intuition, sleep sounds, care) change in one place. Expressions, the portal and `self.ts`'s words move to `State` itself.

**Tech Stack:** TypeScript (the companion server's `tsc` and `vitest`), the Expo app for the portal screen, and Python for the export in DAEMONS.

**Spec:** DAEMONS `docs/superpowers/specs/2026-12-09-one-mind-design.md` (T-831; merged 2026-12-12, PR 58). Part 1 is the core (companion PR 54), and part 2 is the Tiiny (the-tiiny-daemons PR 1). Both are merged.

**This is part 3 of 5.** Then: 4. the game's C port, packing and migration; 5. SEND and CALL HOME carry the mind.

## Two calls the user made (2026-12-13, on cards)

1. **Where the companion's mind lives.** DECIDED by the user, 2026-12-13: replay the last 14 days.
   - Chosen: replay the log through the core on each read, over the last 14 days. It stores nothing, as today, and a phone alone and the hub always agree.
   - The other way: a stored mind record per daemon, pushed as things are logged. Drift would outlive the window, but a phone and the hub could disagree until part 5.
   - With 14 days, drift from long moods and its 14-day healing both fit inside the window.
2. **Which nature a species has.** DECIDED by the user, 2026-12-13: the second-pass table.
   - Chosen: the second-pass OCEAN table (399 unique; the table APPROVED by the user, 2026-12-13) exported into `species.json` as `nature`.
   - The other way: the Tiiny's type-only rule, `tools/copy_daemons.py` `TYPE_TRAITS`.
   - Either way the Tiiny then reads the same `nature`, in a follow-up.

## Global Constraints

- **MIND side** (C-387, C-428). `psyche/mindfeed.ts` imports only the core, `damagotchi/life.ts`'s types and the clock-event functions. It imports nothing from `machine/` and calls no model. `server/test/layout.test.ts` passes.
- **LAYOUT.md stays true** (C-292). Each new file is named on its side in the same commit.
- **Phone-safe.** Every file the app reaches starts with the C-290 line and uses no `node:*`.
- **The core is used, never changed here.** A rule the companion seems to need goes back to the spec as a question.
- **What a face shows** (the user, 2026-12-12) is `seen = mood - base/2`: expressions, the room's weather, the bridge and valence and arousal all read it.
- **Never named on a screen** (feelings.ts, C-119). A feeling shows; the words are for a model. New words are DRAFT, in comments that say so.
- **The bridge's scale is the old one.** Values are 0..100, and calm is -100..100. `seen × 10`, clamped, makes one point of mood equal ten of the old.
- **No personal data.** This repository is public. DAEMONS is said DAY-mons.
- **Tests before every commit.** `npm test` and `npm run typecheck` in `server/` are clean, except the 14 test files known to fail on untouched `main` here (`expo/tsconfig.base` not found, chat and net tests). Name them in the PR. Commit messages cite T-831.

## Review Focus

1. **A daemon with no log at all**, or only events older than the window. It reads at its species' nature, every mood at rest, and nothing throws. Tested in Task 2.
2. **A log with tens of thousands of rows** (four weeks of a busy hub). The replay over 14 days stays under 50 ms on the hub's one core, and `readingOf`'s cache means one replay per answer. Tested in Task 2 with 20,000 rows.
3. **Events logged out of order, or with a future `at`** (a phone's clock wrong before SYNC). The replay sorts by time and drops anything later than now. Tested in Task 2.
4. **A species missing from `species.json`, or with no `nature`** (an old data file). It reads at a nature of all zeros and says so in one log line, never a crash. Tested in Task 2.
5. **The bridge says the same thing the faces say.** For any `State`, the expression chosen from `State` and the strongest feeling in the bridge name the same feeling. Tested in Task 4.

---

## File Structure

| File | After this plan |
|---|---|
| DAEMONS `docs/ocean.csv` | New: the second-pass table, id and O C E A N only (approved by the user, 2026-12-13). |
| DAEMONS `tools/companion_export.py` | Writes `nature` into each species. `--check` fails when it is stale. |
| companion `server/data/species.json` | Gains `nature: {O, C, E, A, N}` (by the export). |
| `server/src/psyche/mindfeed.ts` | New (MIND): log to events, replay, State; the clock's events move here. |
| `server/src/psyche/feelings.ts` | Becomes the bridge only: `Feelings`, `feelingsOf(State)`. `feelings()` and the old PUSHES go. |
| `server/src/core.ts` | `daemonState()` is new; `daemonFeelings()` reads the bridge. |
| `server/src/damagotchi/expressions.ts` | Reads `State`. |
| `server/src/damagotchi/mind.ts`, `app/damagotchi/Mind.tsx` | The portal reads `State`: eight moods and RESTLESS. |
| `server/src/damagotchi/self.ts` | `feelingsSaid(State)`. |
| `server/src/damagotchi/spirits.ts` | Imports the clock's events from `mindfeed.ts`. |

---

### Task 1: Every species has a nature

**Files:**
- Create: DAEMONS `docs/ocean.csv`
- Modify: DAEMONS `tools/companion_export.py`, and its test if it has one
- Modify (by the tool): companion `server/data/species.json`
- Test: companion `server/test/species-nature.test.ts` (new)

**Interfaces:**
- Produces: `species[id].nature: { O, C, E, A, N }`, each an integer -10..10, for every species with `said`. Species with no `said` (placeholders) get none.

- [ ] **Step 1:** Copy `/mnt/project-files/mind/ocean-second-pass.csv`'s `id, O, C, E, A, N` columns into DAEMONS `docs/ocean.csv`. Head it with a `# T-821, T-831: second pass, approved by the user 2026-12-13` comment line, which the reader skips.
- [ ] **Step 2: Write the failing test.** In the companion, every species with `said` has `nature` with five integers in -10..10, and species 1's is `{ O: 6, C: 0, E: 0, A: 3, N: 2 }`.
- [ ] **Step 3: Run it.** `npx vitest run test/species-nature.test.ts`. Expected: FAIL, `nature` is undefined.
- [ ] **Step 4: Teach `companion_export.py` to read `docs/ocean.csv`** and write `nature`. A species missing from the table gets none, and the tool names it.
- [ ] **Step 5: Run it.** `python3 tools/companion_export.py --write`, then `--check`. Expected: `--check` is clean, and the test passes.
- [ ] **Step 6: Commit** in both repositories.

### Task 2: The log, replayed through the core

**Files:**
- Create: `server/src/psyche/mindfeed.ts`
- Modify: `server/src/damagotchi/spirits.ts` (the import only), `LAYOUT.md`
- Test: `server/test/mind/mindfeed.test.ts`

**Interfaces:**
- Consumes: the core (`mindNew`, `mindPush`, `mindRead`, `DEFAULT_CONFIG`, `PUSHES`); `Interaction` from `damagotchi/life.ts`.
- Produces:
  - `WINDOW_DAYS = 14`.
  - `clockDerived(events, now)`, `wokenOf(events)`, `derived(events, now)`: moved from `feelings.ts` unchanged, with their tests.
  - `eventsOf(log: Interaction[], now: Date): MindEvent[]`. This is the log plus the clock's events, sorted by `at`. It keeps only kinds that `PUSHES` names and only times within `[now - WINDOW_DAYS, now]`. `at` is in ms.
  - `mindOf(nature: Nature | null, log: Interaction[], now: Date, cfg = DEFAULT_CONFIG): Mind`. It is born at `now - WINDOW_DAYS` and pushed with each event at its own `at`. A null nature is all zeros.
  - `stateOf(nature, log, now, cfg?): State` is `mindRead(mindOf(...), now, cfg)`.

- [ ] **Step 1: Write the failing tests** in `mindfeed.test.ts`:
  - `no log reads at its nature`: `stateOf({O:0,C:0,E:0,A:0,N:6}, [], now)` has `mood` equal to `base`, `base.afraid === 2`, and `restless === 0`.
  - `a meal an hour ago is felt`: `[{ kind: 'feed', at: now - 1h }]` gives `mood.glad` greater than `base.glad`, and `strongest.kind === 'feed'`.
  - `the clock's own events are fed in`: a log whose first row is two days back, with no meal since, has a `missed-meal` cause.
  - `out of order and from the future`: rows given newest first and one at `now + 1h` read the same as the sorted rows without the future one.
  - `left alone builds RESTLESS`: the last `feed` 8 h ago gives `restless > 6`; a `walk` 10 minutes ago gives 0.
  - `older than the window is gone`: a `feed` 15 days ago reads as no log.
  - `a busy hub`: 20,000 rows over 28 days replay in under 50 ms (`performance.now()`).
  - `no nature`: `stateOf(null, [], now).nature` is all zeros.
  - The moved tests of `clockDerived` and `wokenOf`, unchanged.
- [ ] **Step 2: Run them.** `npx vitest run test/mind/mindfeed.test.ts`. Expected: FAIL, no module.
- [ ] **Step 3: Write `mindfeed.ts`, and point `spirits.ts` at it.** Name the file on the MIND side in `LAYOUT.md`.
- [ ] **Step 4: Run them.** Expected: PASS. `test/layout.test.ts` passes.
- [ ] **Step 5: Commit.**

### Task 3: The core in `core.ts`, and the bridge

**Files:**
- Modify: `server/src/psyche/feelings.ts`, `server/src/core.ts`, `server/src/damagotchi/care.ts` (types only)
- Test: `server/test/feelings.test.ts` (rewritten as the bridge's)

**Interfaces:**
- Consumes: Task 2's `stateOf`; Task 1's `nature`.
- Produces:
  - `core.daemonState(store, now = new Date(), who: number | null = null): State`. It reads the log since `now - 14 days` for `who`, and caches through `readingOf` as `daemonFeelings` does.
  - `feelingsOf(s: State): Feelings`, with `Feelings` keeping today's shape. Here `seen(a) = s.mood[a] - s.base[a] / 2` and `c(x) = clamp(round(x * 100) / 10, 0, 100)`:
    - `glad: c(seen.glad)`, `mad: c(seen.mad)`, `sad: c(seen.sad)`;
    - `calm: clamp(-seen.afraid * 10, -100, 100)`;
    - `restless: s.restless * 10`;
    - `strongest`: `s.strongest` as `{ kind, at: ISO, axis, now: size × left × 10 }`. Its `axis` maps afraid to `calm` (with `now` negated), and the four new moods to the one of glad, sad or calm they lean on: companionship and belonging to glad (low ends to sad), engagement and excitement to glad (low ends to sad).
  - `core.daemonFeelings` returns `withCare(feelingsOf(daemonState(...)), care)`, so care's hunger and thirst still show as SAD until care pushes are events (C-789, a later ticket).

- [ ] **Step 1: Write the failing tests:**
  - `feelingsOf(a State at rest)` is all zeros, with `strongest` null.
  - Afraid 6 above a base of 0 gives `calm === -60`.
  - A daemon whose base glad is -3 (N 9), and whose mood is at rest, gives `glad === 0` and `sad === 0`. Half its base shows, so `seen.glad` is -1.5 and is clamped to 0.
  - `core.daemonFeelings` on a store with one `feed` an hour ago has `glad > 0`, and `strongest.kind === 'feed'`.
- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Write the bridge and `daemonState`.** Delete `feelings()`, `PUSHES` and `HALF_LIFE_MS` from `feelings.ts`, and fix every import `tsc` names.
- [ ] **Step 4: Run them.** Then `npm test` and `npm run typecheck`. Expected: only the 14 known failures.
- [ ] **Step 5: Commit.**

### Task 4: Expressions read State

**Files:**
- Modify: `server/src/damagotchi/expressions.ts`, `server/src/core.ts` (its call)
- Test: `server/test/expressions.test.ts`

**Interfaces:**
- Produces: `expressionFor(life, s: State | null, face?)`, with the same output.
  - `SHOWS` becomes `[["glad", "glad", 2.5], ["mad", "mad", 2.5], ["sad", "sad", 2.5], ["afraid", "afraid", 2.5], ["restless", "restless", 4.5]]`, read on `seen` (and `restless` as it is). These are today's thresholds over ten.
  - The furthest past its threshold wins, as today.
  - No new expression is drawn: the four new moods show through the bridge's mapping, as Task 3 has it, until art for them is asked for.

- [ ] **Step 1: Write the failing tests.** Keep today's expectations, rebuilt from minds through `mindRead`, and add the Review Focus test: for 200 random States, the expression's name and the bridge's strongest feeling are the same, or both are "awake" and below every threshold.
- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Change `expressionFor` and its one caller.**
- [ ] **Step 4: Run them.** Expected: PASS.
- [ ] **Step 5: Commit.**

### Task 5: The MIND portal and the words read State

**Files:**
- Modify: `server/src/damagotchi/mind.ts`, `server/src/damagotchi/self.ts`, `server/src/api.ts` (the calls), `app/damagotchi/Mind.tsx`
- Test: `server/test/mind.test.ts`, `server/test/self.test.ts`

**Interfaces:**
- Produces:
  - `FeltName` gains `COMPANIONSHIP`, `BELONGING`, `ENGAGEMENT` and `EXCITEMENT`. `FELT` gives each a colour and a weather (DRAFT): companionship `#d98bb0`, "a lamp left on"; belonging `#c49a6c`, "smoke from the chimney"; engagement `#4fa3c7`, "clear light at the desk"; excitement `#f0d04a`, "bright gusts". AFRAID and CALM stay, as afraid's two ends.
  - `mindNow(s: State): MindNow`: one entry per mood, by `|seen|` on 0..100 (`× 10`), named by its end (a low companionship is still COMPANIONSHIP, at its low value). RESTLESS is added once it is 1 or more (10 of 100). The weather comes from the strongest. `cause` is `State.strongest`, with today's `CAUSES` words.
  - `feelingsSaid(s: State)`: the same sentence shape as today, over the eight moods and RESTLESS, strongest first: "very GLAD, a little LONELY, ...". The low ends get their own word (DRAFT): companionship LONELY, belonging UNCARED FOR, engagement BORED, excitement FLAT, glad JOYLESS; mad, sad and afraid have no low word, so they are said as `not MAD`, `not SAD`, `not AFRAID`.
  - `Mind.tsx` widens `FeltName` to match and draws the same bars.

- [ ] **Step 1: Write the failing tests:**
  - `mindNow` of a lonely State lists `COMPANIONSHIP` first, with its colour.
  - `feelingsSaid` of a State at rest starts `not GLAD` and has nine parts once RESTLESS is felt.
  - The `/api/mind` response, through its existing route test, has the eight names.
- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Change `mind.ts`, `self.ts`, the `api.ts` calls and `Mind.tsx`.**
- [ ] **Step 4: Run them.** Then the whole `npm test` and `npm run typecheck` in `server/`, and the app's typecheck. Expected: only the 14 known failures.
- [ ] **Step 5: Commit**, with `LAYOUT.md` if any file moved.

### Task 6: See it

- [ ] **Step 1:** Run the hub in this environment (`./bindCompanion.sh server`, or `npm start` in `server/`) with a test store seeded with a day of care events. Never use a person's data.
- [ ] **Step 2:** Fetch `/api/mind` and the daemon's art with its expression. Take screenshots of the portal from the web build (`./bindCompanion.sh`), before and after a `feed`.
- [ ] **Step 3:** Attach them to the PR.

## After this plan

- A follow-up moves the Tiiny's `TYPE_TRAITS` onto `species.json`'s `nature`, so every platform has one nature.
- Not in this plan, decided by the user 2026-12-12 and still to be designed: one daemon may differ from its species by up to 1 point a trait, from its own hidden personality value; and the daemons it lives with nudge it slowly, as drift.
- Care's hunger and thirst become events (C-789), and the bridge's `withCare` goes.
- The bridge is removed once voices, the easel, intuition and sleep sounds read `State` (one ticket each).
- Part 4's plan (the game) is written after this merges.
