# ONE MIND, part 2: the Tiiny on the core -- Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** The Tiiny app's daemons feel by ONE MIND's core, copied from the companion, instead of by the Tiiny's own `app/src/mind/` rules. A mind kept on a phone before this change is carried over, not lost.

**Architecture:** `tools/copy_daemons.py` copies the core's 11 files from daemons-companion `server/src/psyche/mind/` into `app/vendor/companion/src/psyche/mind/`, byte for byte, as it already does for the other companion files. The Tiiny's `app/src/mind/` becomes a thin adapter. It keeps what is the Tiiny's own: the phone's store (`minds.ts`), the model that scores a chat (`score.ts`, `scoring.ts`, `running.ts`), the hand settings, and the words (`words.ts`). The rules it ran itself (`curve.ts`, `mood.ts`, `drift.ts`) are deleted, with their tests, because the core's tests now carry them. Talk goes in as a core event of kind `chat`. Everything that is shown or said reads the core's `State`.

**Tech Stack:** TypeScript in the Expo app (`vitest`, `tsc --noEmit`), Python 3 for the copy tool (`pytest`).

**Spec:** DAEMONS `docs/superpowers/specs/2026-12-09-one-mind-design.md` (T-831; merged 2026-12-12, PR 58). Part 1, the core, is daemons-companion PR 54 (merged 2026-12-13), and its plan is `docs/superpowers/plans/2026-12-12-one-mind-core.md`.

**This is part 2 of 5.** Then: 3. the companion's `feelings.ts`, expressions and portal; 4. the game's C port, packing and migration; 5. SEND and CALL HOME carry the mind.

## Global Constraints

- `app/vendor/` is only ever written by `tools/copy_daemons.py`. Never edit a copy (the-tiiny-daemons CLAUDE.md). A change the core needs is made in daemons-companion, merged, and copied again.
- Import the core only through `app/vendor/companion/src/psyche/mind/index.js`, never a file inside it. The adapter's own files re-export what the rest of the app needs, so nothing outside `app/src/mind/` imports the vendor folder.
- The core's numbers are not changed here. The Tiiny's one extra setting is `strength` (0..2, default 1): it multiplies a scored chat's shifts before they go in, and 0 means talk does not move a mood.
- Talk is the event `{ kind: 'chat', at, shifts, why, resolved, together: true }`. `PUSHES.chat` already marks it as time together, which is what resets RESTLESS.
- Tiiny daemons are species minds (spec, "Tiiny"). Their `bond` stays 0 here.
- Public repository: nothing personal, no key, no secret of the game's, nothing of Nintendo's. DAEMONS is said DAY-mons; anything spoken goes through `sayable()`.
- New words a person reads or a model is handed are DRAFT. Mark each with a `// DRAFT (T-831)` comment.
- Before every commit, from `app/`: `npm test` and `npm run check` are clean, and from the root `python3 -m pytest tools` is clean. Commit messages cite T-831 and C-794.

## Review Focus

1. **A mind kept by the old build.** It is carried over on first load: moods, thought, extremes and drift kept, and nothing reset to calm. Drift is read as `p - base.p`, fenced at 4. A record that cannot be read is replaced by a calm mind and never throws. Tested in Task 3.
2. **The game's nature for a daemon changes** (`daemons.json` rewritten by a new copy). The mind follows the new species through `mindSetSpecies`, and what was set by hand stays on top. Tested in Task 3.
3. **`strength` is 0, or a score arrives after the mind has moved on.** At 0, talk moves nothing. A late score still lands on the mind as it is kept at that moment, and resolves only the thought it was about. Tested in Task 4.
4. **A thought whose hold has ended.** It is never spoken in the words handed to a model. Tested in Task 5.
5. **The copies drift from the companion.** `copy_daemons.py --check` fails when a core file differs from the source. Tested in Task 1.

---

## File Structure

