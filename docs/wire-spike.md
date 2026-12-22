# THE WIRE: a spike (T-621, 2026-11-24)

*Can a local model write what a person in the game says, with the line handed into the running game? And can what the
companion saw between plays reach the game, and what the game saw reach the companion?* **Yes, yes and yes,** with
one condition: something outside the cartridge has to be listening. A cartridge, an EZ-Flash and Delta on an iPhone
have nothing listening, so there the game says its written lines, which it does now.

Every in-game word below is **DRAFT**. Nothing here is personal: the companion's data reaches the game only as fable
(CLAUDE.md), and section 4 says how that is enforced.

## 1. NPC replies on demand: proved in the DEBUG build

### How it works

```
  the game (DEBUG ROM)                 the host (mGBA's Lua)               the bridge (Python)          the mind
  --------------------                 ---------------------               -------------------          --------
  gDaemonsWire.host  <-- "WIRE" -------  every frame, while the
                                         bridge is connected
  talk to the man   -> special DaemonsWire_Ask; waitstate
  state = ASKED      ---- ASK seq who map ----------------------------->  READ the player's name
                                                                           persona + town + time --->  one line
                                                                           check, wrap to 208px,  <---
                                                                           encode via charmap.txt
  gStringVar4  <---- write the bytes <-- SAY seq hex <-------------------
  state = ANSWERED   msgbox gStringVar4
```

- **The engine** (`engineGba/src/daemons_wire.c`, `include/daemons_wire.h`). It adds a 12-byte `gDaemonsWire` to the DEBUG
  build only. A release ROM has none: EWRAM is 99.75% full (engine.md 1), so the release build would need the
  heartbeat moved somewhere that already exists before this ships. The special `DaemonsWire_Ask`
  (waitstate) answers `VAR_RESULT` TRUE once a host has written a line into `gStringVar4`. It answers FALSE, and the
  script says its written line, when:
  - **no host**: no heartbeat at the moment of asking. This takes one frame, so a cartridge or Delta never waits.
  - **the host went away**: no heartbeat for 30 frames.
  - **the host gave up**: `WIRE_FAILED`.
  - **the host was too slow**: 20 seconds, which covers a cold model.

  The line goes into `gStringVar4`, the buffer the old toad already prints through, so it costs no new buffer.
- **The wired person**: BLANCHE's man by the road (`LOCALID_PALLET_FAT_MAN`), the one who wonders what the PORT is
  like from the inside. His script branches on `.if DAEMONS_DEBUG == 1` (trap 3), so the release ROM's script is the
  vanilla one, byte for byte.
- **The host** (`tools/wire_host.lua`, mGBA 0.10 or 0.11). It listens on 127.0.0.1:8891 and writes the heartbeat while a bridge is
  connected. When the game asks, it sends `ASK`. It answers `READ` with RAM, and writes `SAY`'s bytes and then the state,
  in that order.
