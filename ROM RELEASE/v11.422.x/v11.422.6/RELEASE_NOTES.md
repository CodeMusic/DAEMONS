# DAEMONS v11.422.6 — release notes

*Released 2026-12-04 18:58 · built against the design bible v11.422*

- **Engine**: CodeMusic/pokefirered-daemons `4d00d1409` (context-content)
- **Design**: CodeMusic/DAEMONS `b09a0c34`

| ROM | edition | SHA-1 |
|---|---|---|
| `daemonsContent.gba` | CONTENT | `58b61b93f53088f1f1a4ec34a5735fc2009fe814` |
| `daemonsContext.gba` | CONTEXT | `4c3fd3b6b25eabdb48b9672b91358bdbddf03c11` |
| `DEBUG/daemonsContent_debug.gba` | CONTENT (testing build) | `2912ea634db56ee2d95646fcf913563d19d88bf0` |
| `DEBUG/daemonsContext_debug.gba` | CONTEXT (testing build) | `b56076d2b7d2df569a3a3ed9e85960af9ea278d6` |

## The engine since v11.422.5

- `4d00d1409` T-657 batch 6: SIX ISLAND's islanders speak in pictures (130 lines: the town, the mart, the Center, GREEN PATH's JACLYN, OUTCAST ISLAND's swimmers and the twins AVA and GEB, RUIN VALLEY's five, THE SAME BUSH's twelve, WATER PATH's seven and MIU and MIA, the girl who measures DRIVE and her neighbour, and eighteen rematch intros); AL, a CORPUS grunt and GIDEON keep their words as visitors; the doctrine's scientist stays words, asked; no new glyph (DAEMONS tools/port_t657.py, speech6.json). DRAFT
- `2349add32` README: the newest release is v11.422.5 (FIVE ISLAND in pictures; T-657)

## The design and tools since v11.422.5

- `b09a0c34` QA: T-657 batch 6 (SIX ISLAND in pictures), twelve sheets
- `a41416e9` T-657 batch 6: SIX ISLAND in pictures, DRAFT -- speech6.json (130 lines in pictures; 6 visitors', the doctrine's 8 (asked) and 1 no-room line in words; widest 91px) and the README's Batch 6; port_t657.py reads its six_island section and measures {STR_VAR_3}
- `876f5737` README and wiki: the newest release is v11.422.5 (FIVE ISLAND in pictures; T-657)
- `8f4f74d2` ROM release v11.422.5: T-657 batch 5, FIVE ISLAND in pictures; T-613, GROWTH's twelve hidden choruses
- `e23260e3` QA: T-613, GROWTH's choruses on the ROVERCUB line's sheet (DRAFT)
- `edb446cc` Tickets: the mirror brought current (T-581), with T-613's chorus note

## Patches

*Apply one to the ROM it names, in any BPS patcher (Rom Patcher JS works in a browser). Each checks the ROM's CRC and refuses the wrong one. Step by step, with every checksum: `ROM RELEASE/HOW_TO_PATCH.md`.*

| patch | apply it to | that ROM's SHA-1 | tested on |
|---|---|---|---|
| `PATCHES/DAEMONS CONTENT for FireRed 1.0.bps` | Pokemon FireRed (USA) 1.0 | `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTENT for FireRed Rev 1.bps` | Pokemon FireRed (USA, Europe) Rev 1 | `dd5945db9b930750cb39d00c84da8571feebf417` | a real cart, dumped |
| `PATCHES/DAEMONS CONTEXT for LeafGreen 1.0.bps` | Pokemon LeafGreen (USA) 1.0 | `574fa542ffebb14be69902d1d36f1ec0a4afd71e` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen Rev 1.bps` | Pokemon LeafGreen (USA, Europe) Rev 1 | `7862c67bdecbe21d1d69ce082ce34327e1c6ed5e` | a real cart, dumped |
