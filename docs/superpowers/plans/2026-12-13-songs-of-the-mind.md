# SONGS OF THE MIND: personality and mood perform a daemon's song -- Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A daemon's own song, as the app and the hub play it, is performed by who it is and how it feels: its nature (OCEAN) sets the voicing and the backing, and its mood sets the tempo, loudness, note length and groove. Every song made at the music door (SING, sleep sounds, REVERIE) is asked for in style words read from the same nature and mood, so every song a daemon makes sounds like the same daemon.

**Architecture:** One new MIND file, `server/src/psyche/songstyle.ts`, turns a `Nature` into a `SongStyle` (fixed: who the song is) and a `State` into a `Performance` (now: how it feels), and both into music words. It plays nothing (C-387). The mixer every platform shares, `server/src/shared/songmix.ts`, takes an optional `How` (a style per part and one performance) and lays the same approved notes out with it. Without a `How` it lays them out exactly as today, byte for byte. The hub reads `State` from ONE MIND part 3's `core.daemonState()` and sends the `How` with every song it hands the phone; the phone hosting alone works it out by the same routes.

**Tech Stack:** TypeScript (the companion server's `tsc` and `vitest`), the Expo app's sound files.

**Spec:** DAEMONS `docs/superpowers/specs/2026-12-10-songs-of-the-mind-design.md` (git's copy of the Claude Doc; all four calls decided by the user, 2026-12-12; "all designs approved", 2026-12-13). Built on ONE MIND (T-831): the core (part 1, merged), and part 3, the companion on the core (companion PR 57, DAEMONS PR 71), which brings `species.json`'s `nature` and `core.daemonState()`.

## Order, and what waits on what

- Tasks 1 and 2 need only the core's types, which are on `main`. They can be built and merged first.
- Tasks 3 to 5 need part 3's `daemonState()` and `nature`. The companion branch is stacked on part 3's branch until PR 57 merges, then rebased onto `main`.
- The game (its own song at play time) is part B, written after ONE MIND part 4 puts the mind in the game (below).

## Global Constraints

- **The approved notes never change** (decided 2026-12-12). In the own song, no pitch of the tune changes, no note is added to the tune, and no note is removed. Harmony and backing are added *under* it.
- **The hook.** A part's first seven notes keep their pitches, order and relative lengths. Tested.
- **The learning.** A note not yet learned (`sure < 1`) gets no harmony under it, and its candidates stay its candidates (`heardAt`'s). Mood may change its loudness and timing only. Tested.
- **The family.** Each part is voiced by its own form's nature. Mood is the singer's, the same over every part.
- **The key** stays the part's (`tonic`, `minor`). A harmony note is a diatonic step of that key.
- **Tempo moves at most 25%** either side of the written `bpm`, whatever the mood and nature. Tested over random States.
- **No `How`, no change.** `songVoicings(parts, shares)` and `voicePart(...)` without a `How` give the same `Voicing[]` as today. Tested against today's output.
- **MIND side** (C-387, C-428). `songstyle.ts` imports only `psyche/mind/types.ts`. It imports nothing from `machine/` and calls no model. It is named on the MIND side in `LAYOUT.md` in the same commit. `songmix.ts` (SHARED) imports `songstyle.ts`'s types only.
- **Phone-safe.** Every file the app reaches starts with the C-290 line and uses no `node:*`.
- **Never named on a screen.** The music words are for a music model and for the INDEX's DEVELOPER MODE palette window only. Every word is DRAFT, in comments that say so.
- **No personal data** goes to the music model: only music words, as today. This repository is public. DAEMONS is said DAY-mons.
- **Tests before every commit.** `npm test` and `npm run typecheck` in `server/` are clean except the test files known to fail on untouched `main` (name them in the PR). Commit messages cite T-831 and this plan.

## Numbers (all DRAFT, the user's to change)

**SongStyle**, from a form's `Nature` (and its line's first form's `Nature`, for the era):

| Field | Rule |
|---|---|
| `family` | the strongest trait by `\|value\|` (ties in O C E A N order), its end by sign; one of the ten, each named for its first genre: O `folk` / `jazz`, C `lo-fi` / `baroque`, E `chamber` / `pop`, A `punk` / `lullaby`, N `bossa nova` / `blues` (low / high). A nature of all zeros, where no trait leads, is `chamber`, the plainest |
| `colour` | the second strongest trait's family, the same way (none when it is 0) |
| `voices` | 1 when E ≤ -4; 2 (the tune and the bass, as today) from -3 to 3; 3 (a harmony line a diatonic third below the tune, on learned notes) when E ≥ 4 |
| `blend` | A / 10, -1..1. High: the harmony and bass sit close to the tune's loudness. Low: the tune stands out, the backing drops to 0.6 of its level |
| `backing` | by family: `held` (the bass as written: chamber, lullaby, bossa nova), `drone` (the part's tonic held under each phrase: folk), `broken` (each bass note as root, fifth, octave in even notes: baroque), `pulse` (each bass note repeated in eighths: pop, punk), `walk` (an approach note a step below each change of bass: jazz, lo-fi, blues) |
| `fullness` | (E + A) / 20, -1..1: the backing's level, 0.16 to 0.34 (today's 0.22 at 0) |
| `meter` | `strict` when C ≥ 3, `free` when C ≤ -3, else `even` (made songs' words only) |
| `form` | `developing` when O ≥ 3, `repeating` when O ≤ -3, else `verse and chorus` (made songs' words only) |
| `era` | from the line's first form's O: ≤ -5 `plainchant and early music`, -4..-2 `folk tradition`, -1..1 `classic`, 2..4 `modern`, ≥ 5 `electronic, music not yet named` |
| `complexity` | 0..3, `round(clamp((O + C) / 2 + 5, 0, 10) * 0.3)`: plain, lightly ornamented, ornamented, virtuosic (made songs only) |
| `bend` | how far mood moves it: `clamp(1 + N / 20 - C / 40, 0.5, 1.5)` |

**Performance**, from a `State` (its `seen = mood - base / 2`, as faces read it) and the singer's `SongStyle.bend`:

| Field | Rule |
|---|---|
| `tempo` | `push = (seen.excitement + seen.mad + seen.afraid) / 15 - (seen.sad + max(0, -seen.excitement)) / 10`; `tempo = 1 + 0.25 * clamp(push * bend, -1, 1)`. So 0.75..1.25, always |
| `level` | `clamp(1 + bend * (0.03 * (seen.mad + seen.excitement) - 0.03 * (seen.sad + seen.afraid)), 0.6, 1.3)` |
| `length` | the share of a note's length it sounds: 0.95 today; afraid ≥ 4 `0.55` (staccato); mad ≥ 4 `0.8` (accented); glad or companionship ≥ 4 `1.0` (legato). The strongest of these wins |
| `swing` | `clamp((seen.engagement + seen.excitement) / 20, 0, 0.33)`: the off-beat of each pair of backing eighths falls late by this share |
| `rubato` | `clamp(-(seen.engagement + seen.excitement) / 20, 0, 1)`: the backing's notes wander up to ±30 ms, seeded by the species, so the same State plays the same way |
| `drift` | RESTLESS / 10, 0..1: the tempo rises through the song by up to 8% more (still inside 25% in all) and each tune note starts up to 20 ms early |
| `tag` | the strongest `|seen|` of 3 or more: glad `euphoric`, sad `melancholic`, mad `furioso`, afraid `anxious`, excitement `triumphant`, companionship and belonging `warm`, engagement `focused`; a low end: glad `joyless`, companionship `lonely`, belonging `adrift`, engagement `listless`, excitement `flat`. None: `calm` |
| `marking` | from the tag: `furioso`, `pianissimo` (sad, afraid), `dolce` (warm), `brillante` (euphoric, triumphant), `con moto` (focused), `tranquillo` (calm), `morendo` (the low ends) |
| `timbre` | afraid `choppy`, mad `gritty`, sad `airy`, glad and companionship `warm`, else `clear` (made songs' words) |
| `valence` | `glad - sad` of seen, sign only: `bright`, `dark` or none (made songs' harmony words) |

**Setting**, given by the caller, never guessed: `sleeping`, `walking`, `training`, `battle`, `late at night`, or none.

## Review Focus

1. **The hook and the learning survive every How.** For each of 40 random species, 50 random States and every share in 0, 0.3, 0.7 and 1: the tune's pitches at each index equal today's, and a static note's candidates equal today's. Tested in Task 2.
2. **Tempo never passes 25%.** For 1,000 random States and natures (each mood -10..10, each trait -10..10, RESTLESS 0..10), `performanceOf(...).tempo × (1 + drift's most)` stays within 0.75..1.25. Tested in Task 1.
3. **Without a How, nothing changes.** `songVoicings` and `voicePart` with no `How` match a snapshot taken from `main` before the change, for ten species. Tested in Task 2.
4. **The staff stays in time.** `songTimes(parts, how)` gives the same note starts the mixer uses, so the INDEX's staves light the note that is sounding. Tested in Task 2.
5. **A species with no nature** (an old data file, or a placeholder) gets the all-zero nature's style and plays as today apart from mood. Nothing throws. Tested in Task 1.
6. **The music words carry nothing personal.** Every word `songWords` writes comes from fixed tables in `songstyle.ts`, never from a log, a name or a nickname. Tested in Task 1 by checking each word against the tables.

---

## File Structure

| File | After this plan |
|---|---|
| `server/src/psyche/songstyle.ts` | New (MIND): `styleOf`, `performanceOf`, `songWords`, `howOf`, and their types. |
| `server/src/shared/songmix.ts` | `voicePart`, `songVoicings` and `songTimes` take an optional `How`. |
| `app/sound/ownSong.ts` | `ownSongUri` and `songUri` take an optional `How`, and put it in the sound's cache name. |
| `server/src/machine/hermesmedia.ts` | Passes the `How` it is given to `songVoicings`. |
| `server/src/core.ts` | `songHow(store, now, who, species)`: the `How` for a daemon's song now. |
| `server/src/api.ts`, `server/src/routes.ts` | The song a phone is handed (a TRAIN's lesson, the INDEX's song, a command's song) carries `how`. |
| `app/damagotchi/LifeCard.tsx`, `app/shared/ui/staff.tsx`, `app/platform/commandsRun.ts` | Pass the `how` they are given. |
| `server/src/psyche/sing.ts` | `singAsk` is given the daemon's music words; the person's own style still wins. |
| `server/src/psyche/sleepsound.ts` | A sleep piece's words come from the nature and the State when the context has them. |
| `LAYOUT.md` | Names `songstyle.ts` on the MIND side. |

---

### Task 1: Who the song is, and how it feels now

**Files:**
- Create: `server/src/psyche/songstyle.ts`
- Modify: `LAYOUT.md`
- Test: `server/test/songstyle.test.ts`

**Interfaces:**
- Consumes: `Nature`, `Mood`, `State` from `psyche/mind/types.ts`.
- Produces:
  - `type Family` (the ten), `type Backing = "held" | "drone" | "broken" | "pulse" | "walk"`.
  - `type SongStyle = { family; colour; voices: 1 | 2 | 3; blend; backing; fullness; meter; form; era; complexity: 0 | 1 | 2 | 3; bend }`.
  - `type Performance = { tempo; level; length; swing; rubato; drift; tag; marking; timbre; valence: "bright" | "dark" | null }`.
  - `type How = { styles: SongStyle[]; perf: Performance; seed: number }`: a style per part, in the parts' order.
  - `styleOf(nature: Nature | null, first?: Nature | null): SongStyle`, by the table above.
  - `performanceOf(s: Pick<State, "mood" | "base" | "restless"> | null, style: SongStyle): Performance`. A null State is the calm performance: every field at its resting value, `tempo 1`, `level 1`, `length 0.95`.
  - `REST: Performance`, that calm performance.
  - `songWords(style: SongStyle, perf: Performance, setting?: Setting): string`: under 40 words, in this order: family coloured by colour (`"baroque, played plainly"`), era, meter and form, complexity, the voices and blend, the tag and marking, the tempo word (`slow`, `steady`, `quick` by `tempo`), timbre, valence, setting.
  - `howOf(forms: (Nature | null)[], first: Nature | null, s: State | null, seed: number): How`. The singer's style (the last form's) gives `bend`.
- [ ] **Step 1: Write the failing tests** in `songstyle.test.ts`:
  - `CODEMUSAI` as the design names it (`C 9, O -4`, others 0) is family `baroque`, colour `folk`. `ARTSAI` (`O 9, A 5`) is `jazz`, colour `lullaby`.
  - `E -6` gives one voice; `E 5` gives three; `E 0` gives two.
  - The all-zero nature and a null nature give the same style, and `styleOf(null)` does not throw.
  - `bend` is 1.5 at N 10, C -10, and 0.5 at N -10, C 10.
  - A null State gives `REST`.
  - Afraid 8 above a base of 0 gives `length 0.55`, tag `anxious`, marking `pianissimo`.
  - Review Focus 2: 1,000 random cases stay within 0.75..1.25 with drift.
  - Review Focus 6: every word `songWords` writes, split on commas, is in the file's fixed word tables.
- [ ] **Step 2: Run them.** `npx vitest run test/songstyle.test.ts`. Expected: FAIL, no module.
- [ ] **Step 3: Write `songstyle.ts`** with the C-290 line and a header naming T-831 and the spec. Name it on the MIND side in `LAYOUT.md`.
- [ ] **Step 4: Run them**, and `test/layout.test.ts`. Expected: PASS.
- [ ] **Step 5: Commit.**

### Task 2: The mixer performs it

**Files:**
- Modify: `server/src/shared/songmix.ts`
- Test: `server/test/songmix-how.test.ts` (new), with a snapshot of today's output taken before the change

**Interfaces:**
- Consumes: Task 1's `How`, `SongStyle`, `Performance` (types only).
- Produces:
  - `voicePart(part, share, t0, notes, tried = {}, style?: SongStyle, perf?: Performance, seed = 0)`. With a style and performance:
    - the beat is `60000 / (part.bpm * perf.tempo)`, rising by `drift` through the song;
    - a tune note sounds `perf.length` of its length (`ringBeats` still caps it), at `0.8 * perf.level`;
    - a learned note gets a harmony a diatonic third below when `style.voices === 3`, at `0.5 * perf.level`, closer to the tune as `blend` rises;
    - `voices === 1` drops the bass to a whisper (0.08), so the tune stands alone;
    - the bass is laid out by `style.backing`, at the `fullness` level, with `swing` and `rubato` on its even notes;
    - a static note (`sure < 1`) is laid as today (`twinkle`, or the tried note), timed and levelled by the performance and nothing more.
  - `songTimes(parts, how?)` and `songVoicings(parts, shares, how?)` pass each part its own `how.styles[i]` and the one `how.perf`.
  - `PART_GAP_MS` scales with `1 / perf.tempo`.
- [ ] **Step 1: Take the snapshot.** Before touching `songmix.ts`, write `songVoicings` for ten species (1, 2, 3, and seven across the types) at shares 0.4 and 1 into `test/__snapshots__/songmix-how.json`.
- [ ] **Step 2: Write the failing tests:**
  - Review Focus 3: no `How` matches the snapshot exactly.
  - Review Focus 1: the hook and the learning, as stated there.
  - `tempo 1.25` makes a part last 0.8 of its written length (within 1 ms a note).
  - `voices 3` adds one harmony note per learned tune note and none under a static note; each harmony note is in the part's key.
  - Each backing's bass notes are in the part's key, and `held` is today's bass.
  - Review Focus 4: `songTimes(parts, how).notes` equal the tune notes' `at` in `songVoicings(parts, shares, how)`.
- [ ] **Step 3: Run them.** Expected: FAIL.
- [ ] **Step 4: Change `songmix.ts`.** Keep every existing comment and its ticket ids.
- [ ] **Step 5: Run them**, then `npm test` and `npm run typecheck`. Expected: PASS, only the known failures.
- [ ] **Step 6: Commit.**

### Task 3: The hub hands every song its How

**Waits on:** ONE MIND part 3 (companion PR 57): `core.daemonState()` and `species.json`'s `nature`.

**Files:**
- Modify: `server/src/core.ts`, `server/src/api.ts`, `server/src/routes.ts`, `server/src/machine/hermesmedia.ts`
- Test: `server/test/songhow.test.ts` (new); the existing route tests of the lesson and the INDEX's song

**Interfaces:**
- Consumes: Task 1's `howOf`; part 3's `daemonState`; `songs.json`'s `songs[species]` (each part's form id is its species id) and `species.json`'s `nature`.
- Produces:
  - `core.songHow(store, now, who, species, shiny = false): How`. A part's style is its own form's nature; `first` is the line's first form's; the State is the daemon's now; the seed is `fnv("song-" + species)`.
  - The TRAIN lesson, the board's song, the INDEX's song (`/api/song` and its local route), and the commands' song each carry `how`.
  - `hermesmedia.ts` passes the `how` of the daemon it voices to `songVoicings`.
- [ ] **Step 1: Write the failing tests:**
  - `songHow` for species 3 has three styles, the first ROVERCUB's (species 1's nature), and a `perf` that is `REST` on a store with no log.
  - A `feed` an hour ago gives a `perf.tag` other than `calm`, or `REST` if the push is below 3 (assert whichever the core gives, read through `daemonState`).
  - The lesson route's answer has `how.styles.length === 1` and a `how.perf`.
  - A species missing from `species.json` gets the all-zero style, and the route answers.
- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Add `songHow` and the `how` field to each answer.** The phone hosting alone answers through the same `routes.ts`.
- [ ] **Step 4: Run them**, then `npm test` and `npm run typecheck`. Expected: PASS, only the known failures.
- [ ] **Step 5: Commit.**

### Task 4: The phone plays it

**Files:**
- Modify: `app/sound/ownSong.ts`, `app/damagotchi/LifeCard.tsx`, `app/shared/ui/staff.tsx`, `app/platform/commandsRun.ts`
- Test: the app's typecheck; `server/test/songmix-how.test.ts` covers the mixing

**Interfaces:**
- Produces: `ownSongUri(part, share, level, tried, how?)` and `songUri(parts, shares, level, pan, how?)`. The cache name gains `-h<hash>`, a hash of the `How` rounded to two places, so a new mood is a new sound and the same mood is the cached one.
- [ ] **Step 1:** Pass `how` through `ownSong.ts`, and from each caller from the answer it already reads. `staff.tsx` also passes it to `songTimes`, so its highlight keeps time.
- [ ] **Step 2:** Run the app's typecheck (`npx tsc --noEmit` in `app/`). Expected: clean apart from the known `expo/tsconfig.base` error.
- [ ] **Step 3: Commit.**

### Task 5: The music door asks in the daemon's words

**Files:**
- Modify: `server/src/psyche/sing.ts`, `server/src/psyche/sleepsound.ts`, `server/src/api.ts` (the calls)
- Test: `server/test/sing.test.ts`, `server/test/sleepsound.test.ts`

**Interfaces:**
- `singAsk(mode, persona, voice, request, styleGuide, daemonStyle = "")`: when `styleGuide` is empty, the daemon's words are the style it is asked to sing in (`In this style: <daemonStyle>`). When the person gave a style, theirs leads and the daemon's follow as `sung as you would: <daemonStyle>`. `readSong`'s fallback style is `daemonStyle` before `"gentle acoustic pop, warm voice"`.
- `SleepContext` gains `nature?: Nature | null` and `state?: Pick<State, "mood" | "base" | "restless"> | null`. When `state` is given, the mood words, the bpm (its `MOOD` row's, times `perf.tempo`, never above 66) and `minor` come from the State's tag instead of `moodBand`'s; `nature` adds the family and era to the room. `ALWAYS` (slow, soft, no drums, no vocals) still ends every sleep caption. The recipe's `key` bands the tag and the family, so a piece is remade only when its tag or family changes.
- `reverieRecipe` inherits this through `sleepRecipe`.
- `api.ts`: `sleepContextFor` adds `nature` and `daemonState(...)`; `sing()` adds `songWords(styleOf(nature), performanceOf(state), setting)`, where the setting is `late at night` between 22:00 and 05:00 in the hub's time, else none.
- [ ] **Step 1: Write the failing tests:**
  - `singAsk` with no style asks in the daemon's words; with the person's style, theirs comes first.
  - `sleepRecipe` with a sad State has `minor` and the words `melancholic`; with no `state` it is exactly today's recipe (same `key`, same caption).
  - A State with excitement 10 never gives a sleep bpm above 66.
- [ ] **Step 2: Run them.** Expected: FAIL.
- [ ] **Step 3: Change `sing.ts`, `sleepsound.ts` and the two calls in `api.ts`.**
- [ ] **Step 4: Run them**, then `npm test` and `npm run typecheck`. Expected: PASS, only the known failures.
- [ ] **Step 5: Commit.**

### Task 6: Hear it

- [ ] **Step 1:** Render one daemon's song four ways with `songVoicings` and `mixWav` on the harp, from a test store: calm, glad 8, afraid 8, and excitement 8 with RESTLESS 6. Write each WAV and its music words (`songWords`) next to it.
- [ ] **Step 2:** Render three species of different families (one `baroque`, one `jazz`, one `chamber`) at rest.
- [ ] **Step 3:** Attach the WAVs (converted to small MP3s if `ffmpeg` is there) and a short table of each one's `How` to the PR, so the user can listen before merging. Never use a person's data.

## After this plan

- **Part B, the game.** After ONE MIND part 4 puts the mind in the game: `gensongs.py` writes each species' `SongStyle` fields the GBA can play (voices, backing, fullness) into `daemon_songs.h`, and `daemon_song.c` reads tempo, volume and note length from the mind at play time. Its own plan, written then.
- **The Tiiny** gets `songstyle.ts` with its next `tools/copy_daemons.py` copy, and plays its own song through the same `songmix.ts`.
- **The individual nudge** (up to 1 point a trait, decided 2026-12-12) reaches the song for free once the mind carries it, since `songHow` reads the daemon's nature.
- **Dreams** (decided 2026-12-12) are designed in their own doc; a dream's music can use `songWords` when it is built.
- A Redmine ticket for this build: filed from a session on the tailnet (a cloud session cannot reach Redmine).