- **The bridge** (`tools/wire_bridge.py`). It reads the build's symbols from the `.elf`, the town's name from the map's
  region map section, and the player's name from `gSaveBlock2Ptr`. It asks a local model, then **checks the line itself and never trusts the
  mind**:
  - a word the game never says (`BANNED`: the old creature word, the frightening word DAEMONS is taken for, AI,
    game, player) makes the line fail;
  - a character with no glyph makes it fail;
  - a line longer than two boxes of two 208px lines (measured with the engine's own glyph widths, `tools/fontwidth.py`)
    makes it fail.

  A failed line is asked for once more, then given up, and the game says the written line. Every ask is logged to
  `.theatre/wire.log.jsonl`. Ollama is the default mind; `--openai URL --key-env NAME` reaches the Tiiny or
  roverbyteseer's LiteLLM, and the paid mind is refused.

### Measured

*On this Mac (M2 Pro), the spike's model was Mistral-7B-Instruct v0.1 Q4_0 under Ollama.* It was chosen because it was
already on disk; it is not a recommendation. The Tiiny's Qwen3.5-9B / 3.6-35B-A3B are the real candidates; see the
next steps.

| | time |
|---|---|
| the model's first line, cold (loading 4.1 GB) | 14.5 s (13.3 s of it loading) |
| a line, warm (9 to 17 tokens) | **0.44 to 0.70 s** |
| a line through the bridge's checks, warm, first try good | 0.59 s |
| an ask the checks refused twice (too long), then gave up | 3.8 s, then the written line |
| **in the game**: talking to him, to the box opening | *see 1.1 below* |

*2 of 3 asks through the bridge came back usable on the first try.* An old 7B model ignores "at most 90 characters"
about a third of the time. The check catches it and the game says its own line. A newer instruction-tuned model, with
thinking off, should do better.

Lines it wrote, unedited:

> *Evening, RED. Just a curious man from the town, waiting to see what it's like inside the PORT. Nice to meet you.*
>
> *Hello there! It's nice to meet you. What brings you to Blanche Town tonight?*

They are generic. The persona is two sentences and the model is old, so this proves the plumbing, not the
writing. Writing them well is the "design fully later" the user asked for.

**The Tiiny, measured (T-632, 2026-12-06).** `wire_bridge.py --measure 30`: thirty asks in a row as the game makes
them, from roverbyteseer through its LiteLLM (`tiiny-35b`: Qwen3.6-35B-A3B, thinking off, no fallback).

| | Mistral-7B, this Mac (the spike) | **Qwen3.6-35B-A3B, the Tiiny** |
|---|---|---|
| a line through the bridge, warm | 0.44 to 0.70 s | **0.75 to 1.30 s, median 1.06, 90% within 1.17** |
| usable on the first try | 2 of 3 | **30 of 30** |
| asked twice, or the written line | 1 of 3 | **none** |

About half a second slower than the old model on the Mac, and never wrong. A second and a bit is about the time a
message box takes to open and print a short line, so a player waits for nothing they would notice. The lines stay in
the persona and on the subject (the PORT, the stillness, what it is like inside): *"Do the daemons in the PORT ever
miss the wind?"*, *"Do daemons dream, or do they just watch the night pass in the PORT?"*. Most still begin with
"Hello": that is the writing's job, not the plumbing's. **Qwen3.5-9B was not measured**: the Tiiny holds one model at
a time and had the 35B loaded, so `tiiny-9b` answered 404 "not loaded". Swapping it would evict the model other lanes
were using, so the 9B waits for a time it is loaded (T-774); the command above measures it with `--model tiiny-9b`.

### 1.1 In the running game

**Proved 2026-12-06, in the release ROM** (v11.423.1's CONTENT, in the playground). The host was the page itself: it
found EWRAM in EmulatorJS's wasm heap, wrote the heartbeat into `gSaveDataBuffer + 3968` every 4 ms, and on an ask
`fetch`ed a line from a small local server that called `wire_bridge.line_for` with **the Tiiny's Qwen3.6-35B-A3B**
(`tiiny-35b`, through LiteLLM on this Mac, thinking off), then wrote the checked bytes into `gStringVar4`. The man by
the road in BLANCHE said, unedited, wrapped across two boxes by the bridge:

> *Evening. Wonder what it feels like, trapped in the PORT like them daemons.*

| | time |
|---|---|
| the Tiiny's line through the bridge's checks, first try good (2 of 2) | 0.96 s, 1.30 s |
| **in the game**: the ask, to his box opening with the model's line | about 1.3 s |

The fixed-line run before it showed the other half: with no host, a stale heartbeat costs one short wait and then he
says his written line. Three things the run taught the bridge, now in it: LiteLLM's `tiiny-*` models fall back, at
the end of their chain, to a paid mind, so the bridge sends `disable_fallbacks` and refuses an answer from one; the
Tiiny's Qwen spends its tokens thinking unless `enable_thinking` is off; and a busy or absent mind (the Tiiny holds one
model at a time, and answered "not loaded" for the 9B) is a written line, never a crash. *Picture:
`qa/screenshots/2026-12-06/`, T-621, 13.*

### 1.2 The playground's host, as built (E-22, 2026-12-07)

`eudaimonia/site/wire.js`, loaded by the playground's page, with nothing to configure for a build:

- **Where the game's memory is.** The game's own heap begins EWRAM (`gHeap`, `ld_script.ld`), and `InitHeap` writes a
  block header there that nothing else looks like: the 0xA3A3 mark, a `prev` that is 0x02000000 itself, a `next` that
  is the block after it. The page looks through the core's heap for that, with 256 KB of room after it. Found at the
  third look, about two seconds after the game starts, in v11.423.2's CONTENT. Two matches (a copy, while a save state
  is written) and it waits.
