# DAEMONS v11.422.11 — release notes

*Released 2026-12-06 01:09 · built against the design bible v11.422*

- **Engine**: CodeMusic/pokefirered-daemons `bba80fa48` (context-content)
- **Design**: CodeMusic/DAEMONS `9c6de809`

| ROM | edition | SHA-1 |
|---|---|---|
| `daemonsContent.gba` | CONTENT | `78059958d0cbfe514eef4ba97aa824bf0d1d4cfa` |
| `daemonsContext.gba` | CONTEXT | `50dea1a5da4068b15ccd7ff19f316d1f10690c42` |
| `DEBUG/daemonsContent_debug.gba` | CONTENT (testing build) | `c8e1814737ef3abc5040432b1e0c58c9654e96db` |
| `DEBUG/daemonsContext_debug.gba` | CONTEXT (testing build) | `370d4be8f98a44d305bc85470aff589a38d75cba` |

## The engine since v11.422.10

- `bba80fa48` T-628: THE TELEPHONE on the table at home -- pick up to hear the companion's nights, call out to send (FLAG_WIRE_CALLING); no tone with THE WIRE off (DRAFT)
- `1b64d9497` T-630: THE MAILBOX in flash sectors 30-31, format 1 -- the inbox read, the ack and events written to the outbox, through gSaveDataBuffer (no new RAM); the e-Reader no longer writes them
- `bfbc582f5` README: the newest release is v11.422.10 (THE WIRE: THE LINEMAN and the OPTIONS row; T-626, T-627)

## The design and tools since v11.422.10

- `9c6de809` Tickets: the mirror after T-628, T-629 and T-630 closed
- `3e7af619` T-628: the manual reprinted with THE TELEPHONE
- `357660fd` T-628: tools/genphone.py draws THE TELEPHONE (register_one learns a 16x16 inanimate thing); the manual names it beside the WIRE (T-756)
- `3cf347cf` T-630: tools/wire_mailbox.py writes an inbox into a copy of a save and reads both sectors back (the hub's reference); the report's mailbox as built
- `924f0b8b` QA: T-761, stage 14's draft sheets
- `d606ae92` Tickets: the mirror -- T-604 closed, T-761 to T-763 opened (T-581)
- `0554a1b2` T-761 (draft): colour by song, stage 14 -- the fifteen lowest of the forms at 10-15% lifted to 15-25%, each by recolouring a natural part into a slot that already waits on its new part (no palette entry moves; nothing newly CARRIED)
- `4b83293c` Merge pull request #25 from CodeMusic/books/kodedot-review-2026-12-04
- `75ea2534` Merge pull request #24 from CodeMusic/books/glass-review-2026-12-04
- `dde6bdf6` Merge pull request #21 from CodeMusic/books/tiiny-review-2026-12-04
- `0c2ea941` Merge pull request #20 from CodeMusic/books/social-review-2026-12-04
- `7d170910` Merge pull request #19 from CodeMusic/books/rovernet-review-2026-12-04
- `b31fc357` Merge pull request #18 from CodeMusic/books/lineage-review-2026-12-04
- `ee7a7c00` Merge pull request #17 from CodeMusic/books/site-review-2026-12-04
- `e15ee1a6` Merge pull request #15 from CodeMusic/books/shadow-review-2026-12-04
- `26b16ca8` Merge pull request #14 from CodeMusic/books/etymology-review-2026-12-04
- `cdeb8d81` Merge pull request #13 from CodeMusic/books/textbook-review-2026-12-04
- `dc60930c` Merge pull request #12 from CodeMusic/books/embodied-review-2026-12-04
- `ed59eb88` Merge pull request #11 from CodeMusic/books/micro-review-2026-12-04
- `f084af9f` Merge pull request #10 from CodeMusic/books/quick-review-2026-12-04
- `6cc90eb5` QA: T-626 and T-627, THE LINEMAN and the WIRE row, played in the DEBUG ROM
- `b6f21702` README and wiki: the newest release is v11.422.10 (THE WIRE; T-626, T-627)
- `e76c5b70` ROM release v11.422.10: THE WIRE -- THE LINEMAN in BLANCHE (T-626) and the WIRE row in OPTIONS (T-627); the spike merged, DEBUG only (T-621)
- `63437a09` THE KODE DOT: reviewed, no change to the words; reprinted at v11.422.3 (books review)
- `d40eb7f2` THE GLASSES: reviewed, no change to the words; reprinted at v11.422.3 (books review)
- `e17b0c31` A BIGGER MIND: bindSeer.sh, the seer-* names, the voice model, what has come since (books review)
- `025ac3ab` PLAYING TOGETHER: the waiting CHALLENGE, and no longer contradicting THE COMPANION (books review)
- `8e18aac3` RoverNet: its parts called parts (books review)
- `830542ec` Echoes in the Frame: the 'bible 7.x' placeholders resolved, E-44 named (books review)
- `a0ce6fec` THE SITE: four projects, a ticket's new way, and the pages built since (books review)
- `0ec885a0` THE SPELL LEFT RUNNING: three references corrected, its plan brought current (books review)
- `85eed576` THE OLD WORD: reviewed, no change to the words; reprinted at v11.422.3 (books review)
- `d247cb0e` PRINCIPLES OF MIND: the preface's two claims and two key-term sections corrected (books review)
- `153ed391` EMBODIED: the build begun, the sheet and postures as built, moved paths (books review)
- `11db9839` MICRO-START: reviewed, no change to the words; reprinted at v11.422.3 (books review)
- `e9af01f2` QUICK START: reviewed, no change to the words; reprinted at v11.422.3 (books review)

## Patches

*Apply one to the ROM it names, in any BPS patcher (Rom Patcher JS works in a browser). Each checks the ROM's CRC and refuses the wrong one. Step by step, with every checksum: `ROM RELEASE/HOW_TO_PATCH.md`.*

| patch | apply it to | that ROM's SHA-1 | tested on |
|---|---|---|---|
| `PATCHES/DAEMONS CONTENT for FireRed 1.0.bps` | Pokemon FireRed (USA) 1.0 | `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTENT for FireRed Rev 1.bps` | Pokemon FireRed (USA, Europe) Rev 1 | `dd5945db9b930750cb39d00c84da8571feebf417` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen 1.0.bps` | Pokemon LeafGreen (USA) 1.0 | `574fa542ffebb14be69902d1d36f1ec0a4afd71e` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen Rev 1.bps` | Pokemon LeafGreen (USA, Europe) Rev 1 | `7862c67bdecbe21d1d69ce082ce34327e1c6ed5e` | pret's byte-identical rebuild |
