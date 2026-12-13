# SONGS OF THE MIND, part B: the game performs a daemon's song -- Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** In the game, a daemon's own song (`src/daemon_song.c`: the INDEX, an evolution, PLAY's summon, the hum) is performed by who it is and how it feels, as the companion's already is (part A). Its nature sets one voice or two and how the bass is played. Its mood sets the tempo, the volume and how long each note sounds. The approved notes, the hook, the static and the key never change.

**Architecture:** A small C port of part A's rules, `src/daemon_song_style.c`. It reads a species' nature from `gDaemonNatures` (ROM, ONE MIND part 4) and a daemon's mood from `MindRecord_Read` (part 4), and writes one `struct SongPerf` of a few bytes. `daemon_song.c` holds the one being played in a file-scope static and reads it where it times a note (`FrameAt`), sets a volume (`Loud`), ends a note (the `NOTE_RING` stop), and lays the bass (`StartBass`). The C is held to the TypeScript by shared cases, which DAEMONS `tools/mind_port.py` writes from `songstyle.ts`, as part 4's mind is.

**Tech Stack:** C (agbcc), the engine's `make mind-test` host test, Python for the generator, TypeScript for the cases.

**Spec:** DAEMONS `docs/superpowers/specs/2026-12-10-songs-of-the-mind-design.md`, "Where it lands", the game row: "the written notes stay; personality chooses one voice or two, and how the backing is played", and mood "at play time: tempo, volume, and note length". Part A: `docs/superpowers/plans/2026-12-13-songs-of-the-mind.md` (companion PRs 59 and 61). ONE MIND part 4: pokefirered-daemons PR 8 (`daemons_mind.c`, `MindRecord_Read`, `gDaemonNatures`).

## What the game does and does not take from part A

| Part A field | In the game | Why |
|---|---|---|
| `voices` | 1: no bass. 2: as today. 3: a harmony a third below each learned note, on SE1 (free while a note is learned, since SE1 carries only the static) | the design's "one voice or two" |
| `backing` | `held` and `drone` as today (a root a bar). `pulse`: the root struck again each beat. `broken`: root, fifth, octave, fifth on the beats. `walk`: the root, then a key step below the next root on the bar's last beat | the design's "how the backing is played"; each is a `Play_SoundNote` on SE3, as today's bass is |
| `tempo` | `FrameAt` scaled by it, 75..125% | the design's tempo |
| `level` | `Loud` scaled by it, 60..130%, capped at 256 | volume |
| `length` | a learned note stops after `length` of its frames (55..100%), and never later than `NOTE_RING` stops it today | note length |
| `swing`, `rubato`, `drift`, words | not ported | frame timing finer than a beat, and words, are not the GBA's to carry. RESTLESS reaches the game through tempo and volume as every mood does |

## Global Constraints

- **The approved notes never change, nor the hook, nor the static, nor the key.** The tune's pitches and order are part A's guarantee. The harmony and the bass patterns sound only on learned notes and are in the part's key (`KeyStep`). A static note is laid as today, only timed by tempo and levelled by volume.
- **PLAY's summon is not timed by mood.** `DaemonSong_Listen` reads pitches only, so tempo cannot break it. A test proves an opening still matches at 75% and at 125%.
- **At rest, as today.** A species with no nature (all zeros in `gDaemonNatures`) and a daemon never stamped play exactly as today: `SongPerf` at rest is 100% tempo, 100% volume, 95% length, 2 voices, `held`. A build with every `SongPerf` at rest gives a song identical, frame by frame, to today's. Tested by the host test.
- **RAM.** One `static struct SongPerf sSongPerf` (4 bytes, `src/daemon_song.c`), and nothing in the task's data, whose 16 slots are full. Read `docs/engine.md`'s budgets and its traps before adding it, and run `tools/gbabudget.py --write`.
- **Integer only** (agbcc), as `daemons_mind.c` is: percentages in `u8`, nature and mood from `MindState`'s `MIND_FX`.
- **Held to part A by shared cases.** `tools/mind_port.py` writes `test/mind/song_cases.h` from `songstyle.ts` run over fixed natures and States. The C must match each case exactly (voices, backing) or within 1% (tempo, level, length).
- **Build all four ROMs** and check each exit code (`firered`, `leafgreen`, `firered_debug`, `leafgreen_debug`). Never filter for `error:`.
- **Commits cite T-831** and this plan. Every number is DRAFT.

## Review Focus

1. **At rest, today's song exactly.** For ten species, the frames each note starts and stops on, the volumes and the bass pitches with `SongPerf` at rest equal today's. Host test, Task 2.
2. **The summon survives every tempo.** A played opening matches at 75%, 100% and 125%. Host test, Task 2.
3. **C and TypeScript agree** on every shared case. Task 1.
4. **The harmony never sounds under a static note**, and never when SE1 is carrying a chord. Task 2.
5. **RAM.** `gbabudget.py` reports at most 4 more bytes of EWRAM. Task 3.

---

## File Structure

