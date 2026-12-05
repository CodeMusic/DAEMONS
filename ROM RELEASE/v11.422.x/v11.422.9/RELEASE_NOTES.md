# DAEMONS v11.422.9 — release notes

*Released 2026-12-05 04:42 · built against the design bible v11.422*

- **Engine**: CodeMusic/pokefirered-daemons `afc459b6d` (context-content)
- **Design**: CodeMusic/DAEMONS `b4d5c8f1`

| ROM | edition | SHA-1 |
|---|---|---|
| `daemonsContent.gba` | CONTENT | `0a48c98cdd37be6da3e3e69c09e1801bff8c54c9` |
| `daemonsContext.gba` | CONTEXT | `cb77f512c418a4d01e106077d3cd5b5676202f14` |
| `DEBUG/daemonsContent_debug.gba` | CONTENT (testing build) | `8db7e78e18d6dfa165b31a716e626bdadfeeb3c1` |
| `DEBUG/daemonsContext_debug.gba` | CONTEXT (testing build) | `5f0e38f9fddaade321dfa02c71c4c6f6836d8ecb` |

## The engine since v11.422.8

- `afc459b6d` T-657: PARALLAX placed -- Parallax_Held(), true once the field message box has spoken to the player in words alone and in the islands' pictures (FLAG_HEARD_WORDS, FLAG_HEARD_PICTURES; DAEMONS_FLAGS_START + 0x330, 0x331). Walked code by code; a quest log replay sets nothing. Nothing reads it yet (the user's pick, 2026-12-05, by multiple choice; bible 9.40)
- `9f45fc268` README: the newest release is v11.422.8 (the S.S. ANNE speaks of the two ways of speaking; T-657)

## The design and tools since v11.422.8

- `b4d5c8f1` Tickets: the mirror, T-657 closed (T-581)
- `f16f9038` T-657: PARALLAX placed -- the user's pick by multiple choice, a new check: Parallax_Held(), both ways of speaking heard (engineGba@afc459b6d); bible 9.40 and its Open entry say so, no version bump (an answer recorded, as dfb233ae); the drafts README
- `7c3ae158` README and wiki: the newest release is v11.422.8 (the S.S. ANNE speaks of the two ways of speaking; T-657)
- `04b66714` ROM release v11.422.8: T-657, the S.S. ANNE speaks of the two ways of speaking

## Patches

*Apply one to the ROM it names, in any BPS patcher (Rom Patcher JS works in a browser). Each checks the ROM's CRC and refuses the wrong one. Step by step, with every checksum: `ROM RELEASE/HOW_TO_PATCH.md`.*

| patch | apply it to | that ROM's SHA-1 | tested on |
|---|---|---|---|
| `PATCHES/DAEMONS CONTENT for FireRed 1.0.bps` | Pokemon FireRed (USA) 1.0 | `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTENT for FireRed Rev 1.bps` | Pokemon FireRed (USA, Europe) Rev 1 | `dd5945db9b930750cb39d00c84da8571feebf417` | a real cart, dumped |
| `PATCHES/DAEMONS CONTEXT for LeafGreen 1.0.bps` | Pokemon LeafGreen (USA) 1.0 | `574fa542ffebb14be69902d1d36f1ec0a4afd71e` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen Rev 1.bps` | Pokemon LeafGreen (USA, Europe) Rev 1 | `7862c67bdecbe21d1d69ce082ce34327e1c6ed5e` | a real cart, dumped |
