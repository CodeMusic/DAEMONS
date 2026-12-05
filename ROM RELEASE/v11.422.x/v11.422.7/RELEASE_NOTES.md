# DAEMONS v11.422.7 — release notes

*Released 2026-12-04 22:06 · built against the design bible v11.422*

- **Engine**: CodeMusic/pokefirered-daemons `e6fba067f` (context-content)
- **Design**: CodeMusic/DAEMONS `bc8b8157`

| ROM | edition | SHA-1 |
|---|---|---|
| `daemonsContent.gba` | CONTENT | `107a09cefbe0ebd2428d85b8383bd4f19b31910d` |
| `daemonsContext.gba` | CONTEXT | `f66c82474adbf972e8295f8955bb5799b7f5f2c6` |
| `DEBUG/daemonsContent_debug.gba` | CONTENT (testing build) | `54c881f7e92fda60f4621e9aa12315037a7878f9` |
| `DEBUG/daemonsContext_debug.gba` | CONTEXT (testing build) | `791ba34aac552de00cf2ed9d34f33ed0cb7e8c7c` |

## The engine since v11.422.6

- `e6fba067f` T-613: the hidden choruses for the other 134 lines, every type's in its style, each a syllable a note of its line's cry -- all 146 lines that need one now have one (DAEMONS docs/quotations.md THE CHORUSES, tools/gensongs.py). DRAFT
- `33a1a04d9` T-657 batch 7: SEVEN ISLAND's islanders speak in pictures (110 lines: the town's tutor, the old woman's THE MARGINS and the scientist, the house's old man and the hidden room's host, the mart, the Center, LONG DROP's eight trainers and the black belt's CHOLERIC, its way in with MIAH, MASON, NICOLAS, MADELINE and EVE and JON, the dancer and UPTIME's hum, TANOBY RUINS' four, DARIO and RODETTE outside the tower, and twenty rematch intros); USER TOWER's people stay words, asked; the save prompt and the TIME ATTACK rules stay words; no new glyph (DAEMONS tools/port_t657.py, speech7.json). DRAFT
- `d6345038a` README: the newest release is v11.422.6 (SIX ISLAND in pictures; T-657)

## The design and tools since v11.422.6

- `bc8b8157` T-657 batch 7: port_regions.py leaves THE MARGINS' authored block once the old woman speaks in pictures (later work, not an abort)
- `823f539b` T-613: the choruses' listening files stay out of git (genverses --choruses TYPE remakes them)
- `d06e21dd` QA: T-657 batch 7 (SEVEN ISLAND in pictures), thirteen sheets
- `4e660844` T-657 batch 7: SEVEN ISLAND in pictures, DRAFT -- speech7.json (110 lines in pictures; USER TOWER's 18 in words, asked; the save prompt, the TIME ATTACK rules and the time in words; widest 116px) and the README's Batch 7; port_t657.py reads its seven_island section. Batch 6's doctrine scientist: words, as a visitor (the user, 2026-12-04)
- `60deaa29` T-613: THE CHORUSES, all 146 -- the other 134 lines' hidden choruses drafted after the user heard GROWTH's ('Yes, they do. Please continue'), each in its first type's style, a syllable a note of its line's cry, one 208px line (the four sampler placeholders redrafted too). A listing a type in audio/drafts/t613_choruses (genverses --choruses TYPE makes its .mp3 and sheets, kept out of git for size). engineGba e6fba067f, companion dfab1ad0. DRAFT
- `f6f808b8` QA: T-756, the manual's Two ways of speaking
- `65b9a850` Tickets: the mirror, with T-756 (T-581)
- `ce2b96ac` The manual tells how the islands speak, and the docs lane keeps the books current (T-657, T-756)
- `4f4c4285` README and wiki: the newest release is v11.422.6 (SIX ISLAND in pictures; T-657)
- `0986655a` ROM release v11.422.6: T-657 batch 6, SIX ISLAND in pictures

## Patches

*Apply one to the ROM it names, in any BPS patcher (Rom Patcher JS works in a browser). Each checks the ROM's CRC and refuses the wrong one. Step by step, with every checksum: `ROM RELEASE/HOW_TO_PATCH.md`.*

| patch | apply it to | that ROM's SHA-1 | tested on |
|---|---|---|---|
| `PATCHES/DAEMONS CONTENT for FireRed 1.0.bps` | Pokemon FireRed (USA) 1.0 | `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTENT for FireRed Rev 1.bps` | Pokemon FireRed (USA, Europe) Rev 1 | `dd5945db9b930750cb39d00c84da8571feebf417` | a real cart, dumped |
| `PATCHES/DAEMONS CONTEXT for LeafGreen 1.0.bps` | Pokemon LeafGreen (USA) 1.0 | `574fa542ffebb14be69902d1d36f1ec0a4afd71e` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen Rev 1.bps` | Pokemon LeafGreen (USA, Europe) Rev 1 | `7862c67bdecbe21d1d69ce082ce34327e1c6ed5e` | a real cart, dumped |
