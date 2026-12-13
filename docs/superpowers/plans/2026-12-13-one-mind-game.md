# ONE MIND, part 4: the game on the core (the C port) -- Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Every daemon in the game feels by ONE MIND's rules: the eight moods, RESTLESS, the one thought (without its why), a trauma's drift, its species' nature from ROM. The four old values (GLAD, MAD, SAD, CALM) are carried across once and never written again. The SUMMARY's fourth page and THE SUBTLE LAYER read the core's valence and arousal. 0 B of new save.

**Architecture:** A C port of the core in `pokefirered-daemons`, written in plain C that both agbcc and the host's `gcc` compile: `src/daemons_mind.c` (the rules, no GBA header but `global.h`'s types) and `src/daemons_mind_record.c` (the record's 78 bits, the game's clock, the hooks). Integer arithmetic only: a mood is an `s32` in 1/1024 of a point, a time an `s32` in seconds. The core is held to the companion's `server/test/mind/cases.json` by a host test (`make mind-test`) that DAEMONS' `tools/mind_port.py` feeds: it writes the cases, the PUSHES table and the species' nature into the engine as generated headers. `src/daemons_feelings.c` keeps its hooks, its item table and its words; its insides move onto the core, and `Feelings_Get` stays as a bridge that reads the new moods as the old four, so the follower, THE THREE and the DEBUG menu keep working untouched.

**Tech Stack:** C (agbcc for the ROM, host gcc for the test), Python 3 for the generator, TypeScript (vitest) for the companion's half of Task 1.

**Specs:** DAEMONS `docs/superpowers/specs/2026-12-09-one-mind-design.md` ("Full and compact", PR 58, merged 2026-12-12) and `docs/superpowers/specs/2026-12-09-mind-adapters-design.md` ("The game", PR 70, approved by the user 2026-12-13). Game ticket: **T-849**. Parts 1 to 3: the core is daemons-companion `server/src/psyche/mind/` (PR 54), the Tiiny is on it (the-tiiny-daemons PR 1), the companion is going onto it (PR 57).

**This is part 4 of 5.** Part 5, SEND and CALL HOME carrying the mind, is `2026-12-13-one-mind-travel.md`; it reads and writes the bytes this part lays out.

## Global Constraints

- **The bits are ONE MIND's, exactly** (`pack.ts` in the companion is the reference; byte for byte the same):
  - contest condition, the six bytes read as one 48-bit little-endian number, BEAUTY's top bit (bit 15) skipped and kept for FEEBAS (T-471): bits 0-35 the eight moods, `value + 10`, packed base 21 in axis order (glad, mad, sad, afraid, companionship, belonging, engagement, excitement); bits 36-46 the stamp, the game's 10-minute tick mod 2048.
  - Substruct0's `filler`: bit 0 is the GIFT's (T-406) and untouched; bits 1-15 are the extra word's bits 0-14.
  - the five contest ribbon ranks, cool to tough (3 bits each): the extra word's bits 15-29.
  - the extra word: bit 0 the format bit (1: ONE MIND's); 1-16 drift, `drift + 4`, packed base 9 in trait order (O, C, E, A, N); 17-19 the thought's axis; 20-21 its rounds left (0: none); 22-27 ticks alone at the stamp (63 at most); 28-29 zero.
  - `unusedRibbons` bit 0 (INIT) and bit 1 (CLOCK) keep their meanings; bit 2 stays the companion's SWAP marker.
- **No float, no `s64` in a hot path.** agbcc has soft float and it is slow; a push or a read happens on a menu frame. Every factor of the core (`1 + N/20`, `1 + E/40`, ...) becomes a ratio of small integers.
- **The rules are the core's, not new ones.** Where C and TypeScript disagree, the TypeScript wins and the C is fixed. Nothing here changes a number of the core; numbers the game owns (its kinds' pushes) change only in the shared PUSHES table (Task 1), so every platform reads the same row.
- **The game keeps what the compact profile keeps** (spec): no causes, no why, no extreme-time record. A trauma moves a trait at once (the game does it); slow drift from long moods is the companion's, at SYNC (part 5). A daemon in a box is asleep: it builds no RESTLESS and its moods are not pushed.
- **Eggs and AWAY daemons are never pushed** (already true; kept).
- `docs/engine.md` first: every new static's budget (`tools/gbabudget.py`), every name's width, trap 32 (name the file to `port_dialogue.py`), trap 43. Never filter a build for `error:`; check the exit code.
- New words a player reads are DRAFT, marked `// DRAFT (T-849)`. **No new player-facing words are planned here**: the sixteen lines stay the user's approved ones.
- Commit messages cite T-849 and T-831. The engine first, then DAEMONS (generator and docs), then the companion.

