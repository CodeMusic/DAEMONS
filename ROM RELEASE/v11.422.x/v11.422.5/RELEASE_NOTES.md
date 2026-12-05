# DAEMONS v11.422.5 — release notes

*Released 2026-12-04 18:42 · built against the design bible v11.422*

- **Engine**: CodeMusic/pokefirered-daemons `bafbbf618` (context-content)
- **Design**: CodeMusic/DAEMONS `d90269b4`

| ROM | edition | SHA-1 |
|---|---|---|
| `daemonsContent.gba` | CONTENT | `945859876ec0ba9db4ffa4b2936ff5357550df95` |
| `daemonsContext.gba` | CONTEXT | `0a28ed82d947ddac20d896b7bf6caf977a632b12` |
| `DEBUG/daemonsContent_debug.gba` | CONTENT (testing build) | `ce5f4ebdb96fb139e92b1382f26531c37303d0f9` |
| `DEBUG/daemonsContext_debug.gba` | CONTEXT (testing build) | `fa5dfb1ba50aa9b61849e537ef8ba779daa856b3` |

## The engine since v11.422.4

- `bafbbf618` T-613: the hidden chorus for GROWTH's twelve lines, its words a syllable a note of the line's cry (ROVERBYTE, BADSEED, TARPIT, ENSEMBLE, CURRICULUM, GOLDSET, ABANDON, QUOTA, CANOPY, POLICY, CHECKMATE, ZEROSHOT; DAEMONS docs/quotations.md THE CHORUSES, tools/gensongs.py). DRAFT
- `47e648781` T-657 batch 5: FIVE ISLAND's islanders speak in pictures (88 lines: the town, the drawer and the MEADOW's owner, the LOST CAVE's three, the Center, the EGG man and ALIZE, the BIRD BROTHERS and TECTONIX's mourner, RESORT GORGEOUS's seven, ERMINE, SELPHY and her butler, and eleven rematch intros); TEAM CORPUS, GIDEON, TY and SCORN keep their words as visitors, the three no-room lines stay words; no new glyph (DAEMONS tools/port_t657.py, speech5.json). DRAFT
- `f44dddbdd` README: the newest release is v11.422.4 (FOUR ISLAND in pictures; T-657)

## The design and tools since v11.422.4

- `d90269b4` T-613: THE CHORUSES -- genverses reads each line's hidden chorus from docs/quotations.md (a **CHORUS FINAL** line, a syllable a note of the line's cry, one 208px line), and GROWTH's twelve drafted; genverses --choruses TYPE renders a type's lines sung whole (audio/drafts/t613_choruses/growth.mp3, a sheet a line). engineGba bafbbf618, companion b9d98fe5. DRAFT
- `0df63bda` T-657 batch 4: PHLEGMATIC keeps her words, the user's answer of 2026-12-04 ("Words, as a visitor"); speech4.json and README record it, nothing in the ROM changes
- `78c9e958` QA: T-657 batch 5 (FIVE ISLAND in pictures), nine sheets
- `2611b6c3` Tickets: the TODO mirror from Redmine
- `77232b9c` T-657 batch 5: FIVE ISLAND in pictures, DRAFT -- speech5.json (88 lines in pictures, 35 visitors' and 3 no-room lines in words, every line measured, widest 104px) and the README's Batch 5; port_t657.py reads its five_island section
- `a61e5c5b` Merge pull request #8 from CodeMusic/claude/dashboard-presence-4d99b2
- `ad975ddd` Merge origin/main into E-48's branch: today's QA pictures kept together, E-48's renumbered 6 to 9 after main's 1 to 5
- `98994f68` QA: T-657 batch 4 (FOUR ISLAND in pictures) and T-692 (CRYSTAL CLEAR), v11.422.4
- `bae755ad` README and wiki: the newest release is v11.422.4 (FOUR ISLAND in pictures; T-657)
- `6532684e` ROM release v11.422.4: T-657 batch 4, FOUR ISLAND in pictures; T-692, CRYSTAL CLEAR in the aide's lines
- `f9fb2cff` E-48: a session's heartbeat to EUDAIMONIA (tools/presence_beat.py), run by hooks in the project's .claude/settings.json

## Patches

*Apply one to the ROM it names, in any BPS patcher (Rom Patcher JS works in a browser). Each checks the ROM's CRC and refuses the wrong one. Step by step, with every checksum: `ROM RELEASE/HOW_TO_PATCH.md`.*

| patch | apply it to | that ROM's SHA-1 | tested on |
|---|---|---|---|
| `PATCHES/DAEMONS CONTENT for FireRed 1.0.bps` | Pokemon FireRed (USA) 1.0 | `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTENT for FireRed Rev 1.bps` | Pokemon FireRed (USA, Europe) Rev 1 | `dd5945db9b930750cb39d00c84da8571feebf417` | a real cart, dumped |
| `PATCHES/DAEMONS CONTEXT for LeafGreen 1.0.bps` | Pokemon LeafGreen (USA) 1.0 | `574fa542ffebb14be69902d1d36f1ec0a4afd71e` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen Rev 1.bps` | Pokemon LeafGreen (USA, Europe) Rev 1 | `7862c67bdecbe21d1d69ce082ce34327e1c6ed5e` | a real cart, dumped |
