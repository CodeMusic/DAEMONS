# DAEMONS v11.422.8 — release notes

*Released 2026-12-04 23:15 · built against the design bible v11.422*

- **Engine**: CodeMusic/pokefirered-daemons `f55205a61` (context-content)
- **Design**: CodeMusic/DAEMONS `5a08c565`

| ROM | edition | SHA-1 |
|---|---|---|
| `daemonsContent.gba` | CONTENT | `9756c2b85b9895dd8ad7fa5997aab3e1346fa6a5` |
| `daemonsContext.gba` | CONTEXT | `57bf183573383df777f5effc80ad800c614275b5` |
| `DEBUG/daemonsContent_debug.gba` | CONTENT (testing build) | `aec1db464a02fa13b56d9ae903a51c5c0c893137` |
| `DEBUG/daemonsContext_debug.gba` | CONTEXT (testing build) | `2ead6317f2da2699aee974abca5263fcbd25ce69` |

## The engine since v11.422.7

- `f55205a61` T-657: the S.S. ANNE speaks of the two ways of speaking, and nobody says why (bible 9.40) -- five passengers' and crew's lines: every port speaks its own way and all of them agree without knowing it (the 2F sailor), hello no longer needed by the third port (the mother), one story told start to finish then drawn all at once (1F Room 3), a word is a passenger (the deck hand), and everyone laughs at the same moment (the deck). DRAFT
- `9637db196` README: the newest release is v11.422.7 (SEVEN ISLAND in pictures, all seven islands now; T-657)

## The design and tools since v11.422.7

- `5a08c565` check_generators on Python 3.9: gbaitemicons.py and gbamenus2.py strip TYPE_COLOR's text before literal_eval (3.9 reads a leading space as an indent); gbalandmarkrooms.py knows port_t657.py names TANOBY's text.inc, not its tiles (T-657 batch 7)
- `61537159` QA: T-657, the S.S. ANNE's five lines
- `e5b9544b` T-657: the S.S. ANNE's five lines in the README, and their sheet in QA
- `46208b75` Tickets: the mirror, with T-657's tower answer (T-581)
- `20efe860` T-657: USER TOWER's people keep their words, as a place built from the mainland (the user, 2026-12-04, multiple choice); every island done, 584 lines in pictures
- `041c432e` README and wiki: the newest release is v11.422.7 (SEVEN ISLAND in pictures, all seven islands now; T-657)
- `3f62678b` ROM release v11.422.7: T-657 batch 7, SEVEN ISLAND in pictures (the last island); T-613, the other 134 hidden choruses

## Patches

*Apply one to the ROM it names, in any BPS patcher (Rom Patcher JS works in a browser). Each checks the ROM's CRC and refuses the wrong one. Step by step, with every checksum: `ROM RELEASE/HOW_TO_PATCH.md`.*

| patch | apply it to | that ROM's SHA-1 | tested on |
|---|---|---|---|
| `PATCHES/DAEMONS CONTENT for FireRed 1.0.bps` | Pokemon FireRed (USA) 1.0 | `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTENT for FireRed Rev 1.bps` | Pokemon FireRed (USA, Europe) Rev 1 | `dd5945db9b930750cb39d00c84da8571feebf417` | a real cart, dumped |
| `PATCHES/DAEMONS CONTEXT for LeafGreen 1.0.bps` | Pokemon LeafGreen (USA) 1.0 | `574fa542ffebb14be69902d1d36f1ec0a4afd71e` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen Rev 1.bps` | Pokemon LeafGreen (USA, Europe) Rev 1 | `7862c67bdecbe21d1d69ce082ce34327e1c6ed5e` | a real cart, dumped |