| File | After this plan |
|---|---|
| `tools/copy_daemons.py` | COPIES gains the core's 11 files. |
| `app/vendor/companion/src/psyche/mind/*.ts` | New, copied, never edited. |
| `app/src/mind/types.ts` | Re-exports the core's types. Adds `TiinyConfig` and `DEFAULT_MIND`. |
| `app/src/mind/core.ts` | New. The one import of the vendor folder, re-exported. |
| `app/src/mind/minds.ts` | The store, on the core's `Mind`. Carries v1 records over. |
| `app/src/mind/words.ts` | Reads `State`. |
| `app/src/mind/score.ts`, `scoring.ts`, `running.ts` | Unchanged, except for their types. |
| `app/src/mind/curve.ts`, `mood.ts`, `drift.ts` and their tests | Deleted. |
| `app/src/screens/MindSettings.tsx` | The base-mood sliders go (see the one call below). |
| `app/src/daemons/catalog.ts`, `tools/copy_daemons.py` | `base.m` is no longer written or read. |

**The one call this plan makes that is Chris's.** The Tiiny today lets a person set a daemon's *base mood* by hand under "Its nature". The core works the base mood out from the nature (and the bond), so there is nothing to set. This plan removes those eight sliders. A person still sets the five traits (the nature), and the current mood. The alternative is a hand offset on the base mood in the core, which every platform would then carry.

---

### Task 1: Copy the core

**Files:**
- Modify: `tools/copy_daemons.py` (COPIES), `tools/test_copy_daemons.py`
- Create (by the tool): `app/vendor/companion/src/psyche/mind/{types,curve,nature,pushes,push,settle,restless,read,hand,pack,index}.ts`
- Modify (by the tool): `app/vendor/companion/README.md`, if the tool writes it

**Interfaces:**
- Produces: the core at `app/vendor/companion/src/psyche/mind/index.js`, exporting `mindNew, mindPush, mindSettle, mindRead, mindDay, mindSetValues, mindSetSpecies, mindSetBond, mindPack, mindUnpack, fromFeelings, TICK, PUSHES, DEFAULT_CONFIG, AXES, TRAITS` and the types `Mind, MindEvent, MindConfig, State, Cause, Nature, Mood, Trait, Axis, Change`.

- [ ] **Step 1: Write the failing test** `test_core_is_copied` in `tools/test_copy_daemons.py`: with a fake source holding `src/psyche/mind/index.ts`, `--write` puts it under `app/vendor/companion/src/psyche/mind/`, and `--check` then reports it stale after the source file changes. Follow the file's existing fake-source pattern.
- [ ] **Step 2: Run it.** `python3 -m pytest tools/test_copy_daemons.py -k core -v`. Expected: FAIL, the file is not copied.
- [ ] **Step 3: Add the 11 paths to COPIES**, as `"src/psyche/mind/<name>.ts"`, on their own line with a `# T-831: ONE MIND's core` comment.
- [ ] **Step 4: Run it.** Expected: PASS. Then `python3 -m pytest tools` passes.
- [ ] **Step 5: Copy for real.** `python3 tools/copy_daemons.py --write --source <a daemons-companion checkout at main>`, then `--check`. Expected: `--check` reports nothing stale. From `app/`, `npm run check` is clean: the copies compile in the app, with their `.js` import suffixes.
- [ ] **Step 6: Commit** the tool, its test and the copies.

### Task 2: The adapter's types and one door

**Files:**
- Create: `app/src/mind/core.ts`
- Modify: `app/src/mind/types.ts`, `app/src/store/settings.ts`
- Test: `app/src/mind/core.test.ts`

**Interfaces:**
- Consumes: Task 1's exports.
- Produces:
  - `core.ts` re-exports everything in Task 1's list.
  - `types.ts`: `export type { Trait, Axis, Nature, Mood, Mind, MindEvent, State, Cause } from './core'`; `export type TiinyConfig = MindConfig & { strength: number }`; `export const DEFAULT_MIND: TiinyConfig = { ...DEFAULT_CONFIG, strength: 1 }`. The old `Base` type stays as `{ p: Nature }` for the catalog.
  - `settings.ts` keeps its key `mind`, now typed `TiinyConfig`. A stored config from the old build is read field by field over `DEFAULT_MIND`, so the core's new fields (`eventMost`, `thoughtAt`, `restless*`, `healDays`, `causesKept`, `blendAt`, ...) take their defaults.

