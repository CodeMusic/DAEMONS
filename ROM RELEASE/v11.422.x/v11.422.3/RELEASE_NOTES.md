# DAEMONS v11.422.3 — release notes

*Released 2026-12-01 13:56 · built against the design bible v11.422*

- **Engine**: CodeMusic/pokefirered-daemons `5cf3abc13` (context-content)
- **Design**: CodeMusic/DAEMONS `99f7e7d0`

| ROM | edition | SHA-1 |
|---|---|---|
| `daemonsContent.gba` | CONTENT | `ade037b49991bcb0351827ccd82918af60821cc0` |
| `daemonsContext.gba` | CONTEXT | `436e163c16980cfa9782b6ee3dd05b77cc78c815` |
| `DEBUG/daemonsContent_debug.gba` | CONTENT (testing build) | `2d84d6ff086e88ca163bb8f0656a1d87c9e472b8` |
| `DEBUG/daemonsContext_debug.gba` | CONTEXT (testing build) | `a3a9a88a5dc319dfa6ad79dcd0a3ad6b5a01b071` |

## The engine since v11.422.2

- `5cf3abc13` T-657 batch 3: THREE ISLAND's islanders speak in pictures (64 lines; the bikers and PAXTON keep their words as visitors, the full-bag lines stay words, LONGCROSS drawn as the sea joined, westward); a 74th glyph, SPOON, for the spoon-bender (DAEMONS tools/genemojifont.py, port_t657.py). DRAFT
- `82cbbe109` README: the newest release is v11.422.2 (the islands answer in pictures; T-657)

## The design and tools since v11.422.2

- `99f7e7d0` T-657 batch 3: THREE ISLAND in pictures -- genemojifont draws SPOON (glyph 73), port_t657's three_island section; the drafts and the user's 2026-12-01 choices in docs/drafts/t657/ (engineGba 5cf3abc13). DRAFT
- `5900245c` T-614: which voice sings -- gensung's own-voice source (the daemon's companion recipe said whole to the Tiiny's voice design, cut into its syllables, a line's pitch for the ones it cannot measure) beside Kokoro (voices.mp3), and the user's first try, a Kokoro singer for each type (TYPE_SINGER, by_type.mp3, nine types). DRAFT
- `7cbe5a0d` QA: the Cardputer Zero's THRESHOLD, THE LITANY, THE SANCTUM and ROOMS (C-707; companion e8201b7c), the Tab5's THE SITES and EUDAIMONIA's board (C-708; d3909672), and its LIBRARY's MANUALS (C-137; 7694868f)
- `a6b027ae` QA: C-579 the Tab5 LIBRARY past its top; C-635 THE MEALS on a Pi board (companion ef8c0e07)
- `61e8af7a` QA: T-657 batches 1 and 2 -- the islands' emoji glyphs, ONE ISLAND, the GARDEN OF ECHOES and TWO ISLAND in pictures, drawn from the built ROMs (v11.422.1, v11.422.2; DRAFT)
- `9ac30f87` ROM release v11.422.2: T-657 batch 2 -- the GARDEN OF ECHOES and TWO ISLAND speak in pictures, and a MUSHROOM glyph (DRAFT)

## Patches

*Apply one to the ROM it names, in any BPS patcher (Rom Patcher JS works in a browser). Each checks the ROM's CRC and refuses the wrong one. Step by step, with every checksum: `ROM RELEASE/HOW_TO_PATCH.md`.*

| patch | apply it to | that ROM's SHA-1 | tested on |
|---|---|---|---|
| `PATCHES/DAEMONS CONTENT for FireRed 1.0.bps` | Pokemon FireRed (USA) 1.0 | `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTENT for FireRed Rev 1.bps` | Pokemon FireRed (USA, Europe) Rev 1 | `dd5945db9b930750cb39d00c84da8571feebf417` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen 1.0.bps` | Pokemon LeafGreen (USA) 1.0 | `574fa542ffebb14be69902d1d36f1ec0a4afd71e` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen Rev 1.bps` | Pokemon LeafGreen (USA, Europe) Rev 1 | `7862c67bdecbe21d1d69ce082ce34327e1c6ed5e` | pret's byte-identical rebuild |
