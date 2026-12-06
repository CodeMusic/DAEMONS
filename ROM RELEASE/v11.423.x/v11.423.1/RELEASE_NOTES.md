# DAEMONS v11.423.1 — release notes

*Released 2026-12-06 01:45 · built against the design bible v11.423*

- **Engine**: CodeMusic/pokefirered-daemons `1c2f6c7b8` (context-content)
- **Design**: CodeMusic/DAEMONS `84475c13`

| ROM | edition | SHA-1 |
|---|---|---|
| `daemonsContent.gba` | CONTENT | `17fc7f17bbd8e98d8bc2fdbe523284b9686fb1bf` |
| `daemonsContext.gba` | CONTEXT | `21195a52c2eff4fb9ab50a7120637f5931bda537` |
| `DEBUG/daemonsContent_debug.gba` | CONTENT (testing build) | `cca0552f7c7fdfa509ac22213b31afa53f2bec4f` |
| `DEBUG/daemonsContext_debug.gba` | CONTEXT (testing build) | `4b5e15a2374cdc90af21139935ea27df8a3da742` |

## The engine since v11.422.11

- `1c2f6c7b8` T-631: THE WIRE in every build at no cost in RAM -- gDaemonsWire is gSaveDataBuffer's unused footer; BLANCHE's man by the road is wired in a release ROM too
- `65ef84842` T-761: colour by song, stage 15 -- the rest of the 10-15% group, sixteen later forms lifted over 15% of their own part on both sides (the user approved all sixteen, 2026-12-06; DAEMONS gfx/drafts/t604, t604_regions.py --stage 15): THREAD, BREAKER, HARDLINE, COREFILE, STACK, ARCHIVER, LOCKUP, TURBULENCE, WIRETAP, IMPULSE, PARTITION, SKEW, OUTLIER, HAUNTPROC, MUTEX, QUORUM; their shiny notes follow (genshinysongs). DRAFT
- `b715f4e57` T-761: stage 14's shiny notes -- LIVELOCK, DYNAMO and SOUNDING's shiny songs follow their new regions (genshinysongs.py --write; 1301 notes moved in 382 forms). DRAFT
- `3d658c8a8` T-761: colour by song, stage 14 -- fifteen later forms lifted from 10-15% to 15-25% of their own part on both sides, each a natural part recoloured into a colour already waiting on its new part; no palette moved (the user approved all fifteen, 2026-12-06; DAEMONS gfx/drafts/t604, t604_regions.py --stage 14). PENPHIN, OUTBREAK, GUARDIAN, INFERENCE, SONGMUSAI, BUILDUP, OBSESSION, CODEMUSAI, DYNAMO, DRAGNET, GOLDSET, SOUNDING, TRADEWIND, QUOTA, LIVELOCK. DRAFT
- `c99a5d48b` README: the newest release is v11.422.11 (THE TELEPHONE and THE MAILBOX; T-628, T-630)

## The design and tools since v11.422.11

- `84475c13` Tickets: the mirror after T-631 closed
- `ec9cbba3` T-631: the bridge finds THE WIRE in the save buffer's footer when the .elf names no gDaemonsWire; the report as built; engine.md's budget rewritten; the manual says nothing that listens is released
- `4e54a5f5` T-761: stage 15 installed -- the sixteen approved reductions in gfx/daemons/reduced/ (engineGba@b1c5e01ff)
- `e8e923a2` Merge pull request #27 from CodeMusic/claude/conductor-design
- `2b1e5535` Bible v11.423: THE METRONOME, two-week cycles and THE SCORE settled (T-758, T-771, T-772)
- `bbbe2b33` FRM: the scheduler renamed THE METRONOME (Conductor is now a daemon role); two-week cycles; THE SCORE, the year's roadmap (DRAFT)
- `41865612` FRM: THE CONDUCTOR, designed (DRAFT, T-758): a scheduled task wakes lanes, lanes open PRs, the user merges; its settings
- `fd1a50b9` QA: T-761, stage 15's draft sheets
- `5f97d625` T-761 (draft): colour by song, stage 15 -- the rest of the 10-15% group, sixteen forms lifted over 15% on both sides, each a natural part recoloured into a slot already waiting on its new part (no palette entry moves; nothing newly CARRIED)
- `597f212e` TODO mirror: brought current from Redmine (T-770 closed)
- `e4632c69` T-770: gbasym.py writes the ROM's SHA-1 beside pokefirered.sym, which engineAi's headless_run.sh checks before a run (engineAi 8ed368e)
- `71d03a75` T-761: stage 14 installed -- the fifteen approved reductions in gfx/daemons/reduced/, and the six never-drafted forms' clean follower palettes (identical to their approved palettes) in reduced/clean/ (engineGba@3d658c8a8)
- `317bc8bd` QA: T-628 and T-630, THE TELEPHONE and THE MAILBOX, played in the DEBUG ROM
- `fb36f6a9` README and wiki: the newest release is v11.422.11 (THE TELEPHONE; T-628, T-630)
- `3fdfbdec` ROM release v11.422.11: THE TELEPHONE at home and THE MAILBOX (T-628, T-630; T-629 closed)

## The design bible's own entry for v11.423

### v11.423 — 2026-12-06

- **THE METRONOME** (T-758; the user, 4-6 December, by multiple choice, the design approved as it stands): a scheduled task wakes lanes, lanes open PRs, the user merges; `tools/metronome.py` decides with no model; two dashboard settings (lanes woken unattended; after a merge, with Earned responsibility as the experimental choice). Designed as THE CONDUCTOR and renamed when Conductor became a daemon role. Design in `FRM/README.md`; T-764 to T-769, E-57 and E-58 build it.
- **Cycles become two weeks** (T-771): a Revolution is half a quarter.
- **THE SCORE** (T-772, DRAFT): the year's roadmap, the user its stakeholder with the Navigators and Conductors; Quests its larger pieces; 1:1s in text first.
- Section 10: one Settled entry.

## Patches

*Apply one to the ROM it names, in any BPS patcher (Rom Patcher JS works in a browser). Each checks the ROM's CRC and refuses the wrong one. Step by step, with every checksum: `ROM RELEASE/HOW_TO_PATCH.md`.*

| patch | apply it to | that ROM's SHA-1 | tested on |
|---|---|---|---|
| `PATCHES/DAEMONS CONTENT for FireRed 1.0.bps` | Pokemon FireRed (USA) 1.0 | `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTENT for FireRed Rev 1.bps` | Pokemon FireRed (USA, Europe) Rev 1 | `dd5945db9b930750cb39d00c84da8571feebf417` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen 1.0.bps` | Pokemon LeafGreen (USA) 1.0 | `574fa542ffebb14be69902d1d36f1ec0a4afd71e` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen Rev 1.bps` | Pokemon LeafGreen (USA, Europe) Rev 1 | `7862c67bdecbe21d1d69ce082ce34327e1c6ed5e` | pret's byte-identical rebuild |