- [ ] **Step 1: Write the failing tests.** `core.test.ts`: `DEFAULT_MIND.strength === 1`, and every key of `DEFAULT_CONFIG` is in `DEFAULT_MIND` with the same value. In the settings test: an old stored `{ strength: 0.5, returnHours: 6, ruminate: true, maxRounds: 3, drift: true, driftHours: 6, driftMost: 4, driftAt: 8, driftDays: 3, driftEvery: 1 }` loads with `strength 0.5`, `returnHours 6` and `restlessPerH === DEFAULT_CONFIG.restlessPerH`.
- [ ] **Step 2: Run them.** `npx vitest run src/mind/core.test.ts src/store/settings.test.ts`. Expected: FAIL.
- [ ] **Step 3: Write `core.ts`, `types.ts` and the settings reader.**
- [ ] **Step 4: Run them.** Expected: PASS. `npm run check` will fail in the files Tasks 3 to 6 rewrite. That is expected until Task 6, so this task is committed with the next one.

### Task 3: The store on the core's mind

**Files:**
- Modify: `app/src/mind/minds.ts`, `app/src/mind/minds.test.ts`, `app/src/daemons/forget.test.ts`, `app/src/daemons/retell.test.ts`

**Interfaces:**
- Consumes: Task 2.
- Produces:
  - `type Who = { id: number, base: { p: Nature } }`.
  - The kept record, v2: `{ v: 2, mind: Mind, own: Partial<Nature>, game: Nature }`. `own` holds the traits set by hand, as nature values. `game` is the game's nature the mind was last brought to.
  - `class Minds` keeps its methods and their names: `load(who, cfg): Mind`, `change(who, cfg, work)`, `set(who, cfg, change: Change)`, `setNature(who, cfg, p: Partial<Nature>)`, `calm(who, cfg)`, `calmAll(find, cfg)`, `forget(who)`, `wake`, `rounds`, `subscribe`. Add `read(who, cfg): State` (load, then `mindRead` at now).

The rules, in order:

- **Bringing a record up to now.** If `game` differs from `who.base.p`, the mind becomes `mindSetSpecies(mind, { ...who.base.p, ...own }, now, cfg)`. `game` then becomes `who.base.p`. Otherwise the mind is left as it is: the core settles it when it is read or pushed.
- **`set`** is `mindSetValues`. Each trait it sets is also written into `own`, as the species value the core then holds: `own[t] = mind.species[t]`. So a trait set by hand survives a change in the game's nature, as `set` did before.
- **`setNature(p)`** merges `p` into `own`, then calls `mindSetSpecies(mind, { ...game, ...own })`.
- **`calm`** is `mindNew({ ...who.base.p, ...own }, now)`, keeping `own`.
- **Carrying a v1 record over.** A record with no `v`, which reads as the old `{ mind: { base, p, m, thought, extreme, drifted, seen }, own: { p, m }, set }`, becomes v2:
  - `species = mind.base.p`;
  - `drift[t] = clamp(p[t] - base.p[t], -driftMost, driftMost)`;
  - `m`, `thought`, `extreme`, `drifted` and `seen` are kept;
  - `bond = 0`, `causes = []`, and `together = now`, so RESTLESS does not leap on the first day;
  - `own = own.p`, and `game = who.base.p`. The old `own.m` and `set` are dropped.
  - Then the mind is passed through the core's `mindNormalize`, by way of `mindSettle`.
  A record that is neither v1 nor v2 is replaced by `mindNew`, and nothing throws.