- **Where this build keeps the handshake.** A release has no symbols beside it, so the page reads them out of the ROM:
  `daemons_wire.c`'s two functions hold `WIRE_HOST_MAGIC` in their literal pools beside the addresses they use.
  `gDaemonsWire` is the one EWRAM address the ROM names nowhere else (twice, each just before the magic). `gStringVar4`
  is named by the asking function alone, as is `gSpecialVar_LastTalked`; the host tells them apart at the ask, when the
  game has just written EOS into the first. Not certain, and it says `WIRE_FAILED` and writes nothing. All four of
  v11.423.2's ROMs read this way, and a test reads the newest release's each time.
- **The line.** The page posts who and where to its own server (`POST /wire/line`), which names the map as the hub
  wants it (the folder, and the town's name as the game prints it, from `engineGba` at that moment) and carries the ask
  to the hub's `POST /api/wire/line` (C-569) with the key the machine keeps. The page writes only glyphs, new lines and
  new boxes, and only while the game is still waiting on that same ask: a line that comes late is dropped.
- **When no line can be had** (no hub, the hub away, a refusal) the page says `WIRE_FAILED` and stops the heartbeat for
  a minute, so the next person answers at once with their written line, as on a cartridge.

*Checked in the browser, in the release ROM, against a stand-in for the hub, the game's ask made by hand:* the line was
in `gStringVar4` and the state `WIRE_ANSWERED` 0.32 s after the ask (0.3 s of it the stand-in's own wait). **Not yet
played to the man by the road against the real hub from this host**: that is the field test's.

### 1.3 RetroArch's host, as built (T-633, 2026-12-21)

`tools/wire_retroarch.py` is the Lua and the bridge in one program, over RetroArch's network commands. On a Pi:

1. In `retroarch.cfg`: `network_cmd_enable = "true"` (UDP 55355), with the mGBA core.
2. On a machine with the engine built: `python3 tools/wire_retroarch.py --pack .theatre/wire-pack.json`.
3. Copy the pack and `wire_retroarch.py`, `wire_bridge.py`, `fontwidth.py` to the Pi, and run
   `python3 wire_retroarch.py --from wire-pack.json --model <an Ollama model>`, or `--openai URL` for the mind mesh.

**The pack** stands in for the `.elf` and the engine, which a Pi has not got: each build's addresses under its ROM's
CRC32, the town names, the charmap, the glyph widths. RetroArch's `GET_STATUS` gives the CRC32 of the game it runs, asked
before every heartbeat, and nothing is written into a game the pack does not name. A new build needs a new pack. It is
made from the engine, so it stays out of git.

**RetroArch's command port is open to the whole network**, with no password, once it is on (1.14 binds 0.0.0.0): anyone
on it could write into the running game. A Pi that has it on needs UDP 55355 closed to the network.

**The heartbeat needs no counter, so the engine is unchanged.** The table below used to say RetroArch "cannot write every
frame". It answers every waiting command once a frame. And the game already asks for a change, not a value: it clears
`host` each time it sees it, and gives up after 30 frames without it coming back. Measured against v11.425.1's release
CONTENT, talking to the man by the road:

| host | the game waited | he said |
|---|---|---|
| none | 1 frame | his written line |
| gone, its last heartbeat still there | 31 frames, once; then 1 | his written line |
| a heartbeat every 0.1, 0.25 or 0.4 s | until the line came | **the host's line** |
| a heartbeat every 0.6 s | 37 frames | his written line |
| every 0.1 s, the game at five times its speed (290 frames a second) | until the line came | **the host's line** |
| every 0.25 s, at five times | 47 frames | his written line |
| the program itself, Qwen2.5-1.5B on this Mac's Ollama | 33 frames, then 17 | *"Hello, stranger. What brings you here?"*, *"Good evening, stranger."* |

So the host beats every 0.1 s, which leaves room for five times normal speed. Putting a counter where the magic is
would also break the playground's host, which finds the handshake in a ROM by that magic (1.2).

*Where this was run*: Debian 12's own packages (RetroArch 1.14, mGBA's core 0.10.1, arm64) in a container on
roverbyteseer. **Not on a Pi**: none was on the network.

**Small minds, measured for the words and not for the time.** Thirty asks each through the same checks
(`--measure 30`), on this Mac:

| | usable first time | says "how can I help you" | speaks of the PORT or the town |
|---|---|---|---|
| Qwen2.5-0.5B | 30 of 30 | **24 of 30** | 3 of 30 |
| Qwen2.5-1.5B | 30 of 30 | **9 of 30** | 2 of 30 |

*"Hello! How can I assist you today?"* fits the box and breaks no rule, so the checker passes it. The words of a mind
this small are worse than his written line. **The mind mesh is the better default**, and a Pi's own mind waits for either
a larger one or a prompt written for a small one. How long a line takes on a Pi is still unmeasured: `--measure 30` on
the Pi itself prints it.

### Where each player is, and what the host would be

| where the game runs | host | how | state |
|---|---|---|---|
| mGBA on a Mac or PC (0.10, 0.11) | `wire_host.lua` | Lua: `emu:write8`, sockets, a frame callback | **proved here** |
| the playground (`eudaimonia/`, EmulatorJS's mGBA core) | the page's JS (`site/wire.js`) | EWRAM is in the core's wasm heap; the page does what the Lua does and `fetch`es the line from the hub through its own server | **built** (E-22, 1.2 below) |
| RetroArch on a Pi (Game Hat, DAEMICOM) | `tools/wire_retroarch.py` | RetroArch's network commands, `READ_CORE_MEMORY` / `WRITE_CORE_MEMORY` over UDP 55355 (`network_cmd_enable`) | **built**, proved in RetroArch on arm64 Linux (T-633, 1.3 above); to try on the device |
| mGBA on a Pi | `wire_host.lua` unchanged | mGBA's Lua builds on Linux too | to try on the device |
| a real GBA, EZ-Flash, Delta | **none** | no host can reach the RAM | the written line, after one frame, as today |

**On a Pi the mind can be on the device.** A 0.5B to 1.5B model on a Pi 5's CPU, or the hub's AX630 hat. That was not
measured here: the `daemicom` and `hardware-books` sessions own that hardware. The mind mesh is the better default when
it can be reached: the bridge's `--openai` takes any local `/v1`.

## 2. The opt-in: an early person explains it and asks (design, DRAFT)

**THE LINEMAN**: a crow on BLANCHE's one telephone pole, mending a wire (every person is an animal). He is met
before the player leaves town, and talking to him is optional. He says:

> There's a wire runs out of this town. Nobody's found where it ends.\
> When it's connected, folk here can answer you in their own words, not just the ones they always say.\
> It only works if something's listening on the other end. Out where nothing listens, they'll say what they always said.\
> Shall I connect you?   **YES / NO**

- **YES**: *Connected. If you ever want it cut, it's under OPTIONS, the WIRE. Or come and find me.*
- **NO**: *Fair enough. If you change your mind, it's under OPTIONS, the WIRE. Or come and find me.*

Either answer says where the setting lives, as asked. The setting is a flag (`FLAG_WIRE_ON`, one of the 718 free) shown
as an OPTIONS row, **WIRE  OFF / ON**. It is OFF until the lineman or OPTIONS turns it on. The companion reads it on every
SYNC and never sends a thing to a game that has it OFF. Where the setting lives, and who asks, are the user's to choose
(tickets below).

## 3. Between plays: the companion's days, gamified, waiting for the next play

### The mailbox: two flash sectors that no save touches

**Measured, `src/save.c`**:

- **The save slots cannot hold it.** `SaveBlock1` has 152 B of slack and `SaveBlock2` 92 B. `PokemonStorage`'s last
  sector has 1,968 B free, but `HandleWriteSector` **zeroes the whole sector before every save**, so anything the
  companion put there would be wiped by the next save, read or not. Growing the struct to cover it costs that many
  bytes of EWRAM, which is not there.
- **Sectors 30 and 31 can.** They hold the **e-Reader's Trainer Tower data**, outside both save slots (sectors 0 to 27). A normal save
  never writes them. They are read and written whole, on demand, by `TryReadSpecialSaveSector` /
  `TryWriteSpecialSaveSector`, through `gSaveDataBuffer`, which already exists, so no new RAM is needed. Each holds
  3,964 bytes after its sentinel. The only reader in the game is `ReadTrainerTowerAndValidate` (`trainer_tower.c`). It
  validates a checksum and falls back to the ROM's own Trainer Tower when that fails. DAEMONS has no e-Reader, so that
  function should simply return FALSE, and the two sectors are ours.

**Proposed layout** (little-endian, after the 4-byte sentinel; format 1):

| sector | | bytes | what |
|---|---|---|---|
| **30, THE INBOX** (companion writes, game reads) | header | 16 | `u16 format`, `u16 batch` (the companion's count), `u32 writtenDay` (days since 2000), `u16 count`, `u16 bodyLength`, `u32 checksum` (the body, as `CalculateChecksum`) |
| | entries | up to 3,948 | each: `u8 kind` (a LINE for a person, a RUMOUR on a sign, a NOTEBOOK page, a GIFT), `u8 nightsAgo`, `u16 who` (map group, map num) or a role, `u8 localId`, `u8 length`, then the words, **already encoded and wrapped by the companion's checker** (charmap bytes, `\n`, `\p`, EOS) |
| **31, THE OUTBOX** (game writes, companion reads) | header | 12 | `u16 format`, `u16 batchRead` (**the ack**: the inbox batch the player has received), `u32 playedMinutes` at the last write, `u16 count`, `u16 checksum` |
| | events | 8 each, a ring of about 490 | `u8 kind`, `u8 arg`, `u16 mapId`, `u32 playedMinutes`: what the save does *not* already say (talked to a wired person, read a dispatch, called out on the telephone, chose YES or NO with the lineman) |

*Most of what the player did needs no outbox.* The companion already reads the party, the boxes, the NOTEBOOK, the
stats and the progress from the save on every SYNC (`server/src/game/save/`). It can diff two SYNCs to learn what
changed. The outbox carries only what leaves no trace in the save.

### As built (T-630, T-628; 2026-12-06)

**THE MAILBOX is in the game, format 1, in every build** (`src/daemons_mailbox.c`, no new RAM: it reads and writes
through `gSaveDataBuffer`). The layout is the one proposed above, with these details fixed:

- **The inbox's checksum** is the sum, mod 2^32, of the body's little-endian u32 words, the last one zero-padded. The
  **outbox's** is the same sum over its kept events, folded to 16 bits as `save.c` folds its own (`sum + (sum >> 16)`).
- **The outbox's `count`** is every event ever written (capped at 65,535). The ring holds the last 494, event *i* at
  slot `i % 494`. Its `mapId` is `mapGroup << 8 | mapNum`. Events: **1 LISTENED** (arg: how many were played), **2
  CALLED OUT**.
- **What the telephone says**: kinds 1 to 3 (LINE, RUMOUR, PAGE) are played as words. A GIFT is passed over until a
  ticket gives it something to do. An entry whose words hold any control code but a new line, a new box or a scroll
  is refused whole, so a mailbox cannot play a sound, change a colour or expand a placeholder.
- **"New"** means the inbox's `batch` differs from the outbox's `batchRead`. Heard once, a batch is not played again.
- **The e-Reader** can no longer write sectors 30 and 31 (`CEReaderTool_SaveTrainerTower` refuses), and
  `ReadTrainerTowerAndValidate` already answered FALSE, so the Trainer Tower uses the ROM's floors as before.

**THE TELEPHONE** (the user's choice, 2026-11-30) is a black desk telephone on the table in the player's house in
BLANCHE. With THE WIRE off it has no tone. On, it plays every new message ("From last night:", "From 4 nights ago:",
then the words), writes the ack, and asks *Call out down the line?* YES writes CALLED OUT to the outbox, sets
`FLAG_WIRE_CALLING` (DAEMONS 0x334) for the companion's SYNC to see and clear, and offers to save.

**`tools/wire_mailbox.py`** writes an inbox into a copy of a save and reads both sectors back: the reference for the
hub's SYNC (C-569) and the field test's way of putting messages on the line without a companion. Played in the
built DEBUG ROM in the browser playground: no tone, two messages, the ack and the call in the outbox (read back with
the tool, both checksums good), nothing new, and hanging up.

### How it enters the game

Two options, both on the mailbox. The user chooses which (tickets below):

- **The telephone** (the user's own image: the Matrix's phone). A telephone in the player's house. Picking it up reads
  the inbox: *"Three messages, from the nights you were away."* They are played, or handed to the people they belong
  to (the man by the road now has something to say about the night it rained). The game writes the ack to the outbox.
  **Calling out** sets `FLAG_WIRE_CALLING` and asks the player to save. The companion's next SYNC sees the flag (as it
  sees AWAY's ASKED today, T-358), opens SEND / RECEIVE in the app, and clears the flag when it is answered. *This is
  the AWAY pattern exactly, so the companion has the machinery already.*
- **On Continue**: the inbox is read at load and a recap card says what is waiting. It is simpler, and less of a
  thing to find.

**Flash writes on real hardware.** The outbox write is a sector program, like a normal save, so it works on a
cartridge,
on an EZ-Flash (whose save is the whole 128 KB flash image) and in Delta. The inbox is read the same way. **This half
of THE WIRE needs no host at all**: it reaches a cartridge through the save file the companion already syncs.

### The nightly job, and where it runs

```
  companion data (opted-in kinds only)  ->  the hub, nightly  ->  the mind (the Tiiny, through roverbyteseer's LiteLLM)
  dreams (the store's journal, already      collects since the       "make these into small events in BLANCHE;
  written nightly), goals and what was      last batch               fable only, no names"
  done, steps, places                          |                              |
                                                v                              v
                                     THE CHECKER (shared with the bridge): banned words, no glyph, too wide,
                                     and the privacy pass (section 4)  ->  the queue: unread, kept until the next SYNC
                                                |
                                     SYNC  ->  inbox sector 30 written (a backup kept first, as writer.ts does)
                                               outbox sector 31 read: the ack drops the delivered batch from the queue
```

*Unseen periods accumulate*: the queue keeps every night's events, each stamped `nightsAgo`, up to what fits (about 25
lines of 150 bytes). Older nights are merged into one ("while you were away for a fortnight...") rather than dropped.

### The companion's endpoints (proposed; the hub's API, behind its token)

| endpoint | what |
|---|---|
| `GET /api/wire/settings`, `PUT` | which kinds may be gamified (dreams, goals, steps, places, chats: **each opt-in, all off until chosen**), mirrored with the game's `FLAG_WIRE_ON` on SYNC |
| `POST /api/wire/line` | **the on-demand line** for a host that is not a Mac: `{edition, map, localId, name, context}` → `{text, bytes}` or `{fail}`. The same persona table and checker as `wire_bridge.py`, moved to the hub so the browser, a Pi and mGBA share one mind and one checker |
| `GET /api/wire/queue` | the dispatches waiting, as the app's preview ("the game will hear about these") |
| `POST /api/wire/night` | the nightly job's run (the hub's scheduler, or THE HANDS); idempotent per night |
| SYNC (existing) | gains: write the inbox, read the outbox, apply the ack, read `FLAG_WIRE_CALLING` |

## 4. What could go wrong, and the rule for each

- **The thesis, and the four secrets** (CLAUDE.md). A model cannot be trusted not to say them. *So generated words
  go only to people whose lines carry no plot, never into a story scene, a sign the story needs, or the INDEX.* The
  checker refuses any line matching `docs/private/secrets_patterns.txt` where that file exists. Story-critical people
  are never wired.
- **The user's private material.** Dreams and goals are personal. *The nightly prompt gets kinds and shapes, not
  text*, for example "a broken night; three goals done; a long walk", unless a kind is opted in as "words too". The
  checker refuses names from a deny-list kept in `docs/private/`. The output is fable, which is the rule the game
  already keeps.
- **A save written wrong.** The inbox is not in a save slot, so a bad inbox cannot corrupt the game. The checksum
  fails and the telephone says the line is quiet. The companion keeps a backup before every write, as it does today.
- **Determinism.** A generated line differs every play, so the AI playtester and the theatre's `says` checks run
  with the host off: the written lines, as on a cartridge.
- **Cost.** Local minds only. The bridge refuses the paid one, as `airun.sh` does.

## 5. Next steps, and the tickets

**Waiting on the user** (asked in Redmine, multiple choice): **T-626** who asks (the lineman recommended), **T-627**
where the setting lives (OPTIONS, mirrored in the app), **T-628** how the nights reach the game (the telephone),
**T-629** which data may be gamified (all off until chosen; shapes, never words).

**Decided, whatever is chosen:**

1. **T-631: the heartbeat in a release build.** The 12-byte struct fits in the 644 B of EWRAM left, but every byte
   there is contested. Better: put the handshake in a struct that already exists, for example a corner of
   `gStringVar4`'s 1,000 bytes, which nothing holds across a frame, or promote the debug struct when the feature ships.
   **Built 2026-12-06**: `gDaemonsWire` is now the unused 116-byte footer of `gSaveDataBuffer` (`struct SaveSector
   .unused`), in every build, at no cost: nothing reads it back, and a save zeroes it before writing it as padding.
   A host finds it at `gSaveDataBuffer + 3968`, which `wire_bridge.py` works out when the .elf names no `gDaemonsWire`.
   A load can bring back an old heartbeat from a save made while a host ran; the game clears it at the first ask and
   waits half a second for it to return, once. BLANCHE's man by the road is wired in every build. **Proved in the
   release ROM** in the playground: a host in the page (found EWRAM in the core's heap from a known line in
   `gStringVar4`, wrote the heartbeat every 4 ms, answered the ask) put its line in his mouth; with the host gone he
   said his written line. That host is E-22's first sketch; its second run fetched a model's line from the Tiiny and proved T-621 (1.1).
2. **C-569: the hub's `POST /api/wire/line` and the nightly job**, with the shared checker and the persona table
   moved out of the bridge.
3. **E-22: the playground's host**: EmulatorJS's heap, the same handshake, `fetch` to the hub. **Built 2026-12-07**
   (1.2 above).
4. **T-630: THE MAILBOX**: `ReadTrainerTowerAndValidate` returns FALSE, the inbox and outbox formats, the game's reader.
5. **T-633: a Pi**: RetroArch's network commands as the host. **Built 2026-12-21** (1.3 above): no counter was needed. A
   model's time on the Pi itself is still to measure.
6. **T-632: the Tiiny measured against this Mac's number**: done 2026-12-06 for the 35B (1 above: median 1.06 s,
   30 of 30 usable first time); the 9B is T-774. Thinking off, through chat completions (engineAi's `mind.js` found
   thinking cost 15 to 73 s a line on the Responses API).
