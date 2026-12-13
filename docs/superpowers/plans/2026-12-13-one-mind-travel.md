# ONE MIND, part 5: SEND and CALL HOME carry the mind -- Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A daemon's mind goes where it goes. Sent from the game, it arrives on the companion feeling what it felt in the game, faded to now. Called home, it arrives in the game feeling what it felt on the companion. One writer at a time: wherever the daemon is.

**Architecture:** All of it is in the companion (`daemons-companion server/`), on the bytes part 4 lays out. The save reader gains each daemon's compact mind (`Packed`) and the game's clock as of the save. **SEND:** the first time the companion sees a daemon AWAY, it unpacks that mind at the save's moment and keeps it as the daemon's *seed* (one small JSON setting a daemon). `mindfeed.ts`, which today replays the log from a mind born at the species' nature fourteen days back, starts from the seed instead when there is one. **CALL HOME:** when `syncSave` answers a daemon home (or finds one the game brought home), it packs the companion's mind at now into that daemon's record, as it already writes experience (C-45) and evolution (C-184), and lets the seed go.

**Tech Stack:** TypeScript (vitest), the companion's server and the phone hosting alone (C-111).

**Specs:** ONE MIND (`2026-12-09-one-mind-design.md`, "Travelling") and the adapters (`2026-12-09-mind-adapters-design.md`, "Who holds the pen", "Crossing over"). Tickets: T-831; the companion's C- for travel is filed on the tailnet (Redmine is out of reach from a cloud session).

**This is part 5 of 5.** It needs part 4's layout in the game (a save whose build knows it) and part 3's `mindfeed.ts` (PR 57).

## Global Constraints

- **The game's clock, worked out on this side the way the game works it** (`DaemonsFeelingsNow`, `src/daemons_time.c`): with the cartridge's clock (the record's CLOCK bit set), `(days since 2000-01-01 x 1440 + hour x 60 + minute) / 10` of the local time, mod 65536; on play time, `(hours x 60 + minutes) / 10` from the save. The stamp is that tick mod 2048. Unpacking also takes a lower bound when the companion knows one (the save's age).
- **Only a build that knows the layout is written to.** The format bit, and the save's build (the companion already reads it), say so; a save from an older build is read as before and never given a packed mind (adapters spec, "Old builds").
- **The seed is the only new thing stored**, and only while the daemon is AWAY (the user's choice for part 3: the mind is replayed, never stored). It holds the unpacked mind and the moment it was read, nothing personal.
- **What does not travel back** (spec): causes and the thought's why stay on the device for the daemon's next visit; fractions round to whole points. Drift goes both ways.
- Keep mind and machine apart (C-387): the seed and the packing live on the MIND side (`psyche/`), the save bytes on the game side (`game/save/`); neither imports `machine/`. `LAYOUT.md` names any new file.
- Public repository: nothing personal. New words are DRAFT (`// DRAFT (T-831)`); the one planned is the strongest cause's why for a seed, "from the game".
- `npm test` and `npm run typecheck` clean in `server/` (and `app/` where it imports a changed file) before every commit.

## Review Focus

1. **A daemon sent, then called home within minutes.** What it felt in the game comes back to the game, faded by the minutes, not reset. Tested end to end on a synthetic save.
2. **A save from a build before part 4.** Read and written exactly as today; no mind bytes touched.
3. **The GIFT bit, FEEBAS's bit, the SWAP marker.** Never changed by the packing. Tested.
4. **The clock bit is the other clock** (a save moved between a cartridge with a clock and one without). The seed reads as long gone: the species' nature, as the game reads it.
5. **A daemon away longer than the replay window.** The seed is older than fourteen days: the replay starts at the window as today, from the seed settled to then.

---

## File Structure

| File | After this plan |
|---|---|
| `server/src/game/save/reader.ts` | Each daemon read gains `mindBytes: Packed` (contest, filler, ribbons, flags) and the save's `gameTick(clock)`. |
| `server/src/game/save/writer.ts` | `syncSave` takes `minds: { personality, packed }[]` and writes each into a record home after this SYNC. |
| `server/src/psyche/mindseed.ts` | New (MIND). `seedFrom(packed, species, tick, now)`, `seedOf(store, p)`, the seed kept and let go. |
| `server/src/psyche/mindfeed.ts` | Replays from the seed when there is one. |
| `server/src/api.ts` (SYNC) | Seeds on first sight of an AWAY daemon; packs the mind of each one going home. |
| `LAYOUT.md` | `psyche/mindseed.ts` named on the MIND side. |

---

### Task 1: The reader

- [ ] `readDaemon` returns `mindBytes`: the six condition bytes, Substruct0's filler, the five ranks and `unusedRibbons` (all already decrypted there). Tested on the fixtures, old build and new.
- [ ] `gameTick(save, clock, now)`: the game's tick, by either clock, as above. Tested against the game's formula for a handful of dates and play times.

### Task 2: The seed (SEND)

- [ ] `mindseed.ts`: a daemon first seen AWAY (no seed, or a seed from an earlier time away) is unpacked with `mindUnpack(bytes, species, tick, savedAt, cfg, { clock, atLeastTicks })` and kept with `savedAt`. Its strongest feeling's cause is `{ kind: "game", why: "from the game" }` (DRAFT), so the portal has something to say.
- [ ] `mindfeed.ts`: when a seed exists, the replay starts from it at `savedAt` (or, older than the window, from it settled to the window's start), and only log rows after `savedAt` are pushed.
- [ ] Tests: a seed's moods read on the companion as they did in the game, faded to now; an hour later, faded on; a care event after it lands on top.

### Task 3: CALL HOME

- [ ] At SYNC, every daemon answered home (or brought home by the game, RECALLED) whose save knows the layout gets its mind at now packed with `mindPack(mind, now, gameTick, cfg, keep)`, `keep` read from its record (FEEBAS's bit, the GIFT's bit), written into its record with INIT and CLOCK set and its checksum made again, as C-45 does. Its seed is let go.
- [ ] Slow drift: the companion's replay already worked out drift from the time it spent at an extreme while away; that drift is what is packed. (A daemon that never leaves the game drifts by trauma only, as approved; a sampled drift for home daemons at each SYNC is left as a ticket.)
- [ ] Tests: a round trip, game to companion to game, keeps the whole moods and the drift; the GIFT and FEEBAS bits and the SWAP marker survive; an old build's save is not touched.

### Task 4: Shown, and checked

- [ ] The MIND portal of a daemon just sent shows its seed's moods. The site's signed-in mind page (when built) reads the same State.
- [ ] On a copy of a real save, with the part 4 ROM: send a daemon with strong moods, read it on the companion, call it home, open its SUMMARY page 4. A review sheet of both ends.
- [ ] CHANGELOG, the companion's `docs/PLAN.md` line for travel, LAYOUT.md.

## After this plan

ONE MIND's five parts are built. Left as tickets: slow drift for daemons that never leave the game, sampled at each SYNC; the Tiiny chatting with an AWAY daemon as itself (ONE MIND question 6).