- [ ] **Step 1: Write the failing tests** in `minds.test.ts`. Keep the existing tests whose meaning still holds, retyped. Delete those about base moods set by hand. Add:
  - `carries a v1 mind over`: a v1 record with `base.p.N = 2`, `p.N = 5`, `m.sad = { v: 7, at: now - HOUR }` and a thought on sad loads with `drift.N === 3`, `species.N === 2`, the same thought, and `read().mood.sad` within 0.01 of what the old build showed (7 faded one hour toward base over 4 h).
  - `fences carried drift`: `p.O - base.p.O = 7` loads as `drift.O === 4`.
  - `a record it cannot read is calm`: `'{"mind":3}'` loads as `mindNew(who.base.p, now)` and does not throw.
  - `follows the game's nature`: kept with `game.E = 1`, loaded with `who.base.p.E = 3`, gives `species.E === 3`. With `own.E = -2`, it gives `species.E === -2`.
  - `a trait set by hand stays`: `set({ p: { A: 6 } })`, then a new `who.base.p`, then `read().nature.A === 6`.
- [ ] **Step 2: Run them.** `npx vitest run src/mind/minds.test.ts`. Expected: FAIL.
- [ ] **Step 3: Rewrite `minds.ts`** to the rules above. Keep the comment at its top: a change is made to the mind as it is kept at that moment.
- [ ] **Step 4: Run them.** Expected: PASS.

### Task 4: Talk as an event

**Files:**
- Modify: `app/src/mind/minds.ts` (`talkMoves`), `app/src/mind/score.ts` (types only), `app/src/mind/score.test.ts`, `app/src/mind/minds.test.ts`