| File | After this plan |
|---|---|
| DAEMONS `tools/mind_port.py` | Also writes `test/mind/song_cases.h` (natures, States, part A's expected style and performance). |
| DAEMONS `tools/song_cases.mts` | New: runs the companion's `songstyle.ts` over the fixed inputs, prints JSON for `mind_port.py`. |
| engine `include/daemon_song_style.h`, `src/daemon_song_style.c` | New: `struct SongPerf`, `SongStyle_Of(nature, state, out)`, `SongStyle_Rest(out)`. |
| engine `test/mind/run_song_cases.c` | New: the host test of the cases, run by `make mind-test`. |
| engine `src/daemon_song.c` | Holds `sSongPerf`; `FrameAt`, `Loud`, the ring stop, `StartNote` (harmony) and `StartBass` (patterns) read it; `DaemonSong_Start` and its callers set it. |
| DAEMONS `docs/engine.md` | Its budgets, rewritten by `gbabudget.py --write`. |

---

### Task 1: The rules in C, held to part A

**Files:**
- Create: engine `include/daemon_song_style.h`, `src/daemon_song_style.c`, `test/mind/run_song_cases.c`
- Create: DAEMONS `tools/song_cases.mts`
- Modify: DAEMONS `tools/mind_port.py`, engine `Makefile` (the `mind-test` target)

**Interfaces:**
- `struct SongPerf { u8 tempo; u8 level; u8 length; u8 voices:2; u8 backing:3; }`: tempo and level in percent, length in percent of a note.
- `void SongStyle_Rest(struct SongPerf *out)`.
- `void SongStyle_Of(const s8 *nature, const struct MindState *state, struct SongPerf *out)`: `nature` is never NULL (`gDaemonNatures` row); `state` NULL is the calm performance. The rules are part A's `styleOf` (voices, backing, bend) and `performanceOf` (tempo, level, length, from `seen = mood - base / 2`), in integers.

- [ ] **Step 1:** Write `tools/song_cases.mts`: 60 fixed natures (every family, the extremes, all zeros) and 40 fixed States, through `styleOf` and `performanceOf`, printed as JSON.
- [ ] **Step 2:** Teach `mind_port.py` to write `test/mind/song_cases.h` from it. `--check` fails when it is stale.
- [ ] **Step 3: Write the failing host test** `run_song_cases.c`: each case's voices and backing exactly, tempo, level and length within 1 point.
- [ ] **Step 4: Run it.** `make mind-test`. Expected: FAIL, no `SongStyle_Of`.
- [ ] **Step 5: Write `daemon_song_style.c`.**
- [ ] **Step 6: Run it.** Expected: PASS, with part 4's 76 cases still passing.
- [ ] **Step 7: Commit** in both repositories.

### Task 2: The player performs it

**Files:**
- Modify: engine `src/daemon_song.c`
- Test: engine `test/mind/run_song_cases.c` (a frame-by-frame model of the player's timing, from the same tables), or a new `test/song/` host test if the player's timing cannot be reached from the mind test

**Interfaces:**
- `static struct SongPerf sSongPerf`, set by `DaemonSong_Start` and `DaemonSong_Hum` from a new argument `const struct SongPerf *perf` (NULL: at rest).
- `FrameAt(p, half)` is `half * 1800 * 100 / (p->bpm * sSongPerf.tempo)`.
- `Loud(data, v)` is `min(256, v * sSongPerf.level / 100)` before the hum's scaling.
- A learned note's SE2 stops at `FrameAt(start) + (FrameAt(end) - FrameAt(start)) * length / 100` when that is sooner than the `NOTE_RING` stop.
- Voices 1: `StartBass` sounds nothing. Voices 3: `StartNote` plays `KeyStep(pitch, -2)` on SE1 at 60% of the tune's volume when the note is learned.
- `StartBass` lays the backing: `held` and `drone` as today; `pulse`, `broken` and `walk` as the table above, each a beat at the performed tempo.

- [ ] **Step 1: Write the failing tests:** Review Focus 1, 2 and 4.
- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Change `daemon_song.c`.** Keep every comment and ticket id.
- [ ] **Step 4: Run them.** Expected: PASS.
- [ ] **Step 5: Commit.**

### Task 3: Each daemon sings as it feels

**Files:**
- Modify: engine `src/daemon_song.c` (`Held`, `DaemonSong_PlayForIndex`, `DaemonSong_Wish`, the evolution's song, the hum), `docs/engine.md` (by the tool)

**Interfaces:**
- A song a held daemon sings (the INDEX's first held of that species, an evolution, the hum): `MindRecord_Read` of that daemon, then `SongStyle_Of(gDaemonNatures[species], &state, &perf)`.
- A species no one holds (the INDEX, a summon): `SongStyle_Of(gDaemonNatures[species], NULL, &perf)`. Its nature only.
- An evolution's earlier parts keep their own form's voices and backing (`gDaemonNatures[part species]`); the mood is the singer's. `BeginPart` re-reads the style for each part.

- [ ] **Step 1:** Wire it in, and set `sSongPerf` to rest when a song ends.
- [ ] **Step 2: Build all four ROMs**, each exit code checked: `make -C engineGba firered -j8 >/dev/null 2>&1; echo "exit=$?"`, and the same for `leafgreen`, `firered_debug` and `leafgreen_debug`.
- [ ] **Step 3:** `python3 tools/gbabudget.py --write`, and confirm Review Focus 5. Run `check_generators.py` on a quiet tree.
- [ ] **Step 4: Hear it.** In the theatre or mGBA on a copy of a test save (never the user's own `.sav`), play one daemon's song from the INDEX with DEBUG's WATCH and GAME EVENTS. Do it once calm, and once after a fright (a DEBUG event that pushes afraid). Record both, and attach them with review sheets (`tools/reviewsheet.py`) to the PR.
- [ ] **Step 5: Commit** in both repositories.

## After this plan

- The DEBUG build's page of the eight moods (deferred by part 4) would let a tester set a mood and hear the song change at once. That is its own ticket.
- The body (later) can take tempo and energy from the same `SongPerf` to pace its movement, as the design's last row says.
