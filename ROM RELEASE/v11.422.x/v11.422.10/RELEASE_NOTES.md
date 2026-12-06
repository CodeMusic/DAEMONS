# DAEMONS v11.422.10 — release notes

*Released 2026-12-05 21:57 · built against the design bible v11.422*

- **Engine**: CodeMusic/pokefirered-daemons `355c838fa` (context-content)
- **Design**: CodeMusic/DAEMONS `7ce1d879`

| ROM | edition | SHA-1 |
|---|---|---|
| `daemonsContent.gba` | CONTENT | `6a596bb190b81d75697f52ec2e78358f1db3717c` |
| `daemonsContext.gba` | CONTEXT | `639e0c470dea5a9e4baa5d3d272082a332a471d1` |
| `DEBUG/daemonsContent_debug.gba` | CONTENT (testing build) | `bc22601518d4c7bc50094ace1b9a24fa530db591` |
| `DEBUG/daemonsContext_debug.gba` | CONTEXT (testing build) | `f1d63a77f4dea17df027f75cbe6bb5d199498541` |

## The engine since v11.422.9

- `355c838fa` T-627: THE WIRE's row in OPTIONS, OFF / ON, and a wired person asks a host only while it is ON (DRAFT)
- `a3ab7ee5e` T-626: THE LINEMAN, a crow on BLANCHE's telephone pole, asks the player to connect THE WIRE (DRAFT)
- `562486f7d` Merge THE WIRE's spike (T-621, origin/t621-wire): DEBUG only, the release ROM's script vanilla's
- `f52eb8412` README: the newest release is v11.422.9 (PARALLAX placed; T-657)
- `3adf6565a` T-621 (spike, DEBUG only): THE WIRE -- gDaemonsWire's handshake and special DaemonsWire_Ask (waitstate): a host outside the cartridge writes a heartbeat; talking to BLANCHE's man by the road, the game asks, the host writes a model's line into gStringVar4, and with no host (a cartridge, Delta) or a slow or failed one he says his written line. The release ROM's script is vanilla's (.if DAEMONS_DEBUG), its special answers FALSE at once. Compiled both ways; the full build waits on disk space. docs/wire-spike.md

## The design and tools since v11.422.9

- `7ce1d879` Tickets: the mirror after T-626 and T-627 closed, with C-755 (T-581)
- `1bc60c32` T-627: the manual's OPTION row names the WIRE, and what it does (T-756)
- `c8e1ec60` T-626: tools/genlineman.py draws THE LINEMAN, a crow on BLANCHE's pole, and registers his sprite (DRAFT); a playground-build launch entry for checking a build in the browser
- `a262515f` TODO mirror: brought current from Redmine (T-759, T-760 closed)
- `488f9ee6` TODO mirror: brought current from Redmine (T-759, T-760)
- `43bc90b6` T-50: the second play-through, read -- 300 turns on the hub's mind, three naming screens in three turns, eleven entries and none about a line
- `5c7b6a3f` T-621: THE WIRE spike -- docs/wire-spike.md (a local model writes an NPC's line into the running game: the handshake, the mGBA host, the bridge and its checker, 0.44-0.70 s a line warm on this Mac; the opt-in person, DRAFT; between plays through flash sectors 30-31, the e-Reader's, which no save touches; the hub's endpoints; the risks), tools/wire_host.lua and tools/wire_bridge.py (engine 3adf6565a)
- `3ab45f3a` TODO mirror: brought current from Redmine (C-752, C-753)
- `feea09a0` C-742: the Claude project's instructions made self-contained, since the project does not otherwise know DAEMONS (the user, 2026-12-05)
- `17b153d9` C-742: the README names the HOARD's four conjurings as they are today
- `d7097cd3` C-742: THE MIND'S MAP -- the context files for a Claude project that settles the companion's code architecture as a brain before C-518 moves anything: the two hemispheres and the corpus callosum, the three brains and override, cross-talk and every crossing between senses in the code, THE BRAIN as built, and the project's name, description and instructions (DRAFT)
- `d1ea2955` Merge pull request #23 from CodeMusic/books/cardputer-review-2026-12-04
- `c144cfb4` Merge pull request #22 from CodeMusic/books/watch-review-2026-12-04
- `5c9ee8f2` Merge pull request #16 from CodeMusic/books/companion-review-2026-12-04
- `225c210e` Tickets: the mirror, with T-704 closed (T-581)
- `2b293905` Merge pull request #26 from CodeMusic/docs/repo-docs-review-2026-12-04
- `0839bef7` Merge pull request #9 from CodeMusic/books/main-manual-review-2026-12-04
- `8293ed70` Tickets nightly 2026-12-05: the Redmine export (T-581)
- `c05f28d1` README and wiki: the newest release is v11.422.9 (PARALLAX placed; T-657)
- `7b91a93c` ROM release v11.422.9: PARALLAX placed, both ways of speaking heard (T-657 built)
- `2bb89c11` Merge origin/main into the player's manual review: keep main's "Two ways of speaking" (T-657)
- `5c3c26a5` Repo docs: the page counts of the three books the review reprinted longer (THE COMPANION 93, THE WATCH 28, THE CARDPUTERS 27)
- `440e951b` Repo docs: the docs table's missing books, drifted counts, stale wiki lines, broken anchor (books review)
- `e31979ff` THE CARDPUTERS: the Zero starts in DAEMONS, THE THRESHOLD, MESH at 915, the SANCTUM (books review)
- `ff0c9dca` THE WATCH: eight tiles, its song, the shelf, household, battle, card updates (books review)
- `c10bd28d` THE COMPANION: THE AETHER's pages, STORYBOOK, the summon, DREAMS, PERSPECTIVE, THE VAULT (books review)
- `ac159a0f` Player's manual: no ticket id in the reader's text
- `cb66773c` Player's manual: THE SPELL LEFT RUNNING is on the companion's LIBRARY shelf now (C-474, closed)
- `bcdcf859` Player's manual: pictures for words, the Cardputer Zero, one save, the GUIDE's count (books review)

## Patches

*Apply one to the ROM it names, in any BPS patcher (Rom Patcher JS works in a browser). Each checks the ROM's CRC and refuses the wrong one. Step by step, with every checksum: `ROM RELEASE/HOW_TO_PATCH.md`.*

| patch | apply it to | that ROM's SHA-1 | tested on |
|---|---|---|---|
| `PATCHES/DAEMONS CONTENT for FireRed 1.0.bps` | Pokemon FireRed (USA) 1.0 | `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTENT for FireRed Rev 1.bps` | Pokemon FireRed (USA, Europe) Rev 1 | `dd5945db9b930750cb39d00c84da8571feebf417` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen 1.0.bps` | Pokemon LeafGreen (USA) 1.0 | `574fa542ffebb14be69902d1d36f1ec0a4afd71e` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen Rev 1.bps` | Pokemon LeafGreen (USA, Europe) Rev 1 | `7862c67bdecbe21d1d69ce082ce34327e1c6ed5e` | pret's byte-identical rebuild |
