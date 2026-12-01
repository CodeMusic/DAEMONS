# DAEMONS v11.422.2 — release notes

*Released 2026-12-01 10:35 · built against the design bible v11.422*

- **Engine**: CodeMusic/pokefirered-daemons `3f50115d0` (context-content)
- **Design**: CodeMusic/DAEMONS `79aca77f`

| ROM | edition | SHA-1 |
|---|---|---|
| `daemonsContent.gba` | CONTENT | `b7cf0d75605a44eb26e351aec17307a06ce43deb` |
| `daemonsContext.gba` | CONTEXT | `36f2954fc75c12cc1e60f8bf36fd5018bbed1c62` |
| `DEBUG/daemonsContent_debug.gba` | CONTENT (testing build) | `747aeee8574d1b6ad85471ab3f1c027cc7683b50` |
| `DEBUG/daemonsContext_debug.gba` | CONTEXT (testing build) | `a2cd2b19fa175056b67480441aa1dad625217972` |

## The engine since v11.422.1

- `3f50115d0` T-657 batch 2: the GARDEN OF ECHOES' hare, magpie and mole speak in pictures (9 lines; the mole's last, said when the fir is played in its key, stays in words) and TWO ISLAND's islanders (37 lines; the shopkeeper, the biker and the info man keep their words as visitors, and the full-bag line stays words); a 73rd glyph, MUSHROOM, so the ROUTINE ARCHIVIST's price is drawn (DAEMONS tools/genemojifont.py, port_t657.py). DRAFT
- `ea760724e` README: the newest release is v11.422.1

## The design and tools since v11.422.1

- `79aca77f` Tickets nightly 2026-12-01: the Redmine export (T-581)
- `f9714e2e` file_tickets.py: real lanes, and --skip to resume (#6)
- `30f01f4c` T-657 batch 2: the GARDEN OF ECHOES and TWO ISLAND in pictures -- genemojifont draws MUSHROOM (glyph 72), port_t657 reads speech2.json's sections (--section) and keeps {STR_VAR_n} as names; the drafts and the user's 2026-12-01 choices in docs/drafts/t657/ (engineGba 3f50115d0). DRAFT
- `4eae711a` The Fourth Review's open findings, as tickets (#5)
- `b082a7d8` T-614 trial: a verse's quote sung over its own music, a syllable on each note -- tools/gensung.py (Kokoro's friend voice, each syllable moved onto its note and stretched to it by rubberband, formants kept; and the fallback, spoken in rhythm), audio/drafts/t614_sung (ROVERCUB, TANGENT, PENPHIN). DRAFT; the user: "nice, I like it"
- `f3f1b113` Press kit for v11.422.1 (#4)
- `88b8049a` The Fourth Review, revised for v11.422.1 (#3)
- `802d00dc` T-652: only the latest review round counts -- asking for review again sets the round before aside, answered or not, so close's guard and asked no longer wait on a lane from a half-answered round that was never asked again (lane docs' review: Changes needed, its fix (b)); FRM/README.md says so
- `f15450aa` T-600: the book of the quotations' own words -- the preface and the eighteen section openers (key, colour, the type in brief, strong and weak and why, the style), the matchups read from gTypeEffectiveness (DRAFT)
- `c64f2e4f` README and wiki: the newest release is v11.422.1 (every song set to its quotation, a summon's words as it sings, the detuned chord)
- `55daeff6` ROM release v11.422.1: T-611 the detuned chord, T-610 a summon's words as it sings, T-613 step 3 every song set to its own quote (all 400, 294 hooks and 299 cries moved), with T-657 batch 1; seals v11.418.x

## Patches

*Apply one to the ROM it names, in any BPS patcher (Rom Patcher JS works in a browser). Each checks the ROM's CRC and refuses the wrong one. Step by step, with every checksum: `ROM RELEASE/HOW_TO_PATCH.md`.*

| patch | apply it to | that ROM's SHA-1 | tested on |
|---|---|---|---|
| `PATCHES/DAEMONS CONTENT for FireRed 1.0.bps` | Pokemon FireRed (USA) 1.0 | `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTENT for FireRed Rev 1.bps` | Pokemon FireRed (USA, Europe) Rev 1 | `dd5945db9b930750cb39d00c84da8571feebf417` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen 1.0.bps` | Pokemon LeafGreen (USA) 1.0 | `574fa542ffebb14be69902d1d36f1ec0a4afd71e` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen Rev 1.bps` | Pokemon LeafGreen (USA, Europe) Rev 1 | `7862c67bdecbe21d1d69ce082ce34327e1c6ed5e` | pret's byte-identical rebuild |