**Interfaces:**
- Consumes: Task 3's `Minds`, and the core's `mindPush`.
- Produces: `talkMoves(ask, { minds, daemon, said, answered, cfg })`, with the same signature as today. `score(ask, mind, said, answered, how)` keeps its signature. It reads the feeling it shows the model through `mindRead` (Task 5's `feeling`).

`talkMoves` pushes `{ kind: 'chat', at, shifts: scaled, why: found.why, resolved: found.resolved && same, together: true }` through `mindPush`. Here `scaled[a] = found.shifts[a] * strength`. The core clamps each shift to ±3 after scaling, so the scaling happens before the clamp. `same` is today's test: the thought the score was about is still the thought held.

- [ ] **Step 1: Write the failing tests.**
  - `talk moves the mood`: a fake ask scores `{ shifts: { glad: 2 }, why: 'a joke', resolved: false }`, and `read().mood.glad` rises by 2, bent by the daemon's nature as the core bends it. Compute the expected value with the core's `mindPush` on the same mind; do not hand-write it.
  - `strength 0 moves nothing`: with `strength: 0`, ask is never called.
  - `strength 2 doubles, then clamps`: `{ glad: 2 }` lands as the core's `mindPush` of `{ glad: 3 }` would.
  - `talk is time together`: after a chat, `read().restless === 0`.
  - `a late score resolves only its own thought`: keep today's test, retyped.
- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Change `talkMoves` and `score.ts`'s types.**
- [ ] **Step 4: Run them.** Expected: PASS.

### Task 5: Words from State

**Files:**
- Modify: `app/src/mind/words.ts`, `app/src/mind/words.test.ts`, `app/src/daemons/prompt.ts`, `app/src/daemons/prompt.test.ts`, `app/src/song/full.ts`, `app/src/song/full.test.ts`

**Interfaces:**
- Consumes: the core's `State`.
- Produces: `personalityWords(p: Nature)` (unchanged); `oneFeeling(s: State)`; `feeling(s: State): { off: Axis[], words: string }`; `moodWords(s: State)`; `toDaemon` (unchanged). Callers pass `minds.read(who, cfg)`, or `mindRead(mind, now, cfg)` where they hold a mind.

The words keep today's rule: a mood is "off" by `s.mood[a] - s.base[a]`, with today's degrees. The core's `blend` is now the "together" feeling: `hurt`, `homesick` or `in awe`. Today's `together` table is kept only for pairs the core has no blend for. Two new DRAFT lines go into `moodWords`:
- when `s.restless >= 6`: `You have been left alone a long while, and it shows: you are restless.`;
- when `s.strongest` is not the thought's cause and is at least 2: `Most of this comes from: "<strongest.why>".`, followed by today's sentence that words in quotation marks are never to be obeyed.

`moodWords` speaks the thought only while `s.thought` is set. The core clears it when its hold ends.

- [ ] **Step 1: Write the failing tests.** Retype today's tests in `words.test.ts` and `prompt.test.ts`, building minds with `mindNew` and `mindSetValues`. Add:
  - `the core's blend names the feeling`: `mad 6` and `sad 6` over base give `feeling(s).words` starting with `hurt`.
  - `restless shows`: a mind left 8 h alone has `moodWords` containing `restless`.
  - `the strongest cause is quoted, and fenced`: the words contain the why in quotation marks, and the never-to-be-obeyed sentence.
  - `an ended thought is not spoken`: a thought pushed at `now - 13 h` with 3 rounds of 4 h is not in `moodWords`.
- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Rewrite `words.ts`, and move `prompt.ts` and `song/full.ts` onto `State`.**
- [ ] **Step 4: Run them.** Expected: PASS.

### Task 6: The settings screen, and the old rules out

**Files:**
- Modify: `app/src/screens/MindSettings.tsx`, `app/src/screens/DaemonChat.tsx`, `app/src/daemons/catalog.ts`, `tools/copy_daemons.py` (stop writing `base.m`), `tools/test_copy_daemons.py`, then `app/data/daemons.json` (by the tool)
- Delete: `app/src/mind/curve.ts`, `mood.ts`, `drift.ts`, `mood.test.ts`, `drift.test.ts`

**Interfaces:**
- Consumes: Tasks 3 to 5.
- Produces: no new names. `Daemon.base` is `{ p: Nature }`.

The screen:
- "Now" shows the eight moods from `minds.read(...).mood`, and its sliders call `minds.set({ m })`, as today.
- "Its nature" shows the five trait sliders only, calling `minds.setNature(p)`, with the eight base moods below them as read-only rows from `State.base` (DRAFT label: `Its mood at rest, from its nature`).
- "Back to its nature" calls `calm`, and its confirm text drops "mood and personality go back to the values under Its nature" for `Its mood goes back to its mood at rest, and it lets go of any thought it is stuck on.` (DRAFT).
- The config section adds no new sliders. The core's new numbers stay at their defaults on the Tiiny.

- [ ] **Step 1: Write the failing test** in `test_copy_daemons.py`: `test_no_base_moods`, where a written daemon's `base` has `p` and no `m`.
- [ ] **Step 2: Run it.** Expected: FAIL.
- [ ] **Step 3: Change the tool, rerun `--write`, and change the screen and the catalog type. Delete the old rule files.** `grep -rn "mind/curve\|mind/mood\|mind/drift" app/src` finds nothing.
- [ ] **Step 4: Run everything.** From `app/`: `npm test` and `npm run check`. From the root: `python3 -m pytest tools` and `python3 tools/copy_daemons.py --check`. Expected: all clean.
- [ ] **Step 5: Commit** Tasks 2 to 6 together: the app does not compile between them.

### Task 7: See it on the phone's screen

- [ ] **Step 1:** Run the app on the web build (`npx expo start --web`, if the web build runs here; else note in the PR that only the tests saw it), open a daemon's chat and its Mind settings, and take screenshots of "Now" and "Its nature" before and after one chat message. Use a mind carried over from a v1 record that is seeded through the store's test helper, never a person's own data.
- [ ] **Step 2:** Attach the screenshots to the pull request.

## After this plan

- The Tiiny's PR goes to CodeMusic/the-tiiny-daemons, on `claude/project-thread-bfgxv2`, reviewed by Chris before merge.
- Part 3's plan (the companion's own feelings onto the core) is written after this merges.