## Review Focus

1. **An old save's daemon.** INIT set, format bit clear: its four values, faded by their own u16 stamp on the old 3-hour half-life, become the new moods once (`fromFeelings`: a tenth each, afraid = -CALM/10), and it is repacked with the format bit set. INIT clear: it starts at its nature. A daemon traded in from a cartridge with contest ranks (format bit clear, INIT clear) is never misread. Tested on the host and on a copy of a real save.
2. **FEEBAS.** BEAUTY's top bit is never written by the mind; `Feelings_EvolutionBeauty` reads it as before.
3. **The GIFT bit** (filler bit 0) survives every write. Tested.
4. **The clock.** A daemon stamped by the cartridge's clock and read on play time (or the reverse) reads as long gone, as now: every mood at base, no thought.
5. **Small pushes.** The record keeps whole points. A walk's 0.3 would round to nothing, so each party slot carries what is left over in EWRAM (8 axes x 6 slots, one `s8` in tenths each: 48 B) until it makes a point. Lost on reset, which is a known, small loss.
6. **C and TypeScript agree.** Every case in `cases.json` not marked `full` or `slow` passes on the host, each step also round-tripped through the record's bytes; and the pack vectors the companion writes are matched byte for byte.

---

## File Structure

| Repository | File | After this plan |
|---|---|---|
| companion | `server/src/psyche/mind/pushes.ts` | The game's rows as the adapter spec's table (Task 1, the user's call). |
| companion | `server/test/mind/cases.json` | Cases needing the extreme record marked `"slow": true`; `packs`, fixed vectors from `mindPack`. |
| DAEMONS | `tools/mind_port.py` | New. `--write` regenerates the three engine headers below; run by `check_generators.py`. |
| engine | `include/daemons_mind.h`, `src/daemons_mind.c` | New. The core in C. |
| engine | `include/constants/daemons_mind_pushes.h` | Generated: `MIND_KIND_*` and each kind's shifts in tenths, its `together` and `trauma`. |
| engine | `src/data/daemons/species_nature.h` | Generated: five `s8` a species (about 2 KB of ROM), from the second-pass table (DAEMONS `docs/ocean.csv`, PR 71). |
| engine | `test/mind/cases.h`, `test/mind/run_cases.c`, `test/mind/gba_shim.h` | Generated cases; the host runner; the few types the core needs off the GBA. |
| engine | `Makefile` | `mind-test`: host gcc, `-Wall -Werror`, runs the cases. |
| engine | `include/pokemon.h`, `src/pokemon.c` | `MON_DATA_MIND_FILLER` (filler bits 1-15). |
| engine | `src/daemons_mind_record.c` | New. Read and write the 78 bits; the legacy carry; the fraction carry; `Mind_PushKind`. |
| engine | `src/daemons_feelings.c`, `include/daemons_feelings.h` | Hooks push kinds; the item table in tenths; `Feelings_Get` a bridge; grid, dot and line on the core. |
| engine | `src/daemons_three.c` | ATTUNEMENT from valence, VOLTAGE from arousal. |
| engine | `src/daemons_debug_events.c` | GAME EVENTS: push each of the eight to the lead; age every stamp. |
| DAEMONS | `docs/engine.md`, `docs/vision.md`, `docs/CHANGELOG.md` | The record's new layout, its traps; bible 4.9 points at ONE MIND. |

---

### Task 1: The game's rows in the shared table (companion)

**Files:** `server/src/psyche/mind/pushes.ts`, `server/test/mind/cases.json`, `server/test/mind/*.test.ts`

- [ ] Replace the game's rows with the adapter spec's table ("Inputs: today's hooks, re-mapped"), new axes included: `won` glad 1, engagement 1; `lost` sad 1, afraid 1, mad 1, belonging -1; `faint` sad 1, afraid 2; `heal` afraid -2; `follow-walk` companionship 1 (and together); `level` glad 1, excitement 1; `massage` glad 1, afraid -1, companionship 2; `box-day` sad 1, belonging -2; `leader` glad 1, excitement 2, belonging 1; `evolved` excitement 3, afraid 1; `released` sad 1, belonging -1 (trauma); `hof` glad 2, belonging 3; `traded` afraid 2, belonging -3, companionship -1 (trauma); `played` companionship 1, engagement 1 (together); `remnant-unveiled` afraid 2 (trauma), `remnant-dream` afraid 1; `interrupt` mad 1, excitement 1. New, GUESS: `super-effective` engagement 1; `new-map` excitement 1, `novel`. Rows the table does not name keep their tenths. **This is the user's call: see the decision card.**
- [ ] `cases.json`: case 1 expects the new `won` (glad 1). Mark `"slow": true` on the cases that need the extreme record or `drifted` (six hours of sadness; healing after fourteen days). Add `packs`: a handful of minds with `mindPack`'s bytes, written by a test helper, so the C port is held to the same bytes.
- [ ] `npm test` and `npm run typecheck` in `server/` clean. Commit, push, PR (it lands before the engine's).

### Task 2: The generator (DAEMONS `tools/mind_port.py`)

- [ ] Reads `companion/server/test/mind/cases.json`, and the PUSHES table and the species' nature by running the companion's own module (`npx tsx -e`, from `companion/server`), so nothing parses TypeScript by hand.
- [ ] Writes `include/constants/daemons_mind_pushes.h`, `src/data/daemons/species_nature.h` and `test/mind/cases.h`. Reports without `--write`; refuses nothing (no hand work in these files). Registered in `check_generators.py`.
- [ ] `tools/test_mind_port.py`: the headers are stable (two runs, same bytes), every kind the engine's hooks name exists.

### Task 3: The core in C (`daemons_mind.c`)

- [ ] `struct Mind` in RAM: `s8 species[5], drift[5]; u8 bond; s32 v[8], at[8]; struct { u8 axis, rounds; s32 since; } thought; s32 together, seen; s32 drifted[5]` (drifted is RAM-only: a trauma's one-a-day rule within one session).
- [ ] `Mind_New`, `Mind_Settle` (thought ended, clock gone back, nothing stamped later than now), `Mind_Push` (bend by nature, fade a late event, the thought started or ended, `together`, a trauma's point within the fence of 4), `Mind_Read` (mood, base, RESTLESS and its drag on engagement, valence, arousal, blend), `Mind_Pack`, `Mind_Unpack`, `Mind_FromLegacy`. Same names and order as the TypeScript, each with its TS twin named in a comment.
- [ ] Fixed point: 1024 to a point; seconds. `valueAt` is a straight line `v + (base - v) * (now - from) / T` in `s32` (the product stays under 2^31: 20 points x 1024 x 14400 s overflows, so divide first by the tick, 600 s: T is 24 ticks).
- [ ] Host test first (Task 4), then the code, a rule at a time.

### Task 4: The host test (`make mind-test`)

- [ ] `test/mind/run_cases.c` runs each case not `full` and not `slow`: settle, push, read, compare each `expect` to within 0.01; then again with every step round-tripped through `Mind_Pack`/`Mind_Unpack` (whole points expected where the record rounds). Every `packs` vector matched byte for byte.
- [ ] `gcc -std=gnu89 -Wall -Werror`, so nothing agbcc refuses slips in. Runs in under a second.

### Task 5: The record (`daemons_mind_record.c`, `pokemon.c`)

- [ ] `MON_DATA_MIND_FILLER` reads and writes filler bits 1-15, bit 0 untouched. The five ranks through the existing `MON_DATA_*_RIBBON`.
- [ ] `MindRecord_Load(boxMon, &mind)`: format bit set, unpack at now; INIT set and format clear, carry the old four once; else a new mind at the species' nature. `MindRecord_Store(boxMon, &mind)`: pack at now, BEAUTY's top bit and filler bit 0 kept, INIT and the format bit set, CLOCK as the clock now.
- [ ] The species' nature from `species_nature.h`; `bond` is friendship / 25.5, as the companion reads it (0..10).

### Task 6: The hooks onto the core (`daemons_feelings.c`)

- [ ] `Mind_PushKind(boxMon, kind)` and `Mind_PushShifts(boxMon, tenths[8], together)`: load, carry in the slot's fraction, push, store. Every `Feelings_Push(glad, mad, sad, calm)` call site becomes its kind; `sItemFeelings` becomes tenths on the eight axes (each row divided by 10, CALM to afraid with its sign turned).
- [ ] Deposit: stored at now. Withdraw: the box's hours push `box-hours` or `box-day`, and `together` moves on by the time boxed (asleep: no RESTLESS built there).
- [ ] The two new kinds, GUESS: `super-effective` when a routine of the player's daemon is super effective (once a battle a daemon), `new-map` when a map entered for the first time this game (`FLAG_`-free: the INDEX of maps visited it already keeps) with the daemon in the party.

### Task 7: What is shown

- [ ] `Feelings_Get` becomes a bridge: glad, mad, sad as the mood x 10 (0..100, negative read as 0), calm as -afraid x 10. The follower, THE THREE's CLOSURE and the DEBUG page read it unchanged.
- [ ] SUMMARY page 4: across is valence, down is arousal (top calm, bottom stirred), both -1..1 onto the 9x9 grid. The dot keeps MAD's colour and friendship's grey. The sixteen lines, the same rules on new readings: MAD speaks first at mad 4 or more; the 3x3 reading is valence and arousal 0.2 either side of 0; friendship still picks between the two where the plan gave two; "quiet" is every mood within 2 of its base.
- [ ] THE SUBTLE LAYER (`daemons_three.c`): ATTUNEMENT from valence (the old CALM thresholds, read off valence x 100), VOLTAGE from arousal (|arousal| x 100 against the old peaks). CLOSURE keeps friendship and MAD.

### Task 8: DEBUG and the theatre

- [ ] GAME EVENTS' feelings page pushes each of the eight to the lead (+3 or -3), and RESTLESS (together set back 10 hours). `Feelings_DebugAge` ages the new stamp. `gFeelingsDebugShown` keeps its meaning.
- [ ] `tools/theatre_route.py`'s `feelings` reads the new bytes (its parser through `tools/mind_port.py`'s layout).

### Task 9: Build, check, show

- [ ] Four ROMs, each exit code. `check_reach.py`, `check_lexicon.py`, `check_generators.py`, `gbabudget.py --write` (48 B EWRAM, about 2 KB of ROM for the nature, the core's code).
- [ ] On a copy of a save with feelings set: every party daemon's old four carried across, FEEBAS still evolves, the GIFT still reads. A review sheet of SUMMARY page 4 before and after, filed with `qashot.py`.
- [ ] `docs/engine.md` (the record's layout and its traps), bible 4.9, CHANGELOG. Close T-849 with both commits (or, off the tailnet, say so in the handoff).

## After this plan

Part 5 carries the mind across SEND and CALL HOME. Left as tickets: a follower emote for RESTLESS (GUESS in the adapter spec); lines of their own for engagement, excitement and a held thought (the user's words to write, T-820).
