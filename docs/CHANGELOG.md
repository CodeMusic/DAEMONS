# CHANGELOG

Design-bible versions and what moved in each. `vision.md` is the living document;
the PDFs are snapshots cut with `./docs/build-pdf.sh <version>`.

---

## v11.433 — 2027-01-02

- **The REVIEW BOARD everywhere the player reads DAEMON LEAGUE** (T-871; the user, 2026-12-17, answering the Fourth Review's fifth question by multiple choice): one body, one name. Section 1 gains the Pokémon League row. In the ROM, every DAEMON LEAGUE and every bare LEAGUE is the REVIEW BOARD or the BOARD (the champion's lines, the gates' signs, the region map, the quest log, the FAME CHECKER, the help pages), and LEAGUE MARKS are MARKS. All are DRAFT and inside the 208px line. `check_lexicon.py` now refuses DAEMON LEAGUE, POKéMON LEAGUE and LEAGUE.
- No design decision changed; the decision is the user's of 2026-12-17.

## v11.432 — 2027-01-01

- **Two daemons who saw differently and land together** (T-677; the user, 2026-12-31, by multiple choice: double battles): 10 Open's convergence entry, home 2, built DRAFT. In a double battle a damaging routine strikes a fifth harder when its partner aimed at the same foe this turn after the two chose routines of different types the turn before. Never said; the chart untouched.

## v11.431 — 2026-12-31

- **The bible catches up with ONE MIND in the game** (T-849, with T-820 and T-821; built and merged 2026-12-13 to 15): 4.9 now says the four feelings became eight moods and RESTLESS over each species' nature of five traits, that the SUMMARY's grid reads pleasantness and stirredness with the same sixteen lines, and that an older save carries across. Section 10: one Settled entry.
- `engine.md` gains the record's layout: which spare bits of a daemon are the mind's, FEEBAS's and the GIFT's.
- Nothing was decided today; the decisions are the user's of 2026-12-09 and 2026-12-12.

## v11.430 — 2026-12-31

- **Self-alignment over a run is decided and built, DRAFT** (T-676; the user, 2026-12-29, by multiple choice: slow, and it turns back): after about 50 battles it took part in with most of its routines in one type, a daemon's second type becomes that type; change the routines and the same count leans it again. The body (first type) never moves. Section 10's self-alignment question answered; 0.3's question waits on it being played.
- **Review fixes** (T-676, lane audio's review): *the looseness the bits force is written into section 10* (the 50 need not all lean to one type; it becomes the majority at the 50th); *the opposing trainer's switching, the season's party check and a follower's TOUCH read the leaned second type too*; only link play reads the born one.

## v11.429 — 2026-12-31

- **SUBSTRATE and FEELING are attributed** (T-867; the user, 2026-12-17, answering the Fourth Review's second question by multiple choice): THE HERMETIC LAYER's two pages that say what 4.33's scientist says now say "some USERS say", and SUBSTRATE ends "Only you can answer whether that is so.", as THE SUBTLE LAYER's CONTAINER does. ROOMS and LAST, which face them in THE UNITY BOOK, are attributed the same way, so no spread agrees with him. 4.33 stands; 4.39 records the narrowing. Every word DRAFT.
- No design decision changed; no section 10 entry.

## v11.428 — 2026-12-29

- **THE UNITY BOOK is bound as facing pages, with no third voice** (T-865; the user, 2026-12-17, answering the Fourth Review's first question by multiple choice): the night page left, the dawn page right; no attestation, no BALANCE, no whole reading, no "most honest". 4.39's exception is narrowed rather than restored: it reaches the two halves only. 4.40 amended throughout (its table, BALANCE cut, the lens become the facing pages, THE HORIZON a spread of the two thirteenths). `docs/unity-book.md` now holds the binding, spread by spread; its third-voice text is retired and stays only until the game and the companion read the binding.
- Open: whether the line that finished each torn page at DAEMON TOWER (v11.348.2) goes with the third voice; asked of the user on T-865.
- Section 10: one Reversed entry (the mended book's own voice).

## v11.427 — 2026-12-22

- **The player's balance stays hidden** (T-616; the user, 2026-12-21, by multiple choice, asked again after a field test): heard and seen only, never a number, a meter or a scale. 0.7's rule 2 stands and nothing new is shown in the game.
- Section 10: one Settled entry; one Open question decided (T-616). No design decision changed.

## v11.426 — 2026-12-17

- **The Fourth Review's fourteen questions, decided** (the user, by multiple choice): the third book's exception narrowed to facing pages and opened only after the envelope; SUBSTRATE and FEELING attributed; a silent TY at QUICKSILVER and once on the pier at the first crossing; SCORN's CALLOW speech stops at noticing; the REVIEW BOARD, one name; the small hours said to need a real clock; CRYSTAL's Hall of Fame line points past the ending; the vocabulary counted, then ruled; THE CASINO's near-miss CORPUS's, an easy number optimised, never malice; **one app, the companion and the game together** (the review's recommendation refused); the chart's mapping said first.
- Section 10: one Open entry decided (fourteen questions), and DAEMON LEAGUE beside REVIEW BOARD struck.

## v11.425 — 2026-12-07

- **The lexicon brought level with the ROM** (T-702, T-746): MARK, CHAMPION, PORT, CC-7 and WATCHDOG where CERT, *(incumbent)*, COLD STORAGE, PACKAGE and PREEMPT stood; 1.7's PORT sweep is done; 4.39's deck is Above and Below.
- **Small contradictions closed**: TY hired SCORN, so *never in a room* goes from 8.2a and 4.34 (T-700); four of the seven understandings are the mainland's (T-701); S.T.A.R.R. is awake and waiting, and CRYSTAL's one speech to AL is recorded (T-703); HALFTONE is grey until the book is mended, in 3.6 and 3.7 too (T-705); 9.38 says EMBODIED is being built (T-723); 9.37 counts eight plates and thirty references (T-724).
- **The type chart reprinted** with its charset, so every ×½ prints (T-699).
- Some lines reworded to keep what the first page keeps private (T-740).
- Section 10: one Open question (DAEMON LEAGUE beside REVIEW BOARD). No design decision changed.

## v11.424 — 2026-12-06

- **THE COMPANY** (the user, 6 December, by multiple choice; the design approved): D-Mail, notices, earned responsibility as every daemon's own ladder, shifts, pay in staters, yearly reviews and HR, over the FRM's Fields, Conductors and Navigator. Design in `FRM/COMPANY.md`; T-776 to T-784, E-61 to E-65, C-763 and C-764 build it. Nothing built; every word DRAFT.
- Section 10: one Settled entry, two Open (the daemons' world; what the design leaves open).

## v11.423 — 2026-12-06

- **THE METRONOME** (T-758; the user, 4-6 December, by multiple choice, the design approved as it stands): a scheduled task wakes lanes, lanes open PRs, the user merges; `tools/metronome.py` decides with no model; two dashboard settings (lanes woken unattended; after a merge, with Earned responsibility as the experimental choice). Designed as THE CONDUCTOR and renamed when Conductor became a daemon role. Design in `FRM/README.md`; T-764 to T-769, E-57 and E-58 build it.
- **Cycles become two weeks** (T-771): a Revolution is half a quarter.
- **THE SCORE** (T-772, DRAFT): the year's roadmap, the user its stakeholder with the Navigators and Conductors; Quests its larger pieces; 1:1s in text first.
- Section 10: one Settled entry.

## v11.422 — 2026-11-30

- **Three models govern every part, where they make sense** (the user, 2026-11-30): the FRM for how the project works, the CFM for how a daemon works inside, the AFM as the ground. The AFM goes into the game as structure only (EMERGENT, S.T.A.R.R., FOLDS, the GREEN PATH scientist), never said; lineage 11.7's *not in the game, deliberately* is reversed.
- **Ten SeeingSharp posts read again** (T-678): the five new to the project are in `lineage.md` 4.8-4.12. Five Open entries gain a candidate answer from the user's own writing: self-alignment over a run (T-676), convergence as depth (T-677), how balance is heard (T-616), the names, and the second type. One Open entry is added: may a judgement change the judged? (the user: not yet; asked again after T-676 is played). The first four of THE PARABLES drafted, `docs/parables-draft.md` (T-675, DRAFT).
- Section 10: one Settled entry, one Reversed row, one Open entry.

## v11.421 — 2026-11-30

- **9.40's four questions answered** (T-657; the user, by multiple choice, every recommendation): the islands' people speak in emoji and their signs, menus and INDEX stay in words; nothing ever translates it; the islands' groves speak the S.S. ANNE painting's mirror alphabet; PARALLAX placed when the islands' speech is built. Left for the build: an emoji glyph of our own, in the manner of T-431's daemon-emoji.
- Section 10: one Open entry struck as decided.

## v11.420 — 2026-11-30

- **9.38 DAEMONS EMBODIED: the book's voice settled** (T-634): it is read aloud in WORKSHOP, the voice the user picked
  from three samples (2026-11-24), recorded 2026-11-30; *the book's voice* comes off the list of what the design still
  leaves open.

## v11.419 — 2026-11-30

- **9.40 Two ways of speaking** (T-657; the user, 2026-11-26, its why 2026-11-29): words on the mainland and emoji in its groves; emoji grouped and spaced as ideas on the islands and the game's own letter symbols in theirs; the S.S. ANNE where it is spoken of. Emoji the language of the side that presents the whole, words of the side that works in order (0.5's reading, marked as interpretation; Cohn et al. 2019 for emoji borrowing their order from text); the player who holds both the game's PARALLAX, proposed as a routine's name. Nothing built; every word DRAFT.
- Section 10: one Settled entry, one Open (how it is built, to the user by multiple choice).

## v11.418 — 2026-11-24

- **9.38 DAEMONS EMBODIED, reviewed** (T-617; the user, 2026-11-24, by multiple choice): the twelve questions answered -- braces; the first build a Pi Zero 2 W with an LLM630 Compute Kit as its brain; the body keeps a learned action; ROAM; no practice alone; one wake word of our own and a touch; tickets B- in a project and lane of their own, BODIES; THE BRAIN's interface to its own repository; the DESIGNS shelf, read aloud. **Two additions**: where a body thinks is a setting (ON BOARD, MESH, HYBRID, a frontier model only on request and approval), and a body learns to speak as it learns to move (words that start few and grow, each kept in its daemon's own voice). To EMBODY is 9.39's INVOCATION.
- **The book reprinted** with them (`docs/DAEMONS-embodied.pdf`, 62 pages): Part 9's four computers and the mind setting, Part 10's Learning to speak, Part 12's Zero and kit with five bench questions, phases A to L, Part 15 as what was decided and what is open.
- Section 10: one Settled entry; the twelve questions struck from Open, five smaller ones in their place.

## v11.417 — 2026-11-24

- **9.39 THE DAEMICOM, the FAMILIARS and the TALISMANS** (T-622; the user, 2026-11-24): the hardware's words, DRAFT -- the console (DAEMICOM, DCM-001), a controller with a mind (FAMILIAR), the controller, mouse and keyboard (SIGIL, WAND, QUILL; together the TALISMANS), the TV (SHEWSTONE, chosen over PORTAL), everything round one console (CIRCLE); the play (EVOCATION, SCRYING, 1.5's BINDING, INVOCATION) and the loop between them; the software (THRESHOLD, SANCTUM, LITANY, INCANTATION, DEPART). No SPELL; CIRCLE and BINDING kept apart from the third book's hour lines.
- **Four books to come** (T-622 to T-625; prompts in `docs/daemicom-books.md`): THE LORE OF THE DAEMICOM first, drafted in `docs/lore-of-the-daemicom.md`; then the DAEMICOM USER MANUAL, THE BOOK OF FAMILIARS and THE BOOK OF TALISMANS.
- Section 10: one Settled entry (the four open points, answered by multiple choice).

## v11.416 — 2026-11-24

- **9.38 DAEMONS EMBODIED** (T-617; the user, 2026-11-24): a daemon in a robot body -- designed, nothing built, DRAFT. One body program and a wrapper for each kind of body (a sheet and a driver; the PiDog first); actions the only way a daemon moves, through one gate, STOP a reflex outside any model (HANDS, C-462, built as the gate); the answer's actions in braces, performed as beats in order, as RoverByteOS did; actions the body's, the self the daemon's; a body a device that carries (C-80, 9.25, 9.26); three ways to learn a body, the starters' three (8.2); Bluetooth near, Wi-Fi for the rest, Tailscale off; THE BRAIN's regions; its own repository. The game is unchanged.
- **The design as a book**: `docs/DAEMONS-embodied.pdf`, `tools/manual.py`'s thirteenth book and the first that is a design (`docs/manual-embodied/`, nine drawings, a body on its cover).
- Section 10: one Settled entry, one Open (the design's twelve questions).

## v11.415 — 2026-11-23

- **0.7 Balance** (T-609; the user, 2026-11-23, by multiple choice, every recommendation): the player's lean is the paired MARKS held minus the understandings held, the TRUE MARK on neither side -- 0 in balance, more MARKS toward REASON, more understandings toward INSTINCT; never a number, only heard and seen (a battle's end song, C-487; a dream's integrated part, C-486); the edition mirrors the sides, never the meaning; HARMONIA in balance, and out of it the title's choice names TECHNE or SOPHROSYNE; each type's side, nine a side (199 daemons against 201). Whether balance is shown is asked again after a field test (T-616).
- **9.36 A daemon's three notes and colours** (T-612; the same answers): its KEY (its first type's, bright major, dim minor), its DAY (INDEX number mod 7 + 1 on the week's wheel) and its MONTH (mod 12 + 1 on the year's) -- its kind, what it practises, what it brings; a note outside the key its own accidental, never held; a second type adds nothing for now (T-615). What it makes with in the companion (C-490); its song unchanged. The proposals: `docs/three-notes-draft.md`, `docs/balance-draft.md`.
- Section 10: one Settled entry, two Open questions (T-615, T-616).

## v11.414 — 2026-11-23

- **9.37 THE SPELL LEFT RUNNING** (T-606; the user, 2026-11-23: "for sure have it in the vision"): the book of shadows told as the sorcerer's apprentice -- a shadow like a broom left running, put back and never broken; the seven brooms the week's virtues over their shadows; THE FIVE QUILLS; found where INIT knelt; in the PDF, the game's reader and the companion's LIBRARY, in the Sorcerer's voice.
- Section 10: one Settled entry.

## v11.413 — 2026-11-23

- **9.36 THE SONG -- the keys approved** (T-594; the user, 2026-11-23): the eighteen types' keys as drafted in v11.407 -- each tonic the note whose colour is nearest the type's own, CONTENT C major, CONTEXT its relative A minor, six spare -- are the user's now, no longer DRAFT. Nothing rebuilt: every song is already in them.
- Section 10: one Settled entry.

## v11.412 — 2026-11-20

- Recorded from release v11.411.1 (d010b1ea, engine d7c977174), which sealed v11.410.x:
  - **T-452, arm C on trial** (DEBUG only): ART C: OLD / NEW shows the 28 redrawn daemons old against new for the user's keep or revert; the release ROMs unchanged. In 9.31.
- Section 10: one Settled entry.

## v11.411 — 2026-11-20

- Recorded from release v11.410.1 (fd731f7a, engine a4e3cff97), which sealed v11.409.x:
  - **T-601, TRAINER TOWER's face** (DRAFT art): THE TIME POSTED, the user's AFT -- a storey bar a floor, each window a stopwatch. In 9.29.
- Section 10: one Settled entry.

## v11.410 — 2026-11-19

- Recorded from release v11.409.1 (61bca9d1, engine 958261282), which sealed v11.408.x:
  - **T-598, play a daemon's song and it comes** (DRAFT): matched against SEEN daemons' openings; it sings and goes; quotations wait for T-599. In 9.36.
- Section 10: one Settled entry.

## v11.409 — 2026-11-19

- Recorded from release v11.408.1 (9adefb20, engine 719ad2dd5), which sealed v11.407.x:
  - **T-597, colour by song** (DRAFT, the user's A): grey until sung, AL's party and the Corpus still by friendship; T-604 to redraw later forms. In 8.6a, 9.36 and the Reversed table.
- Section 10: one Settled entry.

## v11.408 — 2026-11-19

- Recorded from release v11.407.1 (46088e05, engine b469aa716), which sealed v11.405.x:
  - **T-596, the wish to sing** (DRAFT): the follower hums with coloured notes from its mouth, and asks to sing after a won battle. In 9.36.
- Section 10: one Settled entry.

## v11.407 — 2026-11-19

- **9.36 THE SONG, the rest of the design** (T-594, C-417, C-418; the user, 2026-11-18, in their words and by multiple choice):
  - **The keys**: the eighteen types' keys in a table, each tonic the note whose colour is nearest the type's own, CONTENT C major and CONTEXT its relative A minor, six spare (DRAFT, for the user's word).
  - **Where a part's levels come from**: its form's first level to its evolution level; a stone, trade or friendship 20 on; a final form as many levels as the form before it took; no line, 40 (DRAFT).
  - **In the companion, built** (C-418): TRAIN sings the part it is learning -- the forward pass in coloured notes, static a cloud of agreeing candidates, then green binary carried back, a group a note moved; two weeks of three a day makes a part whole; a whole part sends it home to SING, and it evolves in the companion only once AT HOME (bond 160, DRAFT). The widget too, and its FEED and DRINK animated as the app's (C-417).
  - **Decided, to build**: the wish to sing (T-596), colour is the song (T-597), a song played in its key summons its daemon (T-598), THE QUOTATIONS (T-599), their book (T-600), shiny songs (T-602).
- **Reversed**: 8.6a's "saturation is friendship" becomes "saturation is the song" (T-597, to build); logged, with Al's party and the Corpus open.

## v11.406 — 2026-11-19

- Recorded from release v11.405.1 (54c4e9fc, engine 4e07515d8), which sealed v11.404.x:
  - **T-595, songs in the engine** (DRAFT): SONG on the INDEX, SING in the party menu, evolution sung whole before the change. In 9.36.
- Section 10: one Settled entry.

## v11.405 — 2026-11-19

- Recorded from release v11.404.1 (5aa44be7, engine 18c32d360), which sealed v11.403.x:
  - **T-438, TRAINER TOWER's interior** (DRAFT art): A PROGRESS, the user's AF -- floors and walls as progress bars, furniture as meters, the roof deck plain; its face kept vanilla for T-601. In 9.29.
  - **T-594, THE SONG** (DRAFT, not in the engine): every daemon's song from its name, type, INDEX entry and cry; SONG replaces CRY. New section 9.36.
- Section 10: one Settled entry.

## v11.404 — 2026-11-18

- Recorded from release v11.403.1 (73d569de, engine ee68884b5), which sealed v11.402.x:
  - **T-438's last part** (DRAFT art): UMBRAL ASCENT's own tiles (A PENUMBRA), THE DOTS' open door (A SLAB SUNK), the islands' piling cap and the harbours' railing corner, eight of fifteen slivers retinted, seven left on purpose. In 9.29.
- Section 10: one Settled entry.

## v11.403 — 2026-11-18

- Recorded from release v11.402.1 (c76a67fa, engine ce02dbf00), which sealed v11.401.x:
  - **Pret's last reachable music** (T-593, T-565 batch 13): fourteen songs in voice C over pret's slots (the user: "All fourteen"), so every song a player of this build hears is ours; nine slots stay pret's, none heard, and 43 sound effects. DRAFT. In 9.5.
- Section 10: one Settled entry.

## v11.402 — 2026-11-18

- Recorded from release v11.401.1 (9d979bd3, engine de196c85c / b4f09c0ad / 521a06af6), which sealed v11.399.x:
  - **The split's step 3** (T-490): contact is physical, applied -- 67 routines change side (18 PHYSICAL, 49 SPECIAL), ten kept by ruling; the blast halves the defence it strikes and Thick Fat the stat the hit uses; PAGE FAULT's words (DRAFT). In 2.12, whose heading now says three built.
  - **The day symbol in the DREAM LOG** (T-591): released. 3.8.
  - **The six MUS_FUCHSIA maps** (T-592): each plays the music of the map its door opens onto; MUS_FUCHSIA plays nowhere, so 22 song slots are still pret's. 7.4 and 9.5.
- Section 10: one Settled entry.

## v11.401 — 2026-11-18

- **The day symbol in the game's DREAM LOG** (T-591, built 2026-11-18, engine 521a06af6, DRAFT): each dream wears the symbol of the weekday it came on, with the spine and its centre lit; the day saved when the dream arrives. In 9.21 and 3.8. Not yet in a release.
- Section 10: one Settled entry.

## v11.400 — 2026-11-18

- Recorded from release v11.399.1 (44d79e91, engine 08fcde731), which sealed v11.398.x:
  - **The stat arrow by type** (T-589): the arrow after a stat change plays the causing move's type's sound. DRAFT. In 9.5.
- **Corrected**: v11.399 said the sound census closed with every sound the game plays ours. **23 song slots and 43 sound effects are still pret's** (`docs/sound-census-2026-11-16.md`), and whether any is drafted is the user's call. 9.5 and its Settled entry now say so.
- **A day's symbol** (9.21): drawn for the companion's DREAMS (C-407), the game's DREAM LOG next (T-591); **and a dream's symbol says which centre** (the user, by multiple choice, "B: which centre"): a spine of seven dots, the dream's centre lit in the day's colour, the writer's to name, else the day's own.
- Section 10: two Settled entries.

## v11.399 — 2026-11-18

- Recorded from release v11.398.1 (4c6f3540, engine 8a6d96dc8), which sealed v11.397.x:
  - **The shared move sounds by type** (T-583): the three shared sounds play each type's own. DRAFT. In 9.5.
  - **The sound census is closed** (T-565, from 2026-11-16): every song, sound effect, cry and instrument the game plays is the project's own. 9.5 says so.
- Section 10: one Settled entry.

## v11.398 — 2026-11-18

- Recorded from release v11.397.1 (1ec722ba, engine ecb28b38f), which sealed v11.396.x:
  - **Cries of their own** (T-584): the eleven that borrowed get their own, and MIME no longer repeats HUNCH -- no twins. DRAFT. In 9.5, where the cries paragraph said they waited.
- Section 10: one Settled entry.

## v11.397 — 2026-11-18

- Recorded from release v11.396.1 (525243bd, engine c20d4b757), which sealed v11.395.x:
  - **THE GARDEN OF ECHOES, built** (T-585) in ROUTE 24's grove: the hare, the magpie, the cairn, the mole, its sheaf and the tracks, five new sprites. DRAFT. In 3.4, where the paragraph now names the grove.
- Section 10: one Settled entry.

## v11.396 — 2026-11-18

- Recorded from release v11.395.1 (84fbdbdf, engine 521ac9c67 and 3dd7db7fc), which sealed v11.392.x:
  - **DAVID's compass and the NEXUS arrival** (T-586), the user's design: KEEP READING or LOOK OUT THE PORTHOLE; the rose in the mirror alphabet; a read compass lands a grove's fir at that grove's own NEXUS door. DRAFT.
  - **Where it points once read** (T-587), the user's rule: only where something already means something, WHERE never WHEN. DRAFT. Both in 3.4, after the three at the fir.
- Section 10: one Settled entry.

## v11.395 — 2026-11-17

- **The magpie found its stone** (T-585; the user, 2026-11-17): its first line is now "It was warm, the day I found it." (DRAFT), not "took" -- the magpie was given the light as the hare was, and its mistake is the keeping, not the taking; "took" would have judged it before the player could. In 3.4, and in `docs/garden-of-echoes-draft.md`.

## v11.394 — 2026-11-17

- **THE GARDEN OF ECHOES enters the design** (T-585; the user, by multiple choice: "A, the three at the fir"): a grove where a hare comes once, a magpie keeps a cold stone, and a mole fills pages until the player plays the fir's song; the source post's moral is never said. In 3.4, after THE NEXUS's design note. Its lineage is `docs/lineage.md` 4.7; the three drafted ways in, `docs/garden-of-echoes-draft.md`. DRAFT; nothing in the engine.
- Section 10: one Settled entry.

## v11.393 — 2026-11-17

- Recorded from release v11.392.1 (21ea79d9, engine 02b44f853), which sealed v11.391.x:
  - **Our own instruments** (T-565 batch 12, the Musical Instruments lane): sixteen synthesized samples, PLAY's harp and flute, the dawn chorus's choir, under our older songs. DRAFT. In 9.5, the last of its batches; the census's twelve are done.
- Section 10: one Settled entry.

## v11.392 — 2026-11-17

- Recorded from release v11.391.1 (ea54b57b, engine ba5c05d43), which sealed v11.390.x:
  - **The cries** (T-565 batch 11, the game lane): all 388, A shaped by B, the user's pick from four approaches. DRAFT. In 9.5, after THE MARGINS; the borrowed cries left for T-584.
- Section 10: one Settled entry.

## v11.391 — 2026-11-17

- Recorded from release v11.390.1 (78eb5bcd, engine 7e6abcda8), which sealed v11.389.x:
  - **THE MARGINS' music** (T-565 batch 9, the Musical Instruments lane): the islands in voice C, in B-flat and B. DRAFT. In 7.4, after the achromatic towns, and a line in 9.5.
- Section 10: one Settled entry.

## v11.390 — 2026-11-17

- Recorded from release v11.389.1 (4e8eede4, engine e97afa9cb), which sealed v11.388.x:
  - **The move sounds, a palette per type** (T-565 batch 10, the game lane): 115 in C BOTH. DRAFT. In 9.5, after the story and the field; three shared sounds left for T-583.
- Section 10: one Settled entry.

## v11.389 — 2026-11-17

- Recorded from release v11.388.1 (1f4495e2, engine 586ed7e8b and 8fc425637), which sealed v11.387.x:
  - **The story set-pieces** (T-565 batch 8, the Musical Instruments lane): CRYSTAL CLEAR's entrance and lab, AL CLEAR's two, DAEMON TOWER, the credits' medley and the rest, in voice C; **THE WALLED GARDEN's own song**, `MUS_WALLED_GARDEN`. DRAFT. In 9.5, and a line in 3.11.
  - **The field sounds** (T-565 batch 6, the game lane): 41 in C BOTH. DRAFT. In 9.5.
  - Also in the release, outside the bible: the tickets moved to Redmine (T-581, the user's "Apply and switch"); the TODO files are now its nightly mirror.
- Section 10: one Settled entry.

## v11.388 — 2026-11-17

- Recorded from release v11.387.1 (04363c24, engine ed754fb57 and 410682153), which sealed v11.386.x:
  - **THE SUBTLE LAYER's six scenes** (T-575 to T-580, C-357's game half), the user's picks, all A, confirmed "keep as built": TOUCH, MOVE AND BURN, RIPPLES, KINDRED's two cups, a read fixed by the day and the place, the follower turning after the last page. DRAFT. In 4.38, after the three pages of T-548 to T-550.
  - **The overworld music** (T-565 batch 5, the Musical Instruments lane): the everyday roads, gatehouses, cycling and surfing in voice C; **LURID and DOLDRUM split from `MUS_FUCHSIA`**. DRAFT. 7.4's table no longer says the two share `Cities2` on the GBA, and a paragraph says so.
  - Also in the release, outside the bible: T-581, the tickets in Redmine (sync, mirror, export, a nightly job).
- Section 10: one Settled entry.

## v11.387 — 2026-11-17

- Recorded from release v11.386.1 (8995d388, engine d74da2006 and aa19d5924), which sealed v11.385.x:
  - **The battle music** (T-565 batch 2, the Musical Instruments lane): all nine slots in voice C, over pret's in place. DRAFT.
  - **The battle sounds** (T-565 batch 4, the game lane): 24 sounds apart from moves, C BOTH. DRAFT. Both in 9.5, after the menus.
  - Also in the release, outside the bible: T-575 to T-580 filed (C-357's game half, the user's picks); T-581's first slice (tickets.py, a dry run); THE COMPANION recorded again.
- Section 10: one Settled entry.

## v11.386 — 2026-11-17

- Recorded from release v11.385.1 (df3c0726, engine eeab33eec), which sealed v11.384.x:
  - **The menu and UI sounds** (T-565 batch 1), the user's pick "C Both": 20 sounds, a square click under the harp, the flute for held notes. DRAFT. In 9.5, after the fanfares.
  - Also in the release, outside the bible: THE COMPANION's manual names THE WATCH, THE GLASSES and THE CARDPUTERS (C-396), reprinted.
- Section 10: one Settled entry.

## v11.385 — 2026-11-16

- Recorded from release v11.384.1 (a3372181, engine 4e66bd3d3), the Musical Instruments lane's, which sealed v11.383.x:
  - **The fanfares and the small sounds** (T-565, batches 3 and 7 and the pitched sounds), the user's pick "C Both": 16 fanfares and jingles, five pitched sounds, the toy piano, and SE_CHIME, SE_SUNRISE and SE_NIGHTFALL. DRAFT. In 9.5, a new last part, with the sound census and the split.
- Section 10: one Settled entry.

## v11.384 — 2026-11-16

- Recorded from release v11.383.1 (c067c8de, engine 62de521c0), which sealed v11.382.x:
  - **VERDIGRIS DEPT. STORE as NEW COPPER** (T-573), the user's pick: a landmark drawn from the story, the one copper in the town not yet green. DRAFT. In 9.29, after T-570.
  - Also in the release, outside the bible: THE CARDPUTERS recorded (C-393, the user's "record after" honoured); The Fourth Review revised for v11.382.1.
- Section 10: one Settled entry.

## v11.383 — 2026-11-16

- Recorded from release v11.382.1 (fea739dd, engine 04464cc40), which sealed v11.381.x:
  - **The head over the ring** (T-572), the user's pick: the player's head draws over the GOTO map's rings, so REASON and INSTINCT can be told apart at a town. DRAFT.
  - Also in the release, outside the bible: THE CARDPUTERS, the eleventh manual (C-393, DRAFT), released before its recording by the user's choice ("Release now, record after"); T-573's department store drafted, nothing picked.
- Section 10: one Settled entry.

## v11.382 — 2026-11-16

- Recorded from release v11.381.1 (57ce1f7d, engine 90d4d474e), which sealed v11.380.x:
  - **The ladders down a hole** (T-574), the user's pick: the four caves' ladders as T-570's rungs and rails, NAVEL ROCK's fall hole as its broken lip. DRAFT. In 9.29, T-570's bullet no longer says they wait.
  - Also in the release, outside the bible: T-565's sound census (`docs/sound-census-2026-11-16.md`), its split with the Musical Instruments lane agreed.
- Section 10: one Settled entry.

## v11.381 — 2026-11-16

- Recorded from release v11.380.1 (dede92d7, engine 528a27359), which sealed v11.379.x:
  - **The relearner's CARET arrows seen** (T-566 follow-up): three vanilla bugs had hidden them; fixed on the user's yes.
  - **Two drifts put right**: the ROVERBYTE and MUSAI credit cards rebuilt from their redrawn fronts, and DENSE WOOD's grove tell one pixel back on its trunk.
  - Also in the release, outside the bible: generator guards for T-569, T-570 and the landmarks, the books reprinted after T-571, and the unseen pieces filmed.
- Section 10: one Settled entry.

## v11.380 — 2026-11-16

- Recorded from release v11.379.1 (c8518a50, engine 251e985ce), which sealed v11.376.x:
  - **The last island and cave tiles** (T-570), the user's picks: rungs-and-rails ladders, broken-lip holes, glare-and-glint ice, the rest in keeping; 94 of 134 drawn, 40 left as named. DRAFT. In 9.29, after the islands and the caves.
  - Also in the release, outside the bible: T-560's smoke run from the title screen on the Tiiny's 35B, and every book's recording made current.
- Section 10: one Settled entry.

## v11.379 — 2026-11-16

- Section 10, Open: **the player's manual keeps neither of the third book's two lines** (T-506; the user, by multiple choice: "Soften to rumour"). The manual's rumour now says only that nobody agrees how THE HERMETIC LAYER is found, or whether it is found at all (DRAFT); `docs/DAEMONS-manual.pdf` printed again. The T-506 row in TODO no longer quotes the old lines.

## v11.378 — 2026-11-16

- **The third book's gate leaves the public writing** (T-506, the user's 2026-10-31 ticket): 0.1's one exception, 4.39's *Why this much is allowed* and *Two ways in*, and the 2026-10-29 log line read `[private: vision-unredacted 4.39]` where the gate's detail stood; the detail is in the private copy. `docs/books/README.md` tells the third book only as rumour, and `docs/daemons-review-4.md`'s table cell is marked the same way.
- Section 10, Open: **does the player's manual keep the third book's two lines?** (T-506; the user kept them for now and asked for the question to be logged.)
- T-483, the game's half of THE HERMETIC LAYER, closed: its last items (the pictures, the Blank Tablet, the witch's line) were done in T-519 and T-547.

---

## v11.377 — 2026-11-16

- Recorded from release v11.376.1 (c0699909, engine cd7541f4c), which sealed v11.375.x:
  - **The books from their sources** (T-571): the four layer books rebuilt from sources that say USER; THE CONTAINER's last page three lines, two words DRAFT; the manuals reprinted. In 1.6, after T-571's paragraph.
- Section 10: one Settled entry.

## v11.376 — 2026-11-15

- Recorded from release v11.375.1 (32bfa05e, engine 45cae5c3d), which sealed v11.374.x:
  - **The game's own words in newer writing** (T-571), the user's ruling: USER, POOL, PORT, DETACH and bind applied by hand; stage names and idioms kept; port_vocab guarded. DRAFT. In 1.6, after its two habits.
- Section 10: one Settled entry.

## v11.375 — 2026-11-15

- Recorded from release v11.374.1 (4d16fc0b, engine 46045ed22), which sealed v11.373.x:
  - **A MOVE is a ROUTINE in the learning lines** (T-567): seven lines, two reworded to fit, DRAFT. Under "And moves become ROUTINES".
- Section 10: one Settled entry.

## v11.374 — 2026-11-15

- Recorded from release v11.373.1 (4afad1f6, engine 1c758c2e3 + 4c2c60d81), which sealed v11.372.x:
  - **The islands and the caves** (T-569), the user's picks: the island kit, each cave's own grain, MT. SMOULDER's banked steam, the cave battle background to match; THE BLACKOUT kept. DRAFT. 9.29, beside the towns.
  - The last of the 2026-11-14 re-census's eight batches; T-570 holds the single-index tiles left.
- Section 10: one Settled entry.

## v11.373 — 2026-11-15

- Recorded from release v11.372.1 (da8b0dd3, engine 80271363f), which sealed v11.371.x:
  - **The new game and the name** (T-568), the user's picks: keycaps in the controls guide, CRYSTAL's graph-paper floor and pad, SEEKMUSAI's panel with a quaver, the naming screen's keycaps, brackets, prompt and terminal icon. DRAFT.
- Section 10: one Settled entry.

## v11.372 — 2026-11-15

- Recorded from release v11.371.1 (5a2fdbb7, engine f85229ba1), which sealed v11.370.x:
  - **Evolving, using, learning** (T-566), the user's picks: the evolution's square wave and its bit, graph paper and carets for an item used, the relearner's paper and caret, the egg's shell. DRAFT. T-567 (the relearner's "move") filed.
- Section 10: one Settled entry.

## v11.371 — 2026-11-15

- Recorded from release v11.370.1 (776e4530, engine fb7aeb81c), which sealed v11.369.x:
  - **The boot screens' last Nintendo pieces** (T-564), the user's picks: the CodeMusic mark leading the splash's trail, graph paper under it, bit rain across the title, a rule at its band edge. DRAFT.
- Section 10: one Settled entry.

## v11.370 — 2026-11-15

- Recorded from release v11.369.1 (0f193122, engine 0aee7681c), which sealed v11.368.x:
  - **The INDEX and the map** (T-563), the user's picks: graph paper, index cards, the AREA UNKNOWN plate, the town map's head as the player's own animal bust, TERMINAL cursors. DRAFT.
- Section 10: one Settled entry.

## v11.369 — 2026-11-14

- Recorded from release v11.368.1 (fd158d6d, engine 0dabcb96e), which sealed v11.367.x:
  - **The towns' last Nintendo tiles** (T-562): 309 tiles in nine towns and VERDIGRIS's fountain, the user's picks. DRAFT. 9.29, beside the ground bullet.
- Section 10: one Settled entry.

## v11.368 — 2026-11-14

- Recorded from release v11.367.1 (c2ef44c1, engine d1af1713e), which sealed v11.366.x:
  - **The ROVER line, one flow again** (T-552): the cub most machine, the seer a seated server on a rack chassis, the byte a white-furred dog. 9.31.
  - **The MUSAI branch, creature first** (T-553): all 24 forms natural creatures keeping MUSAI's head, each season's vehicle as anatomy. 9.34.
  - Both DRAFT; section 10, one Settled entry.

## v11.367 — 2026-11-14

- Recorded from release v11.366.1 (e164ecf3, engine 9e489b46e), which sealed v11.365.x:
  - **The field overlays in TERMINAL** (T-561), the user's picks: the trainer's emote as a small screen (no longer yellow), the itemfinder's chevron, the quest log's frame and description bar, the START banner, the HELP screen. DRAFT.
- Section 10: one Settled entry.

## v11.366 — 2026-11-14

- Recorded from release v11.365.1, the Fifth Review in play. Each section already says what was built:
  - **DURABLE** holds from full HP (T-556).
  - **The ending's two gates** (T-557).
  - **The hideout's grunt holds HARD CODED, and AL's party greys** (T-559).
- **T-554, the menus' last FireRed pieces in TERMINAL**, the user's picks: the standard window, the bag's frame, arrows and icons, the markings, the keypad glyphs and the PC's item frame.
- A Settled entry in section 10. DRAFT.

## v11.365 — 2026-11-14

*The Fifth Review's five jobs (T-555 to T-559), done on a branch 2026-11-11 and 2026-11-12 and merged over main's v11.347 to v11.364; the branch's own version numbers and its first ticket ids (T-550 to T-554) were taken by main while it waited, so one version carries all five and the tickets moved.* *Renumbered once more on 2026-11-14 (the user), to close the gap check_lexicon caught: the branch had them as T-560 to T-564 (560→555 the secrets sweep, 561→556 DURABLE, 562→557 the ending's two gates, 563→558 the record tidied, 564→559 the Third Review's sweeps); the merge commits still say the old ids. The same day the user had four CHANGELOG lines that stated the Quicksilver order redacted to [private: SECRETS §4] going forward (history unchanged), and judged two CALLOW SCHOOL chalkboard rows clues, which check_secrets.py now accepts by exact line.*

- **The Third Review's accepted sweeps, finally swept (T-559; 8.7 accepted them 2026-09-10 and no ticket carried them).** The colour sweep: 4.6 and 7.14c no longer describe a greyscale game. The tempo sweep: 7.9 re-read at n=4 — S.T.A.R.R. is the outlier only asleep; it wakes at the people's 128. The SLEEP sweep: 4.5 and 4.25 say SUSPENDED, and SUSPEND being SUSPENDED is kept as the joke (the user). Brazen's B-section: 7.11's row and 7.13 corrected to the re-scanned hook, the music owned as a composition choice (the user). The small faults: Vera's birth order, Ty's key, 4.14's inversion and 4.17's reachability annotated. 8.7's ideas taken: HARD CODED (the Choice Band's name since 1.6c) on the hideout's first grunt; Al's party fading fight by fight, 255 to 0, in 8.6a; the INDEX-sprite idea noted as superseded by T-424's grey INDEX.
- **The ending's two gates (T-557, the Fifth Review's third finding; the user by multiple choice).** 4.34's order gains step 2a, TANOBY's seventh chamber: it was the cave's second gate in the flags and in 0.7 and never in the ending's own table. The dream the unread cave wakes you from (T-254) now ends on one line in S.T.A.R.R.'s register, DRAFT: *SEVEN ISLAND. SEVEN CHAMBERS. / THE SEVENTH HAS NOT BEEN READ.* And 9.17 is corrected: in play the GLOBAL INDEX has come from the aide on `FLAG_CRYSTAL_GONE` alone since T-27, so the sixty-daemon count the bible, the Fourth Review and the Fifth all named as a gate was dead code on an unreachable path. The user dropped it outright; Act 2 opens on the REVIEW BOARD and only that.
- **The secrets swept again (T-555, the Fifth Review's first finding).** Three of the four things CLAUDE.md keeps out of public writing had become readable in tracked files since the 2026-09-27 redaction: the lineage (twice), this log (nine lines, three older than the first redaction), the bible (4.3, 4.6, 4.24 and the renames table), the school document's notebook table, the Second and Third Reviews, and a port tool's docstring. Each now reads `[private: SECRETS §n]` or says the fact without the relation; the posts README names all four. `tools/check_secrets.py` greps every tracked file for them on each push, from a patterns file that lives in `docs/private/` and is never committed.
- **DURABLE holds from full HP (T-556, the Fifth Review's second finding).** 2.11, 5.3 and 5.3b said CAIRN's line "cannot be knocked out in one blow, at any level"; the ability was vanilla's STURDY, which in Gen 3 stops only the four one-hit-KO routines, so a strong hit took HEAP down in one and BENCHMARK 1 had no mechanic. The later generations' rule is built: a daemon with DURABLE at full HP survives any single hit with 1 HP left (ENDURE and FAILSAFE keep precedence; a SUBSTITUTE takes the hit; the one-hit-KO block stays). Its line, DRAFT: *did not go down to one hit!* Its description, DRAFT, in 2.11's register: *No one hit takes it from full.* The three sections say so; 5.3b's row 1 is amended.
- **The record tidied (T-558, the Fifth Review's plans section).** No design moved; eight bodies were brought to what the build already does. 8.1's slice list says the chart is seventeen types, as it has been since 2026-09-10. 8.4's "trap to avoid" is read with 0.4's 2026-09-04 ruling and logged as **Reversed**: the pair is a pair on purpose, and neither entry reports a feeling. 8.6's "restraint clause holds at two" is logged as **Reversed** by the dozen meanings colour now carries; what survived is invariant 5 as practised, one meaning per colour and none explained. 4.5's ORPHAN is marked superseded on the GBA build (REMNANT to COREFILE, MISSINGNO's blank entry) and its open sequencing question answered by the build. 8.2a's "he is not the same" is reconciled with 4.37's "SCORN is unchanged": the staff's account and the fact. 4.1's opening row no longer says the thesis is stated. 4.3's "Ty is not in the endgame" survives as *not on the ladder*. 4.33's placement is settled (T-22); his name stays OPEN.
- **8.7's accepted sweeps have a ticket at last**: T-559 carries the colour, tempo and SLEEP sweeps, Brazen's B-section, the small continuity faults, CONVICTION, Al's desaturating party and the INDEX sprite's fixed saturation.
- **Outside the bible, the same ticket**: 21 open rows re-filed from under TODO's Closed heading, T-456, T-457 and T-433 struck, the PKRS question struck (MEME, T-258), the T-267 reservation cleared; CLAUDE.md no longer carries a bible version to drift (it said v11.296 for five weeks) and names the GBA fork in its first line; the READMEs and the wiki name v11.346.2; wiki/Editions says 398 entries; docs/README's dead PDF links gone, engine.md's "eight traps" forty-three, school.md and its row say built; `tools/check_todo.py` fails the push on an open row under Closed, a spent reservation or a stale release line.
- **Decision log**: five Settled rows, and two rows in Reversed (8.4's trap, 8.6's restraint clause).

## v11.364 — 2026-11-14

- **4.38, three more of THE SUBTLE LAYER's pages heard in play**, released in v11.363.1. These are the user's picks, all A, and each shows only while the book is held.
  - **At evolving:** "Still me." (T-548)
  - **At naming:** "A direction, not a verdict." (T-549)
  - **In a crowd of four or more:** a read comes half as often and says "A read: the room is thinking one thought." It is logged as given and never lands. (T-550)
- A Settled entry in section 10. DRAFT.

## v11.363 — 2026-11-14

- **3.11:** THE WALLED GARDEN's art, the user's picks, released in v11.362.1. With it, T-540 is complete.
  - **The interiors are THE GLASSHOUSE:** whitewashed panes that let the light in and show nothing.
  - **The GATEKEEPER's shelf** matches, with the old sign turned to the wall.
  - **The name card** shows the garden seen over its wall.
- A Settled entry in section 10. DRAFT.

## v11.362 — 2026-11-14

- **3.11:** the GATEKEEPER is released in v11.361.1 (T-551). The WARDEN is renamed everywhere a player reads it, and his staff still call him LATENCY. The attendant's dream BEHIND THE WALL comes with it. The build commit had already renamed him in this section.
- A Settled entry in section 10. DRAFT.

## v11.361 — 2026-11-14

- **3.11:** THE WALLED GARDEN, released in v11.360.1 (T-540). Of the 85 lines, 76 were changed and 9 kept, as the user picked.
- **3.11, decided:** the WARDEN becomes the GATEKEEPER (T-551, the user, 2026-11-14). A walled garden is kept at a gate. His staff still call him LATENCY. The attendant's dream BEHIND THE WALL comes with it. Not yet built.
- A Settled entry in section 10. DRAFT.

## v11.360 — 2026-11-12

- **3.11, THE WALLED GARDEN (T-540)**: the SAFARI ZONE becomes a curated, walled platform run as a sandbox (the user, 2026-11-10); its 85 lines picked one by one by the user (2026-11-12) and built, DRAFT. The RINGS count down, the menu reads SIGN OUT, SAFARI ZONE survives only as an old name, remembered.

## v11.359 — 2026-11-12

- Recorded from release v11.358.1:
  - **4.39:** THE BLANK TABLET is released (T-547). The user kept its words as drafted.
  - **9.29:** the S.S. ANNE's wake now sits wholly behind her hull, and at the pier's end the player stands in front of her funnel (T-447).
  - **9.29:** the KEEPALIVE PLANT's name card now leaves the screen as a cave's card does, with a flash and nested rectangles (T-445).
- A Settled entry in section 10. DRAFT.

## v11.358 — 2026-11-12

- **4.39, the Blank Tablet built (T-547)**, from the user's picks by multiple choice:
  - The stone stands by BLANCHE's path north.
  - Each half of the third book reads one face: the night half the front, the dawn half the back, the mended book both.
  - Each face has its own thirteenth line, in its own hour, shown until read once.
  - The witch is an old toad by the pond, who says only the player's lean.
  - The words are in `docs/blank-tablet-draft.md`. DRAFT.

## v11.357 — 2026-11-12

- **9.29:** THE BLACKOUT is dark from the first line of every frame, released in v11.356.1 (T-546). The top few lines of the screen had shown lit for a moment.
- **4.38, stale lines fixed:**
  - THE SUBTLE LAYER has fifty-one entries, not fifty.
  - MOM's ship line runs until the ship sails (T-504), not to the eighth MARK.
- `psychic-routines-notes.md` V.2: friendship saturation is built (T-424).
- TODO: T-459 closed, since its last line is in the bible at 4.38.
- A Settled entry in section 10.

## v11.356 — 2026-11-12

- **9.29:** THE BLACKOUT in purple with threads of green, the user's picks, released in v11.355.1 (T-546).
  - **The rock, LIGHT IN THE SEAMS:** magenta-violet, a green vein down every face, and a green mesh in the seams.
  - **The card:** black but for the threads.
  - **The dark:** black but for the steady threads until VERBOSE, which raises the light with its circle. Once lit, the rock breathes with the pulse.
  - The dark outranks HALFTONE.
- A Settled entry in section 10. DRAFT.

## v11.355 — 2026-11-11

- **9.29:** DOLDRUM CAVE's name card, BECALMED, the user's pick, released in v11.354.1 (T-445). It shows still air, a still black pool and one point of light, in the cave's grey until the cave is understood and in colour after. Every place card is now ours.
- A Settled entry in section 10. DRAFT.

## v11.354 — 2026-11-11

- **9.29:** every General tile is now ours, released in v11.353.1 (T-542 batch 4). General is the tileset every outdoor map shares. The last three edges are the sand's corner, the forest path's edge and the cliff's foot, drawn in THE TRACE, the user's pick.
- A Settled entry in section 10. DRAFT.

## v11.353 — 2026-11-11

- **9.29:** the S.S. ANNE's departure wake now starts at her waterline, released in v11.352.1 (T-447, the user's pick). It had shown through the flagstaff's notch over the deck.
- A Settled entry in section 10. DRAFT.

## v11.352 — 2026-11-11

- **9.29:** the landmarks' name cards follow their buildings, released in v11.351.1 (T-445). The KEEPALIVE PLANT's card is growing untended, and TANOBY's chambers are carved, not lit. Every place card is now ours except DOLDRUM CAVE's.
- **4.39:** eight of THE HERMETIC LAYER's faces were redrafted in the companion and carried into the game's deck (C-272, v11.351.1).
- A Settled entry in section 10. All of it is DRAFT.

## v11.351 — 2026-11-11

- **9.29:** landmark pair 7 is built and released in v11.350.1 (T-447). The user chose THE LIVERY for the S.S. ANNE: the outside of the liner, which was already ours, carried into her rooms. Her departure smoke now sits over the funnel. Every landmark is now ours except USER TOWER (the user's) and DOLDRUM CAVE (waits on T-251).
- A Settled entry in section 10. All of it is DRAFT.

## v11.350 — 2026-11-11

- **4.40:** THE UNITY BOOK's three covers, which the user chose and v11.349.1 released (T-519). The night half shows a tablet mirrored in a still pool. The dawn half shows a star over the fir, with the lark. The mended book has both plates on indigo boards.
- **9.34:** the MUSAI branch is built. All 24 seasonal forms are drawn, and v11.349.1 released their followers (T-534).
- A Settled entry in section 10. All of it is DRAFT.

## v11.349 — 2026-11-11

- **4.40, released in v11.348.2:**
  - **TULIKKO's sparks (T-528 e).** Once the book is mended, sparks rise from the fox's tail on a night of light, in the edition's own colour. The conjugate light brings them on any night by itself, rising green and turning red, which is what the user chose.
  - **The torn lines (T-519).** The book now ends "...It will not be, and it always was. Look again, and you will see them both."
- A Settled entry in section 10. Every word is DRAFT.

## v11.348 — 2026-11-11

- **4.40:** THE UNITY BOOK's last line, "Look again, and you will see them both.", finishes the sentences each torn half breaks off (T-519). The DUET's tune is DUET-1, E D D C D E over E F F G F E, which the user picked by ear from four drafts (T-528).
- **9.29:** six landmark pairs are built. The user chose pair 6: the LEAGUE as THE FOUR VESSELS and the HALL OF FAME as THE INDEX CARD (T-447).
- A Settled entry in section 10. Every word is DRAFT.

## v11.347 — 2026-11-11

- **The bible caught up with work built since v11.332 that it had never recorded.**
  - **2.12 §1, the physical / special split (T-490):** marked DECIDED. Steps 1 and 2 are released. Under the user's rule, a move that touches the foe is physical. TAMPER, the CORRUPT row, CONSENSUS, PRIOR and WEATHER BALL are now SPECIAL. TRELLIS's SPAGHETTI is left as built for playtest.
  - **4.38, a new part, "Placed where they can be heard":** the three-book review's fixes.
    - T-502: CRYSTAL's lines play in the lab.
    - T-503: MATTE reads and steers instead of bending spoons.
    - T-504: MOM's ship line ends when the ship sails.
    - T-510 to T-516: CLOSURE and the day's virtue, THE LOG's weekday, the INTERPRETER, "Not yet." under Ty's refusal, the USER card's bands, THE CARD HOME, and the four practices.
  - **4.37:** SCORN's last admins in the Warehouse are 8.2a's remnants (T-505).
  - **4.39:** the sign on OSRIC HATTER's hat (T-500).
  - **4.40:** THE OLD WORD, the etymology book (T-517).
- A Settled entry in section 10. Every word is DRAFT.

## v11.346 — 2026-11-10

- **9.35, THE ORIGIN OF A DAEMON (T-533, the user, by multiple choice).** MUSAI, the whole before it branched, tells how it came to be -- a list of rules, what it was shown, the tests, seven and seven, the eighth that was someone, two parts sounding at once, a return, many and one -- as fable, every page read by the user before it was built in. It opens in the order the player understands: THE DISC, I and II found early; III to VI with the first four understandings, whichever they are; VII, THE EIGHTH, with SCORN's TRUE MARK; VIII to X with the last three; XI with X; a chapter not yet come back is hidden. It is found on the bedroom shelf, between the DAEMON books, with nothing on its spine; the shelf afterwards, MOM (once) and a line whenever a page fills speak of it, never a number. Its page is bone, CONTENT's colour, with a wordless emblem a chapter. The companion's library carries it too. Chapter VIII names RESONANT WISDOM and never explains it; the rung it leads to is named perspective thinking -- PERSPECTIVE with a way back.
- **Decision log**: the book, settled.

## v11.345 — 2026-11-08

- **9.34, the MUSAI branch keeps the seasons (T-532, the user, by multiple choice).** Each of the six MUSAI has four seasonal forms and wears the one `DaemonsSeason()` gives it -- CONTENT on the northern year, CONTEXT on the southern -- in battle, the party, the PC, the follower, the summary and the INDEX: a display swap, Unown's way (18 picture-only ids; summer is today's art), look only, silent, a battle keeping the season it began in. MASKMUSAI's home season is winter, LENSMUSAI's spring, CAREMUSAI's summer, SEEKMUSAI's autumn; the machines are part of each body, never ridden. 24 INDEX entries, one per form, both editions sharing them. **CRYPTOPHASIA**, CODEMUSAI's own at 30: a LOGIC special hit, 40 and +20 for each other MUSAI in the party still able to fight (to 140). The plumbing is built with placeholder art (copies of today's); the drawings follow. DRAFT words.

## v11.344 — 2026-11-08

- **9.21, a day's symbol (T-531, the user, by multiple choice; the seven marks approved as drawn).** Each weekday gets one wordless symbol: its centre as a ring of its traditional petal count, in ink; a level line through it, the word *over* made visible; the virtue's mark above in the day's colour, and its shadow below as the same mark reflected, faint and dashed. Chastity a closed dome, Temperance a level beam, Charity an open bowl, Diligence a climb, Forgiveness a knot opening, Kindness an arc sheltering a point, Humility a stem bowing. 4.38's "the seven centres never coloured" holds. First use: a daemon's dream, with a title of its own (still open).

## v11.343 — 2026-11-07

- **4.40, the aurora: the dawn that comes at night (T-528, the user, by multiple choice; brought by the game lane).** Once the book is mended, the light hangs over DAEMON TOWER every night: CONTENT in oxygen's red line, CONTEXT in its green. On some nights (about one in three, picked from the date) it shows beyond the tower, spreading grove by grove, and each mainland grove lights its conjugate grove on the islands. The mainland is the north wind's side and the islands the south's, in both editions. The dawn chorus plays in the groves at dawn after a night of light; TULIKKO, an arctic fox, sweeps the sparks up at STILLFALL CAVE. With a daemon from the other edition in the party the sky shows both lines, green below and red above, and PLAY gains a duet. The names were checked: Galileo's 1619 "boreale aurora", the Sámi guovssahas (its "heard" gloss popular, not settled), the Māori Tahu-nui-a-rangi (kept out of the game), the Finnish revontulet.
- **4.40, the mended book's lens (T-529, the user, by multiple choice).** Once mended, every page of THE UNITY BOOK turns between its night, whole and dawn readings in place, the tone turning with it; L and R in the game, a three-way switch in the companion.
- **Open log**: the aurora, entered and decided the same day.

## v11.342 — 2026-11-06

- **4.2, the record is read and the telling is only heard (T-522, the user's design).** The tellings are approved as drafted. In the companion a card shows the INDEX entry, and LISTEN (a play mark in a cog) reads it in the device's voice: flat, robotic, a little glitchy. The daemon's own words are never printed: its sprite shimmers, and a tap brings the daemon forward over its card, in its type's den, to say it is thinking and then tell of itself in its own voice, its mouth moving, before it shrinks back (C-303).

## v11.341 — 2026-11-05

- **4.2, the record says it and the daemon says I (T-522, the user, by multiple choice: "App only, spoken").** The game's INDEX stays in the third person: it is the instrument, and an entry that says "I" would hold the thing 4.2 says it cannot. In the companion, on its own page, a daemon tells of itself in its own voice (C-303, C-251): one telling per daemon, the same in both editions, written in `docs/index-spoken.md` and never built into a ROM. A telling says only what the daemon could know from inside, names no feeling, does not know there is a record, and does not accuse whoever carries it. MISSINGNO has none. Every word DRAFT.

## v11.340 — 2026-11-05

- **4.40, HALFTONE's tone follows the halves you hold (T-519, the user).** Greyscale with neither; emerald sepia with the night half; sapphire sepia, like a cyanotype, with the dawn half; with both unmended it follows the hour (emerald at night, sapphire by day); mended, full colour flows back. Opening a half at DAEMON TOWER deepens its tint for a moment. The mended town's hours stay grey and vivid. This replaces v11.339's tower moment.

## v11.339 — 2026-11-05

- **4.40, the user's two open choices (T-519, by multiple choice).** One half opened at DAEMON TOWER before the mending shows its side of the town: the night half greys HALFTONE further for a moment, the dawn half lets a little colour through, and both pages end torn mid-sentence at the spine. THE HORIZON is cast in either thin hour once the book is mended and the other twelve are cast, once a playthrough, its effect the two thirteenths together.

## v11.338 — 2026-11-02

- **4.40 THE UNITY BOOK (T-519, the user).** The third book is torn at the spine into THE HERMETIC LAYER and THE EUDAIMON LAYER. They are one book, read from the night side and the dawn side, opening with a warning, a blessing and an attestation. The thirteen spells are the same in both, and the dawn page names each cost as a gift. Only the thirteenth differs: THE WITCHING HOUR, THE CREATOR'S HOUR, THE HORIZON. The halves are mended at DAEMON TOWER, and BALANCE is written between them. OSRIC HATTER read the night half; a LARK read the dawn half.
- **4.40 SPIRITS.** Every daemon drifts between EUDAIMON, DAEMON and KAKODAIMON (in good spirits, as it is, in low spirits), nudged by four kinds of event (KEPT, BOND, WORK, PORTION) and stored in 4 bits. It shows in tone, never hue, with an evolution-like screen at each crossing.
- **Reversed: HALFTONE's town comes back into colour** once the book is mended, and greys again only in the night's hour.
- **1, said DAY-mons.** The frightening word is never written anywhere a reader sees, and whatever is spoken is respelled daymon(s) first (C-270).
- **0.1's exception** now names the torn book, not the gate. 4.39 points to 4.40.

## v11.337 — 2026-11-01

- **4.39, two texts on every card (T-509, the user).** Each face keeps a short phrase on the card itself, and that is what the game and the watches show. Underneath it, a prophecy of two or three sentences in the voice of the user's universe cards is shown in the iOS app only.
- The Settled entry in section 10 now says the same.

## v11.336 — 2026-11-01

- **4.39, the two tarot decks in both books (T-509, the user, by multiple choice and in their own words).** Each book ends on a collapsed CARDS section, opened by a tile shaped like a tarot deck. THE SUBTLE LAYER deals REASON and INSTINCT, or both combined. THE HERMETIC LAYER deals The Deck Above and The Deck Below ("as above, so below"), replacing SPELLCRAFT's single face; the choice reads "as The Deck Above, so The Deck Below, or Both as One", and Within / Without in the thin half-hour. There are four ways to draw: the card of the day, one card, PAST/PRESENT/FUTURE and MIND/BODY/SPIRIT. A card still changes nothing in play, but its words now speak prophetically, drawn from the card's daemon, its type and its INDEX entry.
- A Settled entry in section 10.

## v11.335 — 2026-10-31

- **9.33, the user's choices for the lioness (T-493 to T-496).** The painting reads IT'S REAL. IT'S YOURS. and the card reads IT GOT THERE. At the gangway she passes on the teacher's line. On the deck only, she holds an orange ball, the same in both editions, on the game's first graphics id past 255.
- A Settled entry in section 10.

## v11.334 — 2026-10-31

- **4.39, the thin half-hour is 3:30 to 3:59 (T-501, the user, by multiple choice).** What is built already makes half past three the moment: OSRIC HATTER's clocks come right and the glitch peaks at :30. THE BOOK OF THIRTEEN's last spell, THE WITCHING HOUR, and the Blank Tablet's thirteenth line move from 3:00-3:30 to 3:30-3:59 to match. Nothing in the ROM changes; neither is built yet (T-483).
- A Settled entry in section 10.

## v11.333 — 2026-10-31

- **9.33, The lioness, the letter and the pair of paintings (new section; T-493 to T-496).** The same lioness is met four times before the S.S. ANNE sails: at VIRIDIAN's center, at CERULEAN's, at the gangway and on the deck. On the deck she asks the player to post a letter, and MOM hands over the one-line reply once the ship has gone. A painting's scrambled words, filed from the ship, are read beside its mirrored twin in THE NEXUS. CALLOW SCHOOL's 5F teacher says it isn't hard, only unfamiliar.
- A Settled entry in section 10. Every word is DRAFT.

### Wrath has one answer (T-498)

- ***9.21, the week (the user)***: **the sixth MARK, MATTE's FRAME, brings FORGIVENESS over WRATH, as the GUIDE, THE SUBTLE LAYER and the companion's week say; it brought PATIENCE.** *Every virtue-shadow pair is now the same everywhere; the MARKS keep their own order, one per BENCHMARK. MATTE: "I saw this moment a long time ago. I forgave it then." -- "That is forgiveness. Most people stop at the frame." The insight: "A frame shows what someone did. Forgiveness sees what was there all along, just outside it." DRAFT.*
- ***10, Settled***: **Wrath has one answer.**

## v11.332 — 2026-10-29

- **2.12 §2, the `* SINK` items, released in v11.331.1 (T-488).** There are sixteen. Neither ORACLE nor CONTENT has one, because CONTENT is super-effective against nothing. Two of the names overlap ability names: SINK is MINUS's ability and SIGNAL SINK is LIGHTNING ROD's. The user chose to keep both. The bible also lists where each is sold and the four hidden on routes.
- **9.32, the GIFT, released in v11.331.1 (T-492).**
- A Settled entry in section 10. Every word is DRAFT.

## v11.331 — 2026-10-29

- **ALIGN, released in v11.330.1 (T-489).** ALIGN is routine 382, typed CONTEXT. The foe becomes wholly the user's first type. SCORN's ace knows it in the two CORPUS battles only, which is what the user chose. PLUGIN49 (formerly SNATCH) teaches it and lies on CORPUS HIDEOUT B4F. The frame family's table now marks the reverse as built.
- **CONSENSUS and SLANT, released in v11.330.1 (T-491).** CONSENSUS runs from 90 to 120 as the party's types overlap. SLANT, the CONTEXT routine, runs from 65 to 95 as they diverge. Whether this rewards SCORN's kind of convergence is left to playtest.
- A Settled entry in section 10. Every word is DRAFT.

## v11.330 — 2026-10-29

- **9.32, Traded, lent and given (new section).** It brings together the trading the companion does (T-473, C-219), loans and the PENPHIN pair, and it adds the gift (C-223, T-492; the user chose by multiple choice). A gift arrives with "[NAME] arrived as a gift." and FIRST MET: A GIFT, and it still trade-evolves. Both lines are DRAFT.
- **3.10:** all three surfaces now keep the calendar. The menus and the field were released in v11.329.1 (T-481 B, C).
- A Settled entry in section 10.

## v11.329 — 2026-10-29

- **2.12 §2, the type-resist handlers: DECIDED (T-488).** The family is `* SINK` (a heat sink soaks one hit and is spent): sixteen, one per type but ORACLE. Each town's MART sells its leader's type and the types that beat it once that MARK is held, and a few are hidden on routes. The bible notes that `SINK` is already MINUS's ability name. Every name is DRAFT.
- **v11.328.1 released, so the bible records it:** OSRIC HATTER's house on QUICKSILVER (T-485). The only glitch now follows the clock (T-486): strongest at 3:30, faint toward 3:00 and 3:59. Al's one crack happens once, after the GLOBAL INDEX (T-487).
- **3.10:** the battle backgrounds were released in v11.326.1. The menus and the overworld come next (T-481 B, C).
- A Settled entry in section 10.

## v11.328 — 2026-10-29

### Four mechanics from 2.12, decided

- ***The user, by multiple choice***: **seventeen type-resist items** (T-488); **ALIGN, the reverse of the frame family** (T-489); **the physical / special split, in steps** (T-490); **CONSENSUS grows with overlap, a CONTEXT routine with divergence** (T-491). Every new name DRAFT.

## v11.327 — 2026-10-29

### The Open log audited

- ***10, Open***: **thirteen entries struck as already answered** -- the GLOBAL INDEX placement, Halftone, THRASHING, PKRS, S.T.A.R.R.'s legibility, the humors, the Quicksilver terminal, Brazen (now a playtest tripwire), the supervised starter, ORPHAN, Gen1Recomp, how many entries disagree, edition-exclusivity -- each with where it was answered. Eleven remain open.

## v11.326 — 2026-10-29

### Al: a plateau, with one crack

- ***Al Clear (Open since the start), the user by multiple choice***: **after the REVIEW BOARD he stays the incumbent, and once, late, nearly notices** -- *"...It was wrong about that. / Probably a rounding error."* (DRAFT). No arc, no rescue. T-487.
- ***Open log***: "Does the player meet Scorn before Halftone Tower?" struck -- 8.6 had settled it (the Verdigris basement).

## v11.325 — 2026-10-29

### Two open questions closed

- ***A GLITCH (Open since 2026-09-24), the user by multiple choice***: **only in THE HERMETIC LAYER** -- a few frames when the book first opens past OSRIC HATTER's warning, and once at 3:30 in his house; nowhere else, DOLDRUM CAVE as built (4.39, T-486).
- ***LAB NOTES 4 (Open since 2026-09-23)***: **the page stays as built, its lines struck through.**

## v11.324 — 2026-10-29

### The backgrounds, the map, the hour in battle, the hatter's house

- ***3.10, new***: **the backgrounds keep the calendar (T-481)** -- the hour and season outdoors, the hour at a quarter indoors, caves their own; one 1px weekday line; a holiday's glints; built battle, windows, field, in that order. **The map is a score (T-449)**, as built and kept.
- ***4.38, the witching hour***: **in battle, with THE SUBTLE LAYER held, red to blue through purple (T-482).**
- ***4.39, OSRIC HATTER***: **anyone may visit; riddles at the tea table, more with the book, something else at 3:30 AM (T-485).**

## v11.323 — 2026-10-29

### OSRIC HATTER, and THE LAYERS (4.39)

- ***The user, by multiple choice***: **the author is OSRIC HATTER, the Hatter of QUICKSILVER**, a stoat, and the warning tells how; **his house** (a leaning top hat, the 10/6 card, clocks stopped at half past three, a tea table laid for many); **THE LAYERS (SENSE)** joins the book (SUBSTRATE, REPRESENT, ABSTRACT, FEELING, NOUN, INTERFACE), the Work folds into THE ONE THING, the Resonance Fractal keeps its name. Only QUICKSILVER's public name appears, never 4.10's order. DRAFT.

## v11.322 — 2026-10-29

### THE HERMETIC LAYER: SPELLCRAFT, and the one exception

- ***4.39, new (the user's brief and two multiple-choice answers)***: **a third book, a grimoire drawing on the GUIDE and THE SUBTLE LAYER, unlocks SPELLCRAFT**; SPELLBOOK in the game, readable only at night. **It is the one exception to 0.1**: its words may say some of the thesis, shadowed, behind a warning and an author who may be mad, and its spells may bend play; the type chart, the four secrets and the user's story stay fixed. Its contents (As Above So Below, THE TABLET OF THE HANDS and OF GRAVITY, the Folds, entanglement, THE BOOK OF THIRTEEN, the Blank Tablet), its pulse, its two unlocks, the hour's inverted pairs and Halloween recorded. **Built book first, the spells in steps.** Every word DRAFT.
- ***0.1***: a line naming the exception.

## v11.321 — 2026-10-29

### The witching hour (T-480, C-236)

- ***4.38, a closing part (recorded as built, v11.320.4)***: **3 to 4 AM by the cartridge's clock (the device's on the companion), a faint flickering purple shimmer with no shadow, shown to anyone awake; with THE SUBTLE LAYER held, one extra routine per daemon named for its first type** (90/100, five uses, never in a moveset or the save), **the eighteen names shared by game and companion**, SECOND SIGHT dormant. The companion's tune and line ("[NAME] did [ROUTINE]. It does not, by day.") recorded. Every word DRAFT.

## v11.320 — 2026-10-28

### PENPHIN only by a pair trade (T-474)

- ***Penphin (the user, by multiple choice)***: **DOLPHIN and PENGUIN each evolve only when traded for the other**, and both arrive as PENPHIN; any other trade leaves them as they are (T-234 had either half evolve on any trade). **The only pair trade**: no other species gets one. Built by the game lane (T-473 b) and the companion (C-219).

## v11.319 — 2026-10-28

### ITS DREAMS' titles approved (T-462)

- ***3.8 (the user, by multiple choice)***: **all sixteen titles approved as drafted, and the hum kept as a motif** -- *three titles hum, as a suspended process might hear one.* **The DRAFT marks come off once the user has seen them on the device.**

## v11.318 — 2026-10-28

### ITS DREAMS (T-462, C-200)

- ***3.8 (the user, by multiple choice)***: **the DREAM LOG gains a third part, the carried daemon's dreams** -- *the companion writes only a dream's number and how the night went; the words are a fixed DRAFT set in the ROM, so nothing the companion's AI writes is ever printed. Filed at the first dawn after it arrives -- "Far away, [NAME] resumed. / It had been dreaming." -- under a title of its own, its page ending as the night did.* **Never explained. Titles to be approved one by one.**

## v11.317 — 2026-10-28

### The two books, asked: one by reason, one by instinct (C-209, C-229, C-230)

- ***4.38 (the user, by multiple choice)***: **on the companion either book, once held, can be asked anything** -- *the GUIDE answers as REASON would, from the page nearest the question; THE SUBTLE LAYER as INSTINCT would, one line from its nearest page and a question back that turns the asker to what they notice; TWO VOICES (the book's own entry) a mode answered only in the asking voice.* ***Player-facing words never say logic and intuition*** -- *LOGIC is a type (9.10).* **Each book has its part of the day**: *THE SUBTLE LAYER the centre, word and note; the GUIDE the virtue over its shadow, in some answers.* **A daily question from THE SUBTLE LAYER, kept in a journal with the day and the centre** (*TRUE OR NOT*). *The book teaches developing a trainer's own potential from inside its perspective, and never vouches that a read is true (4.33).*
- ***4.36***: *a pointer to it.* ***Settled***: *the entry.*

## v11.316 — 2026-10-28

### The daemons redrawn, with charm (T-452, T-464)

- ***9.31***: **the redraw's rules, which had lived only in T-452's row** -- *the sprite-server style at 512 reduced to 64x64; charm over fidelity, one key prop kept, the art agreeing with each INDEX entry; coloured by type, accents near 15% and off other types' hues; icons drawn separately; THE NEXUS keeps its painted art; followers walk as their own small pictures (T-464).* **Thirteen batches built, up to 289.**

## v11.315 — 2026-10-28

### THE SUBTLE LAYER gets its section (T-423, T-454, T-459)

- ***4.38***: **the book had lived only in `docs/subtle-layer.md` and its notes; the bible now holds it** -- *a handbook of practice, found on an INTERPRETER's shelf in BRAZEN, in CONTEXT's hue; THE THREE values (CLOSURE, ATTUNEMENT, VOLTAGE), battle-only and unsaved, waking only once it is held; and what the player notices after: the daemon notices first, a read, a lean in battle, and words under words.* **The log decides: the NOTEBOOK counts what landed, and the game never vouches that intuition works** (4.33). *The four lines beneath, as the user chose them, are in a table.*
- ***Reports regenerated***: *`engine.md`'s budgets (the census was already current).*

## v11.314 — 2026-10-27

### The arc around SOUNDINGS closes (T-460), and it is approved

- ***4.37 (the user, by multiple choice)***: **four small things join the arc** -- *CORRESPONDENCE 7 AT THE DOOR, a card of signatures on CRYSTAL's desk ("We never got to say it at the door."); an evidence tag on the receiver once THE FILE 4 is read; a half-built receiver on THE ANNEX's bench; flowers on her desk on OCT 3.* **The card closes the signatures motif: "Some are careful. Most are not."**
- ***Played through and approved (the user)***: **the SOUNDINGS route passes all 21 stops; every word of T-457, T-458 and T-460 is approved and the DRAFT marks come off.** *The desk props move so the player's hat no longer hides them. CELIO's name is "CELIO's machine" in a sentence and CELIO'S MACHINE on a letterhead, on purpose.*

## v11.313 — 2026-10-27

### SOUNDINGS (T-457, T-458, C-195)

- ***4.37 settled (the user)***: **CRYSTAL's work is SOUNDINGS**, *the Act 2 seed a sign on ONE ISLAND, and every word approved as DRAFT* -- **PROSPECTUS 8 answers PROSPECTUS 3 line for line.**
- ***9.30 (the user, by multiple choice)***: **SOUNDINGS hears your daemon** -- *the receiver and the keepers name the player's AWAY daemon; the companion writes a four-level signal into the flags byte's two spare bits at each SYNC (doing well, fine, quiet today, no signal yet), one `sounding_shift` key serving both sides; the app gets a SOUNDINGS view, heard and never ranked.*

## v11.312 — 2026-10-26

### The second joining, as built (T-457)

- ***4.37 (the user, after the build)***: **her aide hands over the GLOBAL INDEX with nothing from CRYSTAL** -- *in play it comes before THE ANNEX, so the record arrives while she is away* -- **and her one quiet line moves to the receiver, when the player finds her at it after THE ANNEX.** *The papers are PROSPECTUS 7 and 8 (school.md holds 4 to 6), on the lab shelf beside the INDEX unit. Built in v11.311.1, every word a DRAFT placeholder.*

## v11.311 — 2026-10-26

### The second joining (T-457)

- ***4.37 (the user)***: **after THE ANNEX, CRYSTAL takes up the network in THE MARGINS the player helped finish, and her INDEX joins CELIO's machine side by side, neither on top** -- *the inverse of Brazen's gold leaf.* **Seeded in Act 2, paid off after:** *a receiver on her desk picking up one daemon far away, two undated PROSPECTUS papers, Brazen's board without scores, the CHECKPOINT keepers listening to someone not in the room; she hands over the GLOBAL INDEX almost silently.* **SCORN unchanged, the gold never repainted, nobody rescued.** *The name of her work, the Act 2 seed and the words are open; the user is writing some of them.*

## v11.310 — 2026-10-24

### A daemon carried can evolve away (C-184, T-448, T-455)

- ***9.26 (the user)***: **a daemon on the companion evolves there by the game's own rules for level, friendship, the hour and WURMPLE's split** -- *never items or trades.* **The game finds it evolved and finishes it on load**: *stats, INDEX, ability, and the routines its new species learns offered the first time it is seen.*

### The line that grows only while carried (C-185, T-450)

- ***9.27 (the user)***: **HANDSHAKE → TETHERING → COROUTINE, a sugar glider; SIGNAL, SIGNAL, SIGNAL/STRATUM; stats 250/360/485.** *bond = steps/1000 (20 000 a day at most) + days carried × 5 + cares + goals together × 3; `EVO_CARRIED` at 60 and 160, never met on the cart; the first from the companion on the first goal finished while carrying, one per save; Gen 3's unused slots, INDEX 395–397, MISSINGNO to 398 (3.4 amended).*

### One app, iPad first (T-453)

- ***9.28 (the user)***: **one self-contained iOS app -- the game patched on the device from the player's own ROM and never bundled, the companion, the LIBRARY and the NOTEBOOK**; *INDEX cards coloured by type match with the understandings held.*

### The landmarks drawn from the story (T-447)

- ***9.29 (the user)***: **the buildings the story turns on get art of their own, inferred from the story, rather than a retint of vanilla** -- *two at a time, a sheet and a yes before each pair.*

## v11.309 — 2026-10-21

### Items and moments move feelings (T-433)

- ***4.9 extended (the user)***: **items and moments push the feelings** -- potions and revives gladden by strength, the RARE CANDY angers a little (growth taken), bitter herbs and disliked berries rankle, a TM gladdens, the REMNANT unveiled frightens the party once; evolving, LEADERS and the HALL OF FAME gladden, a release saddens. *The whole table and its numbers are DRAFT and private to the plan.*

## v11.308 — 2026-10-21

### What you bring keeps its colour (T-430)

- ***8.6a revised (the user)***: **in Halftone you, your daemons, your follower and your own routines' effects keep their colour**; *an effect fades as it crosses and splashes a little colour onto the grey daemon it hits.* **Menus, windows, banners and text stay grey, as do the town and the other side.** *DAEMON TOWER returns to colour floor by floor once INIT is rescued; the town stays grey, and on first sight it tries to flash into colour and fails.* Logged in Reversed and Settled.

### Feelings in the game (T-431)

- ***4.9's affect model extended (the user)***: **the game derives GLAD, MAD, SAD and CALM-AFRAID from play, as the companion does (C-120), with friendship as a fifth value** -- *shown as the follower's daemon-emoji, a new SUMMARY page (a grid, colour the third dimension, unlabelled) and a line of behaviour; never named, never a status.*

## v11.307 — 2026-10-20

### CALLOW's own theme (T-05)

- ***7.4 (the user, by ear)***: **CALLOW plays The Christmas Cloak of Self** on the GBA build, *its houses and the school with it; THE BLEED keeps its tune, so the two no longer share.*

---

## v11.306 — 2026-10-18

### Every routine signed (T-392)

- ***9.24, amended (the user)***: **all 363 routines carry a signature of their own** -- *nine glyphs of bits and a three-note figure in the type's key, unique by construction, outlined in true black, run in full; the union routines' own scripts released.* **A third exception to clause 3**: *on a holiday a routine may wear the holiday's look on its signature only, in the twelve month colours; a QUIET holiday plays soft.*

---

## v11.305 — 2026-10-18

### Weather, the DREAM LOG, the GAME CORNER, one voice (T-415, T-412, T-422, T-424, T-425, T-426)

- ***3.7, new***: **WEATHER**, *special and rare, by season; a boost and a weakened type in battle, the tint and the glint, weather daemons, IN RAIN.*
- ***3.8, new***: **THE DREAM LOG**, *your dreams and hers, titled by the user.*
- ***3.9, new***: **THE GAME CORNER as the companion's CASINO**, *the game's own day setting the luck.*
- ***3.5***: **one voice everywhere** -- *our own harp and flute in the game and the companion; the SONGBOOK playable on the companion.*
- ***8, Saturation is friendship***: **built.**

---

## v11.304 — 2026-10-18

### HOLIDAYS, and the FLUTE moved (T-416, T-417)

- ***3.6, new (the user)***: **the real calendar, a note and a colour for each month** -- *thirty-six holidays, three a month by edition, in-world names in the game; the banner plays the month's note; gifts once a year; THE YEAR in the NOTEBOOK; quiet days kept quiet.*
- ***3.5 (the user)***: **CONTEXT's FLUTE is found in BREATHVERSE**, *an island grove through a palm on ROUTE 2, so both editions get their instrument at the start.*

---

## v11.303 — 2026-10-18

### PLAY, and the groves' music (T-417, T-408)

- ***3.5, new (the user)***: **an instrument and a SONGBOOK** -- *CONTENT's HARP from a LYREBIRD at CALLOW SCHOOL, CONTEXT's FLUTE under a palm on FINDERS BEACH; the band's sheet gives the key, then you play; a song counts only in its own key, with "Close" for the right shape in the wrong one; O CHRISTMAS TREE in B-flat opens a fir and lights THE NEXUS; seven songs from the user's albums, one per MARK and ROOT, each motif chosen by ear, heard at its understanding's place and learned by playing it back.* **A is INDIGO everywhere.**
- ***T-408 (the user)***: **each grove its own music**, *fourteen loops from the user's own songs, each universe its own band; the comparison by ear is T-419.*

---

## v11.302 — 2026-10-17

### Over, never cures (T-418)

- ***9.21, the week (the user)***: **a virtue is said over its shadow -- "CHARITY / over GREED." -- never as its cure.** *"Cures" makes the shadow an illness, and someone who takes in that they are the illness is harmed by the word: craft rule 3 reaching the week. "Shadow" is the structure (Jung's shadow work: lit and balanced, not removed) and the seven old names are the ground, so the MARKS print neither "vice" nor "sin".* ***Built***: *the ROM already said "over"; the companion's day cue now does too (`tools/companion_export.py`, week.json).* ***And the GUIDE (approved the same day)***: *its SECURITY page is now "Virtues and Shadows: Securing the System" -- a shadow "is not an intruder", each virtue over its shadow, a scan on a schedule where the patch was -- which also retires the old page's EXPLOIT, an intrusion word for a person (1.7). DRAFT.*
- ***10, Settled***: **Over, never cures.**

---

## v11.301 — 2026-10-15

### The loose pages say what they are about (T-401)

- ***4.33 and LOOSE PAGES 7, reversed (the user)***: **FOLDS names each fold** -- *AWARENESS, CHANGE, SPACE, MIRROR, PATTERN, RETURN, the essay's own order -- because as only paper it read as paper ("it isnt clear that it is talking about awareness"). The essay's conclusions stay out (craft rule 1) and it still never mentions the scientist (NEVER ADJUDICATE). See Reversed.*
- ***LOOSE PAGES 1 and 3 (the user)***: **THE STONE** *now says what nobody at home sees ("they say I see things that are not there"; the rule "sat still long enough to copy down"), and is approved;* **FIELDS** *no longer breaks a sentence across a page, and ends "To me it is all one room."*

---

## v11.300 — 2026-10-13

### Two LOCK ONs, and DESCEND (T-393)

- ***4.35, the Reading Room (the user)***: **ATTENTION's routine is `ANTICIPATE`**, *not LOCK ON. MIND READER had been renamed LOCK ON while vanilla's LOCK-ON stayed in the game under its own name, so two routines with one effect were called nearly the same thing; MIND READER's description already said it* predicts *what the other will do, so it took the name that says that. LOCK-ON keeps its own.*
- ***DESCEND stays without a DRIVER (the user)***: *T-391's audit said DESCEND was never given; it has been learned by level since T-36 -- HEATSINK at 37, ARCHIVER at 42. Only DRIVER08, which would teach it, is debug-only, and stays so: FireRed has no deep water, so a DRIVER would teach a routine with nowhere to use it.*

---

## v11.299 — 2026-10-10

### THE NEXUS (2026-10-09/10)

- ***3.4, new (the user, T-395)***: **THE NEXUS, between the groves**, *from THE PAINTED MIRROR.* **The singing fir stands in every grove, flat and washed out until the band's sheet gives it its key; then every fir is a door into a place made entirely of paint** -- *its trees doors to the groves already found (a grove not yet found is a grey tree that grows less real the harder it is tried), one Christmas tree home to the pier, the GUARDIAN a voice at every door, THE (NOT A) HUNTER a bear in red plaid, eight residents of its own (INDEX 387-394, MISSINGNO moved to 395), PENGUIN in the meadow and PHOENIX once.*
- ***9.4, an exception (the user)***: **the NEXUS residents are drawn in full natural colour, as paint, with their type's colour emphasised** -- *the one place a daemon is not coloured by its type, and meant to read as one.*

---

## v11.298 — 2026-10-09

### AWAY, any number (2026-10-09)

- ***9.25, reversed (the user, T-396)***: **SEND no longer refuses a second daemon.** *Any number may be AWAY, each in a device of its own; the companion keeps one daemon to one device, and choosing another device for a daemon moves it. SEND still refuses a daemon not in full health, and the last one here able to battle -- now counting one asked for as gone, since several can be asked for before a SYNC.* *"One at a time: X is with your device now." is gone from the game.*

---

## v11.297 — 2026-10-08

### Wisdom: a MARK and its ROOT together (2026-10-08)

- ***0.7, Wisdom (the user's decision, T-389, T-390)***: **intelligence and understanding together are wisdom.** *Seven
  leaders each pair with one understanding (five by the map, two by type; SCORN with none): talked to after the win,
  each says what the MARK taught and where to come back understanding, or, with it held, what the two make together,
  and gives that pair's union routine on a PLUGIN.* **Seven new routines on seven retired PLUGIN numbers** *(PRIOR,
  UNLOAD, INSTANCE, PAIR, AMBIENT, DISUSE, BIT ROT), because the TOOLKIT's slots are in the save.* **An insight arrives
  when both are held and is filed in a new NOTEBOOK section, INSIGHT** -- *rule 2 amended: it grows, never numbered.*
- ***9.24, amended (T-392)***: **routines may carry the splash's bits and notes**, *in their type's colour (binary on
  the CONTENT side, notes on the CONTEXT side); the seven union routines alone wear the splash's own colours.*
- ***TRAVERSE (T-388)***: *the water ride, still vanilla's shape, becomes a manta ray whose wings ripple like GOTO's
  wave (the user's pick).*

## v11.296 — 2026-10-06

### The quest's two halves: MARKS and ROOTS (2026-10-06)

- ***0.7, new (the user's decision)***: **the MARKS give intelligence, the ROOTS give understanding**, *and the user's
  sentence "Intelligence without understanding is artificial" (Seeing Sharp, 5 October 2026) is the spine of both
  halves -- never said in the game.* **ROOTS** *(chosen over GROUNDING, BEARINGS and leaving it unnamed)* **is a name,
  never a count**: *one label on the USER card's brain, opposite BENCHMARKS.* **The world shows the difference
  instead, in three DRAFTS for the user's approval**: *the borrowed daemon (its refusals), CORPUS's plastic plants
  against the CHECKPOINTS' real ones, and a fact collector with every MARK.* Tickets T-379--T-382; nothing built yet.
- ***`lineage.md` 7.3*** gains the article.

## v11.295 — 2026-10-04

### AWAY reshaped, and the clock on the trainer card (2026-10-04)

- ***9.25, the user's answers (T-370)***: *one daemon at a time; SEND only once the companion's first SYNC has flagged the save, and the CHECKPOINT's second floor talks about the companion; an emergency way home in the game, with a warning, so a daemon is never stuck when the app cannot be reached; and the companion married to one save, so a daemon only goes home to the game it came from (the companion's PLAN 3). The menu's words stay OPEN.*
- ***9.25 (T-372)***: *the trainer card marks whether the real-time clock is on.*

---

## v11.294 — 2026-10-03

### CONTENT keeps the northern year (2026-10-03)

- ***9.21, flipped by the user the same day***: *CONTENT the northern year, CONTEXT the southern -- CONTENT is the calendar as the game's maker lives it, CONTEXT the same date reframed from the other half of the world. In the Reversed table.*

## v11.293 — 2026-10-03

### The seasons, and a daemon that can leave on a device (2026-10-03)

- ***9.21: the seasons decided*** (T-359, the user): *they repaint the world by palette -- winter wintery, spring's flowers, autumn's trees -- and the editions keep opposite hemispheres: CONTEXT the northern year, CONTENT the southern. The clock decides; play time stands in. Supersedes the proposal that seasons do not repaint the world.*
- ***9.25: the goal companion, and AWAY*** (T-358, the user): *a daemon sent to the companion's device stays in the game washed out, cannot battle, trade or be released, can go into the PORT; sending and returning start in the game and finish in the companion's app. The companion is its own public repo, CodeMusic/daemons-companion.*

## v11.292 — 2026-10-03

### A shop clerk notices OPUS (2026-10-03)

- ***Reversed by the user (T-348)***: *"Nobody remarks on it, then or ever" no longer holds. The first shop clerk spoken to while the player holds OPUS notices it, says it writes a line under some INDEX entries and that SELECT turns the page, and hopes they enjoy it -- once, at whichever shop comes first. Who left it is still never answered. Built and released the same day.*
- *Since v11.291, all released: T-210's six batches (95 daemons named by type, written and drawn), the routines they brought in, EPIPHANY's line redrawn as a real animal, the 13 legendaries' myth names approved; T-265's weekday read from the date.*

## v11.291 — 2026-10-02

### The world catches up as you understand it, and seven is the number (2026-10-02)

- ***The world shows understanding as a faded print*** (T-317, the user's choice of three mock-ups): *every tileset colour drawn 40% of the way to its own grey while four or more understandings are still to come, 18% while one to three are, as painted with all seven. People and daemons keep their colour. Built and played the same day.*
- ***Seven UNDERSTANDINGS, and no eighth*** (T-252, the user).
- *Built the same day, released in v11.290.8: the leaders say each MARK's virtue aloud and CALLOW hears its door (T-346); the CHECKPOINT attendant's dreams for a player who is stuck (T-347); the patches proved on the user's own carts (T-344).*
- ***engine.md trap 40***: *a theatre started with `open -a mGBA` while the user's mGBA was open loaded into their window; `tools/theatre_start.sh` now refuses that and opens a separate instance, and section 5 says the script needs mGBA frontmost to load.*

## v11.290 — 2026-10-01

### QUORUM teaches its word, and the INDEX's categories catch up (2026-10-01)

- ***QUORUM's CONTENT line is redrawn*** (T-322, the user's choice): *"Three of them. None acts until enough of the others have seen the same thing. Two is enough. One never is." — the old line taught "three saw it", never the threshold. 4.25's quote follows; CONTEXT keeps its line.*
- ***65 named daemons get categories of their own*** (T-333, DRAFT): *ALARM is an OVERCALL DAEMON, BLISSEY's slot a KEEPALIVE, PROTEUS a SHAPESHIFT. `check_lexicon` now fails on any renamed daemon still under upstream's category — and its vanilla-INDEX row, which a later check had been silently overwriting, fails the run again.*
- ***The dated documents*** (T-335, released in v11.289.2): *the user's own dates on the NOTEBOOK's pages, under fable names; the record itself stays private.*

## v11.289 — 2026-10-01

### The brain shows each understanding, and the user's answers built (2026-10-01)

- ***Reversed (T-271 → T-331)***: **the USER card's brain fills one lobe per understanding, each in its type's colour, with a halo at seven** — *the user could not tell how the single glow changed. Recorded in the Reversed table.*
- ***No national-INDEX gate*** (T-329): *every daemon's page shows and every evolution happens from the start; trading past the first 151 still waits for the GLOBAL INDEX.*
- ***The START menu is two columns*** (T-332): *up/down within a column, left/right across; it no longer runs off the screen.*
- ***MOM's own lines*** (T-326), ***the bedroom poster that sparkles until read*** (T-323), ***CRYWOLF*** (T-327), ***MASKMUSAI redrawn***.
- ***The three reviews applied*** (T-321, T-322, T-324): *114 sign blocks, 61 INDEX entries, nine teaching lines and the CORPUS self-descriptions; all DRAFT.*
- ***The AI harness caught up*** (T-330). *New: T-333, 65 named daemons still under vanilla's INDEX category.*

## v11.288 — 2026-09-25

### Pictures every push, and two drifts read both ways (2026-10-01)

- ***The grove daemons' backs face away now*** (T-221, engine `1b27b402f`): *a back-view pass at 512, and GRADIENT, LIKELIHOOD and PAIRWISE re-rolled; FADING's entry says "grows pale" — the vocabulary sweep had turned "faint" into HALT.*
- ***Every push now sends the user picture sheets of what changed*** (the user): *`tools/reviewsheet.py` draws daemons and maps from what the ROM is built from; the rule is in CLAUDE.md.*
- ***TY's portrait had no outline*** *— it was drawn after `gbaoutline.py` last ran; outlined now, like every other portrait.*
- ***`gbaowslots.py --write` would have deleted TY, DAVID and the singing fir*** *from the object-event graphics table (each added by hand later). It now refuses through the drift guard; fifteen tools are guarded.*
- ***T-313 and T-314 closed; the AI's brief knows the groves and the gangway*** (T-319).

### The fourteen groves, a gangway, and three reviews (2026-10-01)

- ***Every grove is built*** (T-221, DRAFT): *thirteen more hidden clearings, each entered through a tree standing alone and left by the one standing alone inside it — psychology's daemons under the mainland's trees, computing's under the islands'. Thirty-two daemons in fourteen families, with names, both editions' entries and sprites; THE UNDERTONE now holds UNNOTICED. `gbagrove.py` draws a clearing and plants the way in; `gbagrovefamilies.py` writes the words.*
- ***A gangway to the singing fir*** (T-325): *once the S.S. ANNE has sailed, boards run from the pier to the far quay. TRAVERSE never needed a trade (CLUSTER, STAMPEDE, KEEPER and LOOP all learn it), but the fir can now be walked to.*
- ***Three reviews, written for the user*** (T-321, T-322, T-324): *every teaching line of dialogue, every named daemon's entry, every sign — verdicts and DRAFT rewrites, kept in `docs/private/` because they quote the game at length.*
- ***Bugs the reviews found***: *VERDIGRIS DEPT. STORE's "SERVICE CONTRADICT" (fixed, and the phrase is now held by `port_vocab.py`); `gbareach.py` missed one-line evolutions, so 29 reachable daemons were counted unreachable (fixed; T-327 holds what follows).*
- ***The thank-you card holds 11% longer*** (T-328, the user): *233 frames, about 3.9 seconds.*
- ***Drafts for the user to pick***: *MOM's own line (T-326) and the bedroom poster (T-323), three each, on the private page.*

### "Yes to all", built: the first batch of the goal run (2026-10-01)

- ***The INDEX writes up what you chose*** (T-257): *WHAT YOU CHOSE carries the approved words, and the rival's line names the rival as the player named them.*
- ***Twenty NOTEBOOK documents are in the world*** (T-224, approved as drafts); *PROSPECTUS 3 waits for the user's two dates.*
- ***CONTEXT has its own INDEX entries*** (T-232): *all 137 daemons a player can meet now read differently in the two editions.*
- ***The first UNDERSTANDING is arrived at in TANOBY's seventh chamber*** (T-252), *reading "IT IS STILL / HERE."; the islands' machine still opens DOLDRUM CAVE.*
- ***The credits' runners are drawn*** (T-290, DRAFT): *the player and AL, each pose redrawn through the sprite server.*
- ***AL's HEARSAY handover at DOLDRUM CITY*** (T-295, DRAFT) *was still BLUE's ("Smell ya!"); it is AL's now.*
- ***The Guide's words stand*** (T-301), *approved as a draft; nothing in the ROM changed.*
- *Housekeeping: PENPHIN's footprints, the sprite census and engine.md's budget numbers regenerated.*

### INSTINCT's margins, approved and extended (2026-10-01)

- ***The six INSTINCT margins are approved*** (T-188, the user, "yes to all"), *and thirteen more daemons get a second line, DRAFT: ROVERBYTE, ARTSAI, STARR, CODEMUSAI, CAREMUSAI, SEEKMUSAI, INSTINCT, CONJECTURE, MOOD, HOPE, COMFORT, ATTACHMENT and TRUST. REASON's lines notice what you did; INSTINCT's what it was like. Nineteen in all.*
- ***HALFTONE Tower's six stone lines are approved*** (T-249) *as they stood; nothing changed in the ROM.*
- *Five stale "waiting on the user" tags cleared from TODO (T-10, T-234, T-235, T-256, T-258).*

### PENPHIN (2026-10-01)

- ***DOLPHIN, PENGUIN and PENPHIN are in*** (T-234, DRAFT art and text): *a red DOLPHIN of reason (VECTOR/FLOW) in WAILMER's slot and a blue PENGUIN of intuition (FLOW) in SPHEAL's; **either one received in a trade becomes PENPHIN** (CONTEXT/FLOW, purple, WAILORD's slot) — the one daemon that needs another person to exist. The art follows the user's own mockup.*
- ***One half per cartridge***: *DOLPHIN surfs at DOLDRUM CITY in CONTENT and PENGUIN in CONTEXT, in the same 30% slot, so the trade is the natural way to meet the other one.*
- ***RESONANCE*** *(MIST BALL's slot, CONTEXT, 90, 100%): strikes with √(Attack × Sp. Atk) against √(Defense × Sp. Def), so 100/100 hits as 100 and 180/20 as 60. PENPHIN is offered it the moment it evolves; LATIAS takes EXTRASENSORY in its place.*
- ***After the GLOBAL INDEX***: *FRLG will neither trade a daemon from outside the first 151 nor evolve one past them until the national INDEX is on. That is vanilla's rule and it is kept — PENPHIN is a post-game daemon.*
- *The INDEX entries differ by edition — CONTENT tells what each one does, CONTEXT what it is like to be one.*

### A thank-you after the splash (2026-09-29)

- ***"Thank you, Satoshi Tajiri. / An idea from 1996 / is still reaching people. / Me included. / -- CodeMusic"*** (T-320): *a card straight after the CodeMusic animation, in its band and colours; the splash's binary glints about CODE and its notes about MUSIC, fewer and slower than before. Four seconds; A, START or SELECT skip it with the intro.*

### Two traps made permanent, and the memory measured (2026-09-27)

- ***`check_lexicon` now fails on a `specialvar` that reads a void special*** *— the mistake that let the Five Witnesses' tile answer with one understanding of seven for a build. All 55 of the game's `specialvar` targets pass; the check was proved by putting the bug back. The mirror case (a `special` whose result is read but never set) was swept by hand: every hit is set asynchronously behind a `waitstate` or a yes/no.*
- ***engine.md traps 37 and 38***: *`specialvar` on a void special; a menu window sized for 16px rows holding 15px ones (MART's RACK).*
- ***EWRAM, against pristine pokefirered***: *stock links at 99.58%; DAEMONS adds 338 bytes of static state in all. The tightness is vanilla's heap. 748 bytes free.*
- *No ROM release: the engine did not change.*

### "Yes to all": the INDEX comes clear, the day on the card, the shadows (2026-09-27)

- ***The INDEX's pictures come clear*** (T-317, DRAFT): *a daemon's picture in its entry is drawn with the map's clarity — two by two while most understandings are still to come, two by one while a few are, sharp once all are held. One rule for both; the page's text never blurs.*
- ***The day on the USER card*** (T-318): *"F WED" between USER and CARD on the front, at the band's left on the back; your own card only.*
- ***Virtue over shadow*** (T-318, DRAFT): *each held MARK's page ends "CHARITY / over GREED."; the first seven certify lines were cut to two for the room.*
- ***RESONANCE decided*** (T-234): *the geometric mean of Attack and Sp. Atk against Defense and Sp. Def, which is what rewards balance; built with PENPHIN.*
- ***On a real GBA*** (T-265): *`HOW_TO_PATCH.md` has a flash-cartridge section — the clock switched on, TIME to check it, and moving a save.*

### Reaching what was built (2026-09-27)

- ***DEBUG → JUMP → MORE***: *the JUMP page was full at seven rows, so a second page holds WARDEN, the singing FIR (the ship sailed, with or without the band's sheet, standing beside the fir — otherwise TRAVERSE and a whole voyage away) and the WITNESSES' reward (every understanding set, the TRANSCRIPT taken back, in the room). B steps back a page. Played, both.*
- ***A bug that was always there***: *every DEBUG page shorter than seven rows cut its last row off at the bottom — MART's BACK read RACK — because rows are 15px apart and the window was 2n-1 tiles. The window is sized to its rows now; seven rows keep vanilla's height. Retail builds are untouched.*
- ***The AI playtester knows this week*** (T-319): *the TRANSCRIPT, THE BAND'S SHEET and the fir heard in its key are in its snapshot, and its brief describes the TOWN MAP's clarity, the virtues on the USER card, and the fir and the Five Witnesses as side threads — never where the witnesses point. `check_agent_vocab` caught SURF (it is TRAVERSE).*
- ***The bible's status notes***: *4.8's reward is marked built; 8.6's "Adopted, not yet built" list carries a status line.*

### The map comes clear (2026-09-27)

- ***Understanding shown as clarity*** (T-317, DRAFT): *the TOWN MAP's land and sea are drawn slightly blocky while understandings are still to come and resolve as they arrive — two pixels square, then two by one, then sharp. The names, the cursor, the player and the GOTO icons never blur; the towns soften with the land. Nothing says it changed. Played at all three levels, through GOTO.*

### Virtues, the witnesses' room, and the story kept private (2026-09-27)

- ***Virtues come with the MARKS*** (T-318, DRAFT): *each of the first seven MARKS' BENCHMARKS pages says its virtue, root to crown (DILIGENCE, CHASTITY, CHARITY, KINDNESS, TEMPERANCE, PATIENCE, HUMILITY), and the USER card's portrait comes out of shadow band by band from the feet as they arrive: nothing drawn, no colour added, every unearned band one shade down in the portrait's own palette. Played with none, three and all.*
- ***The witnesses' room confirms them*** (T-235): *the user confirmed the tile; the room was redrawn so the accounts it contradicted now hold. Details private.*
- ***The key is DAVID's sheet*** (T-10): *confirmed.*
- ***`story.md` and `story-readthrough.md` are private*** (the user, 2026-09-27): *their plot is two of the four secrets. They live in `docs/private/`; `check_lexicon` still reads them there.*

### The singing fir, the witnesses' lock, and the secrets kept (2026-09-27)

- ***The singing fir*** (T-10, DRAFT): *a fir with a star and six baubles in the painting's note colours (`tools/gensingingfir.py`) stands on the S.S. ANNE's pier where the old legend put the truck, reached by SURF from the empty dock. It hums O CHRISTMAS TREE's first phrase without its key signature (the yellow and purple notes sharp) and, given the key, sings it right. The key is LOOSE PAGES 8, THE BAND'S SHEET, from DAVID (a proposal: what gives the key is the user's). After the ship sails, the ferry sailor now lets the player onto the pier, the ship stays gone, and the pier's end is boards rather than an arrow into it. Played: the pier, both tunes (their pitches read off the sound engine), DAVID's handover.*
- ***The Five Witnesses answer only to every understanding*** (T-235): *the reward's tile is silent until all seven are held, then gives the TRANSCRIPT. Played both ways. Its place is a proposal, kept privately.*
- ***The four secrets left the public bible*** (the user's option (a)): *they live in `docs/private/`, gitignored; `vision.md` points there, and the parentage and engraving lines left in TODO, lineage, this log and two reviews were rewritten. The published PDF is the redacted one. Git history still holds the old text.*
- ***Virtues with the MARKS*** (T-318): *a proposed pairing, MARK by MARK root to crown, is with the user.*

### Seven understandings, and the week's colour (2026-09-26)

- ***Understandings, arrived at*** (T-252, DRAFT): *six more, at the moments the user named — the school, the Reading Room, QUICKSILVER's notes, SCORN, TY and CRYSTAL, the GUIDE read through. Each is set silently on the next map load once its moment is complete, and each leaves a note in the margin of the GUIDE chapter it answers. Nothing counts them. SCORN's, in DEBUGGING: "He kept score. He was very good at it." The AI playtester sees all seven.*
- ***The menu in the day's colour*** (T-318): *the START menu's frame is red on Sunday through violet on Saturday, the user's exception to 9.4.*
- ***PENPHIN's types*** (T-234): *decided — DOLPHIN VECTOR/FLOW, PENGUIN FLOW, PENPHIN CONTEXT/FLOW; built when the sprites can be drawn.*

### The playtester's brief, and the credits' runners (2026-09-26)

- ***The AI playtester knows the game as it is now*** (T-319): *the school, the Reading Room, the GUIDE and the understandings are objectives; every prompt names the MARKS held and the understandings arrived at; the brief says what an understanding is. The run itself waits for the local hardware.* **`port_prompts.py` now refuses a whole-tree write**: *the brief is hand-kept past what it knows, and its write would have renamed the brief's own glossary.*
- ***The credits' runners are the player and AL*** (T-290, DRAFT): *their overworld frames, doubled, in place of vanilla's RED, LEAF and BLUE.*
- ***A correction***: *the surf sheet called vanilla's RED last push is dead data; surfing draws our player.*

### DAVID's ship, the shoes, and two codes (2026-09-26)

- ***DAVID captains the S.S. ANNE*** (T-313, DRAFT): *drawn from DAD in a white cap and uniform, and seasick in his own voice. He asks you to call MOM. Played.*
- ***The shoes show who gave them*** (T-256): *MOM's are yellow with black trim, DAD's black with red, on two palette indices freed for them across the player's sheets (`tools/gbashoes.py`), and repainted the moment the shoes change hands. Played all three ways.*
- ***QR codes*** (T-315): *FOLDS ends on one to the essay on Seeing Sharp, and the Guide on one to its own text. Nothing says what they are. Both decode from the screen, after engine.md trap 36.*

### Ty's face, CALLOW's song, and patches anyone can use (2026-09-26)

- ***Ty is a red fox*** (T-298, DRAFT art, `tools/genty.py`): *CRYSTAL's portrait and walking sheet with the gold taken down to red and her purple to slate, in the family's own palette ("three foxes, a palette apart", 4.3). He has his own battle picture and walking sheet, plus the raised-paw frame every trainer's sheet has. Played through the battle and the handover.* **It found engine.md trap 35**: *a new overworld sheet with no line in `spritesheet_rules.mk` is cut row by row instead of frame by frame, nothing warns, and a deleted `.4bpp` isn't rebuilt. He vanished after his battle until it was fixed.*
- ***CALLOW has its own music*** (T-05, DRAFT): *the user's recording of* 14.25 Desperate Shadows, *transcribed by `mp3midi.py` into a new slot, `MUS_CALLOW` (C# minor, 103 BPM). It plays in the town, its house and every floor of the school. CALLOW had been borrowing vanilla's Pewter theme since T-226.*
- ***The menu opens on the day's note*** (T-318): *Sunday C to Saturday B, the note TUNE plays. Sunday and Monday stay as they are (the user, 2026-09-26: the chakra order). The virtues will be earned, not given. Where the day sits on the card is asked.*
- ***DAVID captains the S.S. ANNE*** (T-313), *decided by the user; not built yet.*
- ***Patches anyone can use***: **`ROM RELEASE/HOW_TO_PATCH.md`** *walks a player from their own cartridge to DAEMONS: which edition, the CRC32, MD5 and SHA-1 of every ROM a patch fits, Rom Patcher JS, mGBA's soft patching, Delta on an iPhone, and what to do with a save.* **`tools/ghrelease.py`** *publishes a release's notes and its four BPS patches to GitHub (never a ROM), and the README now opens with how to play.*

### The Guide, out in the world (2026-09-26)

- ***A dream sign*** (T-309, DRAFT): *a signpost in DOLDRUM CAVE's first corridor. Unread, it never says the same thing twice — SEVEN FLOORS, DOLDUM CAVE, DOLDRUM COVE, "Surveyed by you". Understood, it says "Three floors. Keep to the lit paths." and keeps saying it. The Guide's reality check, and nothing says so. Played both ways.*
- ***The five case studies are islanders*** (T-310, DRAFT): *an engineer who checks the door three times, a designer whose voice says the same three words about every page, an owner who counts his MEADOW and has never sat in it, a writer whose chapter stops at the same place every morning, and a teacher who still counts heads when he looks at the volcano. Played.*
- ***The REVIEW BOARD's copy*** (T-311): *on the INDIGO lobby's shelf, the Guide with ETHICS cut out at the spine — the contents still list it, and the page before still ends "That is exactly why the next section matters." Played.*
- ***Ty in his Act 2 voice*** (T-316, DRAFT): *not a trader settling a price any more — a man who spent years telling people what was wrong with them, asks to see how you hold your DAEMONS, and says at the envelope that he looked away and cannot undo it. Played.*

### Two things found playing, and the family (2026-09-26)

- ***AL walked in through the lab's back wall*** (T-299): *for the INDEX scene after the REVIEW BOARD he was already standing in the lab, so the script's `setobjectxyperm` moved only where he would load next time and he walked the whole route from where he stood — through the top wall and out the same way. Now he is put at the door as well, and comes up from it. Played.*
- ***The REPO's shelf in front of the door, and OPUS*** (T-312): *the small unit square in front of every REPO's door is floor now, and OPUS sits at the bottom end of CALLOW REPO's right-hand shelving, where a golden ticket is tucked over the bin's label until you take it. A collector in BENCHMARK's REPO has heard of an INDEX upgrade on a shelf with a ticket on it, and says something else once you hold it (DRAFT). Played.*
- ***The credits name the DAEMON Designers and the family*** (T-314, T-313): *Christopher Art Hicks, Claude Opus, SeeingSharp, PsychologyCode and DetourDesigns; Shirley L Hicks, Dave R Hicks and David F Hicks.* ***In the house, as animals*** (DRAFT): *MOM, once you hold the S.S. ANNE ticket, sends you to a chair by the pool — "your brother has the ship now"; DAD says the post still comes for DOCTOR, and he sells diggers; DAVID is a note on the wall, out on the island ferries this season. All played.*
- ***The Guide's shelf, and HALFTONE ORPHAN HOUSE*** (T-258).

### The user's answers, built (2026-09-26)

- ***The credits say whose game this is*** (T-290): *"DAEMONS / CONTENT", then "Created by / Christopher Art Hicks", "Built with / Claude Opus" and "Built on / Pokémon FireRed Version and its Staff"; FireRed's staff keep their own headings again (the vocabulary pass had credited them as "DAEMON Designers" and "INDEX Text", and now leaves every credits line alone); and the four cards are ROVERBYTE, MUSAI, ARTSAI and STARR, each drawn from its own front picture.* **Played on a debug RECORD.** *Still to draw: the running player and rival, which are vanilla's humans.*
- ***Ty*** (T-286, T-288): *the battle calls him TY, and at the handover you step back and he comes one tile out to meet you — face to face, where he used to step onto you. His repeat line was vanilla GIDEON's and is his own. Played.*
- ***CRYSTAL and AL, approved*** (T-295): *the 40 drafts stand, and CRYSTAL's 20 INDEX rating comments are hers now — "Thank you. I did not think anyone would." where OAK said "You've made my dream a reality!". Her HALL lines played.*
- ***A find you can see before you can see it*** (T-297, the pilot): *one book in the Guide's bookcase on ONE ISLAND is pulled a pixel proud, and leaves a gap once taken; REVEAL shimmers on the Guide's shelf and on FOLDS until each is found. The inventory of the rest waits on the user.*
- ***FOLDS's words stand*** (T-285), ***DANGLING stays at night on Route 1*** (T-283).
- ***The vocabulary tool, level again***: *it wanted "I bound a UPTIME" and "bound a MEME"; U said UH takes "an", and an idiom may span a line break.*

### *The Folds of Awareness*, and a door nobody could walk through

- ***A second source for the one daemon*** (4.33; `lineage.md` 5, 4.6): **the user's essay *The Folds of Awareness* (Seeing Sharp, September 2025)** *— one sheet of awareness folded and never cut, a great hand and many small ones, and free will left unanswered, which is 4.33's own rule.* **Its order is what is new**: *change (time) before space, a binding fold, the mirror, pattern, the return.* *Where it already sits in the game — the watches and the week, BIND, PERSPECTIVE, DOLDRUM read and unread, T-188's choice — is written down, and none of it was placed on purpose.*
- ***LOOSE PAGES 7, FOLDS*** (DRAFT, T-285): **folding instructions pinned where the Condominiums 3F's lower painting hangs**, *six steps and a half, every one only paper; not the scientist's, so THE TEST in 4.33 still holds.*
- ***Scorn stood in the only doorway to Ty's room*** (T-284): *placed 2026-09-10 "five tiles from Ty and facing him", on the one tile into the Rocket Warehouse's last room, so the PAYLOAD — and CRYSTAL's ending after it — could not be reached in play for fifteen days.* **He now stands on Ty's own row, five tiles off and facing him, in the room's alcove.** ***Found by `tools/check_reach.py`***, *new: it walks every map from where a player arrives and reports what we made unreachable against a pristine upstream. It also moved CORRESPONDENCE 2's reserved spot off a wall the CONDOMINIUMS 3F's Designer seals off, to the roof room's bookshelf.*
- ***Ty's approach walks onto the player*** (T-286, **asked**): *after the battle he steps down into the only tile you can talk to him from — seen on screen, and his lines after it are said with his back to you.*
- ***A warp the theatre can fire*** (T-287, DEBUG build only): *what let the warehouse and FOLDS be played rather than read off the map;* **and `check_reach.py` now also checks every door and every flag the story waits on** *— against vanilla, with T-235's one known flag listed.* ***Ty's battle still calls him GIDEON*** *(T-288, asked).*
- ***The ending, played end to end in normal play*** *— warehouse, the Owl's PEER REVIEW, the flight, CRYSTAL on the island, home, the INDEX writing into the NOTEBOOK.* **It found the rating with no numbers** (T-289): *`port_dialogue.py` had dropped every value Gen 1 prints from a buffer, and a rewrite the sound vanilla ends a line with — seven leaders' music, VIRIDIAN's fanfare. Patched onto today's text; `check_reach.py` now guards both.* ***And the islands, played the same way***: *the first meeting with HOLT and CELIO, the SAPPHIRE into the machine, CELIO reading DOLDRUM off its log, and DOLDRUM CAVE open and read with no guard — the chain T-251 built, reached without JUMP for the first time.* ***And the RECORD***: *the REVIEW BOARD's champion, CRYSTAL's congratulations ("since you first left with ROVERCUB!"), the HALL, the credits, the title — all clean.* **The credits are still FireRed's, pictures and all, and four headings now credit real people with our work** (T-290, asked).
- ***PROTEUS stood on THE ANNEX as vanilla's DEOXYS*** (T-291): *the overworld palette tool never saw an object placed through a script variable, and its write mode had been broken since T-184 — now drawn from our art, and the 35 other overworld daemons take the true-black outline.*
- ***Every tool's write, run for real*** (T-292): *`check_generators.py --writes` runs them all in a sandbox; `tools/generator_drift.json` records the 24 whose write would change committed files, and why — most would undo later work. Three docs that were behind their generators are regenerated. Bringing the stale ones level is T-293.*
- ***The stale tools, level or fenced*** (T-293): **ten brought level** — *four wrote JASC palettes LF where git checks them out CRLF; `genmentors`, `genpairs` now draw T-177's outline through `gbaoutline.py`'s own pass (which keeps a 4-bit picture 4-bit); `genstates` and `genanims` leave a released animation alone instead of wrapping it as vanilla.* **Two were the tree behind the tool, and both were in the game**: *`streaks.h` had never been regenerated after the twelve daemons T-131 drew on 2026-09-20 (PILOT, TRITON, STARVED, CACHE and eight more), so their streaks stayed grey in battle — played, now coloured; and DARIO, the one PSYCHIC ♂ a player meets, still wore the jellyfish PSYCHIC ♀ had before T-178 redrew her.* **The other 14 carry hand work no tool knows, and now refuse a whole-tree `--write`** (`tools/driftguard.py`), *naming what they would change; `--over-later-work` writes anyway.*
- ***A new game in CONTEXT, played to the forest*** (T-294, T-295): *the controls, CRYSTAL's introduction, both names, the lab, the rival's battle, the CC-7 errand, the INDEX, the old man's demonstration and the first trainer in the forest, in the release ROM.* **Two bugs, fixed**: *four receipts were announced twice (the CC-7 three times in a row), carried from Gen 1, where the speaker says it; `check_reach.py` now catches that. And every trainer win read "Player outscored…", vanilla's literal word, above a line with the player's name.* **One question**: *about 20 of CRYSTAL's paragraphs and 40 of AL's are still OAK's and BLUE's with the words swapped — the whole first-battle tutorial among them (T-295).*
- ***CRYSTAL and AL in their own voices, drafted*** (T-295; *the user: "yes draft them all"*): **40 strings, 19 of CRYSTAL's and 21 of AL's, written and built as DRAFTS for the user's approval.** *CRYSTAL's whole first-battle tutorial ("Already. Of course it is." / "Two USERS. Two DAEMONS. Each one runs until the other halts."), the CC-7 greeting, the INDEX rating without "Wahaha!", and the ending: the champion's room, where she tells AL "You did everything correctly. I know. I have watched you do it.", and the HALL ("Names. Levels. That is what it keeps." / "Hold still. I am going to record you now."). AL at every rival battle after the lab, in the clipped register his Route 22 lines already had, and as champion: "It means I did it right."* **Played on new games in both editions**: *the greeting, the tutorial, the win lines, the CC-7 and AL's lab line.* **And one fix found doing it**: *the lab's gift read "put the USERBOXS in the BOXES POCKET" — vanilla pluralises by appending S to POKé BALL; a name ending in X now takes ES.*

---

## v11.287 — 2026-09-25

### What the Guide opened, built

- ***The margins hold the understandings*** (4.36, T-304): *a note under the chapter an understanding concerns, in the Guide's cyan; DREAMS proposed, the words DRAFT, the chapter asked with T-252.*
- ***The USER card***: **a brain that lights once and never counts** (T-271), **and R for its BENCHMARKS** — *eight MARKS, each with what it certifies, DRAFT* (T-272). ***No UNDERSTANDINGS tab***, *by T-252's own rule.*
- ***And the pushes after, fixes to the day's own work***: **the light changes while you stand in it** (T-276); **a clock nobody set is no clock** — *mGBA's zeroed record, a flash cart's 2000-01-01* (T-277); **a day banner never outlives its popup** (T-278); **the field effects take the light, and vanilla's inverted `LoadPal` tint is righted** (T-279); **L refuses an entry the INDEX cannot open yet** (T-280). **At night Routes 10 and 12 have water again** — *the night tables had grass only, so surfing and rods found nothing* (T-281); **the brain lights only on your own card** (T-282). **A cartridge clock in 12-hour mode is read, not refused** (T-265); **engine.md's ROM row counts the 16 MB file's 9.2 MB of contents**, as its paragraph already did. *Checked on CONTEXT too; a fresh clone builds both ROMs byte for byte.*

---

## v11.286 — 2026-09-25

### The week

- ***The day, named, heard and coloured*** (9.21, T-269, T-273–T-275): **out of a door the name popup slides in again with *F · WEDNESDAY · NIGHT*** *(DRAFT)*; **TUNE at the terminal sounds the day's note first**; **the CHECKPOINT rotunda's trim takes the day's colour**, *the user's rainbow bent where it met a type hue (`tools/gbadaytrim.py`).* ***DEBUG → TIME*** *sets the watch and the weekday.* *The weekday comes from the clock's register, or one day per hour of play.*

---

## v11.285 — 2026-09-25

### The Programmer's Guide to the Human Mind, found

- ***The user's own book, recovered from `docs/archive/`, is in the game*** (4.36, T-300–T-303): **a key item, `GUIDE`, on the bookshelf in ONE ISLAND's second house** — *the islands' direction (0.6) as one volume, found and never handed over, because 4.3 says method is what survives a handoff.* **Its cover first, then CONTENTS — the sections on the left page, their chapters on the right — then each chapter across the spread**, *in the TEXTBOOK's reader with its own colours and its own cover, drawn from the PDF's.* ***137 pages became 28 entries of about a hundred words***, **printed under four rules** — *about people; only ever "like"; the process, never the pathology; no substance named* — **which `tools/genguide.py` checks word by word.** *Every word is DRAFT until the user approves it.*
- ***Amended the same day, at the user's word***: **a chapter reads on one wide page, not across a spread** — *a spread held three words a line; the wide page holds about six, its paragraphs indented. CONTENTS keeps its two pages.*
- ***Two cuts made writing it***: **the seven centres' colours** (*beside Chapter 9's wrath and envy they tie a colour to a feeling, craft rule 1's one absolute*) **and the glossary's "proto-consciousness"** (*it asserts the machine half*).
- ***`lineage.md` 3c***: **the Guide is a primary source for the thesis** — *Chapter 3 is "Emotions as Contextual Information", Chapter 11 has thoughts as data and feelings as the context that changes how it is read* — **and eight things the game already had are in it**, *from the REMNANT's loop to the ROOTBOX's root access.*
- ***What reading it opened, each the user's to rule on*** (T-304–T-311; *T-305–T-308 turned out to be the clock session's T-269–T-272, logged minutes earlier, and are closed onto them*): **understandings written into its margins; its seven-day table for the day-of-week banner** (*MONDAY's orange 17.3 from ENTROPY*); **the brain and the tabs the user asked for on the USER card, both meeting T-252's "never counted"**; **a dream sign in the unread cave; the case studies as islanders; the REVIEW BOARD's copy with its ethics cut out.**
- ***And one housekeeping rule***: **two sessions cannot both take "the next id"**, *so `TODO.md` can reserve a block in one line and `check_lexicon` reads it* — **T-267 to T-299 for the clock session, T-300 up for this.**

## v11.284 — 2026-09-25

### The cartridge's clock, and what the user decided with it

- ***Day and night, built*** (9.21, T-268): **the real clock when the cartridge has one (T-265), play time when not** — *dusk, night and dawn tint the outdoor maps and the people on them, as each palette loads; HALFTONE stays grey.* ***On Routes 1, 8, 10 and 12 the day's bird sleeps and LATENT comes out*** — *DANGLING, and RESPAWN on 12, at the same levels and odds.* **OPAQUE waits for the GLOBAL INDEX**: *none of it is in the first 151.* ***DEBUG → WATCH*** *forces a watch, so night can be checked at noon.*
- ***Reading is not keeping*** (4.2, T-267): **in a battle, L reads the whole entry of the daemon in front of you, bound or not; the INDEX still shows ????? until you bind it.**
- ***The terminal never repeats itself, and reads the clock*** (T-264, T-265): *HELP and TUNE draw from every answer but the last; TIME shows CLOCK and the date, DRAFT. The game only reads the clock.*
- ***The STREAM's badge says STREAM again*** (T-266): *T-209's recolour had put its letters and its cloud on the same grey.*

---

## v11.283 — 2026-09-24

### An audit of what was adopted and never built

- ***The WARDEN's TOKEN*** (T-260): **8.6 adopted it and vanilla's GOLD TEETH were still in the game** — *the item, its description, four lines, and a key fob drawn by `tools/gentoken.py`. THE HOLDOUT, the SAFARI ZONE's proposed name, is left for the user.*
- ***The choice at the title is not a gender*** (9.10 corrected): **five scripts still called an INSTINCT player a girl and a REASON player a boy** — *each pair now says one thing, and `check_lexicon` fails any branch that does not, beyond the four VOICE pairs written on purpose.*
- ***8.6's "Ty is not in the ROM" is no longer true*** (T-261): *T-19 put him in the warehouse; whether the post-game triangle is still owed is the user's.*
- ***The missing key signature, proposed for a grove*** (T-10): *BRAZEN's maze was approved as it is, and the source has a tree sing the song.*
- *4.35's heading said "built nowhere"; the school has been built since 2026-09-22.*

---

## v11.282 — 2026-09-24

### A day of pushes, built

- ***OPUS's margins in two voices*** (T-188): **REASON's lines notice what you did, INSTINCT's what it was like** — *six written twice, DRAFT; the debug kit carries OPUS.*
- ***The send-out's colour flash, traced*** (T-254): **starting a fade copied the palette to the screen at once, past the drawing filter** — *found with the theatre's new `pburst`, which dumps palette RAM beside every frame.* ***engine.md trap 30.***
- ***The unresolved display is a latent before it is decoded*** (T-250): **the same seed stopped eleven steps in, inside the finished draft's outline** (`spriteforge.py --stop-at`, `gbaunresolved.py`).
- ***HALFTONE Tower's stones are encased screens, and can be read*** (T-249): **a headstone's housing, a dark screen of green marks; six lines, each an epitaph and a deletion record, DRAFT.**
- ***L turns an Index entry to its workings*** (T-189): **the line from its root and its routines by level, from the ROM's own tables** — *and SELECT's margin works on the family page's entries at last.*
- ***A MEME is explained, once*** (T-258): **at the CHECKPOINT, caught from another daemon and passed on** — *FireRed kept the check and never used it.* ***Memetics drafted*** *for INIT, his house and a MANSION log.*
- ***The INDEX writes a page about you*** (T-257): **CRYSTAL, home after the payload, lets it write; LAB NOTES keeps WHAT YOU CHOSE, rebuilt from the save** — *its words PLACEHOLDERS until approved.*
- ***ROM releases*** (T-259): **`tools/romrelease.py` files each build by version, seals a superseded version into one PDF, and makes BPS patches for all four retail ROMs** (`tools/bps.py`) — *ROMs and patches never in git; `ROM RELEASE/WHERES_THE_ROMS.md` says why.*
- ***Where the groves could go*** (T-221): **four real lone trees found; the rest to be planted, the user's to place.**

---

## v11.281 — 2026-09-24

### Overnight: the user's answers, built

- ***DOLDRUM CAVE*** (T-253–T-255): **a drawing in four tones of ink; its REMNANT a dream that ends in white and wakes you at home; "No, no, no… Nothing here makes sense!"** *The tower's REMNANT "can't make sense of this!".*
- ***ARTSAI's drawing and S.T.A.R.R.*** (T-235): **the TRANSCRIPT's place in LAB NOTES, the drawing's sparkle under REVEAL, and both encounters retried until bound.** *The words and the answer tile wait for the user.*
- ***The page's decisions built***: **the rosters lean** (T-233), **the POOL is a rack** (T-207), **the STREAM and the POOL in ink and paper** (T-209), **BY and MEME** (T-225, T-258) — *and the SUMMARY's own status pills, which nothing had touched, stopped saying PSN.*
- ***DAD, and both parents at home*** (T-256); *the shoes' colours held back for a hand-drawn mask.*
- ***Drafted for approval***: *the last 48 CONTEXT entries (137, every daemon a player can meet), the fourteen grove families' 32 names, the TRANSCRIPT, DAD's lines.* ***engine.md trap 29.***

---

## v11.280 — 2026-09-24

### The user's answers, before a night's batch

- ***REMNANT, not GHOST*** (T-253); ***"can't make sense of this!" in the tower, "No, no, no… nothing here makes sense!" in the cave, and the white that wakes you at home*** (T-254); ***the unread cave as a simple drawing*** (T-255); ***whichever parent you talk to gives their shoes*** (T-256).
- ***The Five Witnesses lead to a NOTEBOOK page — *Echoes of the Algorithm* told by ARTSAI — and back to the station, where its drawing can be read and bound, as many tries as it takes*** (T-235). *Reverses the station's TRANSCRIPT: WITHHELD for this one reward.* **S.T.A.R.R. likewise stays until bound.**
- ***And the page's twelve decisions***: *INK AND PAPER, A RACK OF SLOTS, R and L, a chosen few written twice with OPUS's voice by REASON or INSTINCT, the drivers stay, BY and MEME, the fourteen groves named across the swap, CONTEXT entries for every daemon a player meets, and the four roster swaps.*

---

## v11.279 — 2026-09-23

### DOLDRUM CAVE, before it can be seen

- ***T-251 built***: **the guard stands aside at the REVIEW BOARD, and without the understanding the cave is grey, its ladders land anywhere, and every encounter is one LATENT abstraction** — *a new colour each time, the only colour on the screen, saying only HE WHO SEES ONE, SEES NONE.* *With it, the cave is in colour and itself.* **Played both ways** (*DEBUG → JUMP → DOLDRUM*). ***Found doing it***: *a GHOST battle with a trapping daemon was a soft-lock — fixed for every unresolved GHOST battle, and trap 28.*

---

## v11.278 — 2026-09-23

### Three answers from the user

- ***DOLDRUM CAVE has two gates, PERMISSION and PERCEPTION*** (T-251): **the guard stands aside at the REVIEW BOARD; without the islands' understanding the cave is grey AND recomposed on each entry, and every encounter is one LATENT abstraction in a random palette that says only *HE WHO SEES ONE, SEES NONE.***
- ***UNDERSTANDINGS*** (T-252): **THE MARGINS only, never counted, felt rather than told — and the cave's gate is built first.**
- ***HALFTONE Tower keeps its stones as TOMBSTONES*** (T-249) — **an encased screen, green marks on black, still shaped like a headstone** — *and the unresolved display becomes a latent before decoding* (T-250).

---

## v11.277 — 2026-09-23

### Three questions from the user, logged before they are answered

- ***Open: DOLDRUM CAVE with its door open*** — **enterable early, unreadable without what the islands teach**; *with the three rulings it has to answer (8.6a's rejected colour item, 8.6a's grey-by-geography, craft rule 1) and a suggestion that the cave be wrong by ARRANGEMENT rather than by colour.*
- ***Open: UNDERSTANDINGS***, **the islands' counterpart to DRIVERS** — *a DRIVER is handed over; an understanding cannot be (4.3, 4.24), and REVEAL is already one in all but name.*
- ***Open: what HALFTONE Tower is about, if not death*** — *the stones may stay as TOMBSTONES in the database sense; the unresolved display as a diffusion latent before decoding.* **T-249 (the tower) and T-250 (the LATENT art) are logged, blocked on it.**

---

## v11.276 — 2026-09-23

### A state explained in its own name

- ***T-248: POISON TAIL "may also poison them"***, *CHARGED "Paralyzes on contact", and six more lines that explained a mechanic in vanilla's status words.* **All in the design's states now, and `check_status_words()` holds the four surfaces that say what a thing does.**

---

## v11.275 — 2026-09-23

### The one relation the design added

- ***T-247: the HELP system's matchup pages were vanilla's***, **and never said CONTEXT and LATENT hit each other for double** — *vision.md 2's only change to the chart, and the chart is the argument.* **Both pages fixed, and `check_help_matchups()` now holds all 34 to `gTypeEffectiveness`.** *The STREAM lectures and every NPC matchup claim were checked the same way and are right.*

---

## v11.274 — 2026-09-23

### The names we gave and took back

- ***T-246: "The GHOST was CAIRNLING!"*** — **every stale-name check diffed against vanilla, so a name this fork gave and later changed was invisible.** *The tower ghost, two item descriptions, the Game Corner's prizes — one of them selling PORYGON under the name MAGNEMITE wears now — the STREAM's lecture and 35 Trainer Tower nicknames.* **`tools/gbaretired.py` now records every retired name from history, and the Tower and the prize list are checked against the daemons they name.**

---

## v11.273 — 2026-09-23

### A word with two meanings

- ***T-245: PATCH is the leak cure, and it was the PLUGINS' old name.*** **No sweep could tell them apart, so thirteen lines, the Game Corner's prize list and the TOOLKIT still said PATCH meaning a PLUGIN.** *All fixed; every PATCH a player reads is now classified, and a new one fails until someone says which it means. The withdrawn-word check reads everything a player can, not only map dialogue.*

---

## v11.272 — 2026-09-23

### Prose that lives beside a name table

- ***T-244: SOURCE "powers up with MINUS"***, *and the AURORATICKET still sailed to BIRTH ISLAND.* **Ability and item descriptions sit in files the stale-name check read only for names.** *Both fixed, and the check now reads what an ability and an item say.*

---

## v11.271 — 2026-09-23

### The files the checks never opened

- ***T-243: the PRUNE tree said "can be CUT down!"*** — **`check_stale_names` read only files named `text.inc`, so every file in `data/text/` and `data/scripts/` went unswept.** *Five lines fixed — the tree prompt (played), two rematches still saying ROCK TUNNEL and FLY, and the DAEMON JUMP rope — and four checks now read every dialogue file.*

---

## v11.270 — 2026-09-23

### An article, and the check that let it through

- ***T-242: "I bound a UPTIME!"*** — **the article check called every U a consonant, and read one line at a time.** *Now "an UPTIME", and `check_articles` knows a U said "up" from one said "you" and reads across a break.*

---

## v11.269 — 2026-09-23

### The same fault, a word wider

- ***T-241: "by way of the THE BLACKOUT."*** — **a renamed place that begins with THE, after vanilla's own "the" on the line before.** *Fixed, gone from all four ROMs, and `check_lexicon` now refuses a word said twice across a break* — **four found, two deliberate and named, one this.**

---

## v11.268 — 2026-09-23

### A fault between two lines

- ***T-240: VERA said "It was onlytired."*** — **both sides of an `#ifdef` ended without a line break, and the line after `#endif` began "tired."** *No check that reads one line at a time could see it.* **Fixed, proved in all four ROMs by bytes, and `check_lexicon` now refuses any `.string` that runs into the next word** — *read down each side of an `#ifdef`; vanilla has none, and this was the only one.*

---

## v11.267 — 2026-09-23

### The PLUGIN text nobody sees, and the routine text everybody does

- ***T-239: a correction to v11.234.*** **The TOOLKIT does not print a PLUGIN's own description — vanilla's template points every TOOLKIT item at its routine's**, *so T-183a and T-183b rewrote 58 strings no screen shows.* **Nothing a player saw was wrong**; *what was wrong was the record, and three places repeated it.* **`engine.md` trap 27**: *to change what a PLUGIN says, edit its routine.* ***And the text that is printed is now held to four lines as well as 113px.***

---

## v11.266 — 2026-09-23

### A line the bag had been cutting off

- ***T-238: the TOOLKIT's first line was 221px in a 197px window***, **cut at "DRIVE" since T-198.** *`engine.md`'s pane table had said "23px past it" the whole time.* **Now "A case for PATCHES and DRIVERS." (DRAFT).** *`check_lexicon`'s pane check measured the PLUGIN and DRIVER discs and nothing else in that pane;* **it now measures every item description**, *proved by reverting the line.* *`gbabudget.py` measures the routine pane against its real window (113px), and `engine.md`'s EWRAM figure is current again: 804 bytes free.*

---

## v11.265 — 2026-09-23

### The debug game starts in under two seconds

- ***T-237, cut again***: **the 8½-second fill was still a black screen on a phone, and it had cost the boxed daemons their level-50 routines.** *Each box record is now written directly and encrypted once* **— about 105 frames after the last A, and every boxed daemon knows level 50's moves again.** *Played: box 1 holds thirty valid Lv50 daemons; the met levels still alternate 40/50 for OPUS's margins.*

---

## v11.264 — 2026-09-23

### The debug game comes back on a phone

- ***T-237: the user's field test on Delta found a debug new game that went black and stayed black*** — **every test tonight had run on mGBA, where the same black lasted 30–50 seconds.** *Measured with a probe build: 81% of it was each boxed daemon walking its whole level-50 learnset.* **Made at level 5 with level 50's experience, the fill takes about 8½ seconds.** *The boxed daemons still read Lv50 and their met level, so OPUS's margins are untouched.*
- ***T-232: 89 CONTEXT entries drafted and `tools/gbacontext.py` to write the approved ones***; *route walked end to end, battles included.*

---

## v11.263 — 2026-09-23

### The route reaches BRAZEN, and the bible is audited for what was never ticketed

- ***T-236: DEBUG → JUMP → DIPLOMA*** — *REVEAL, the Reading Room and the groves were 84 questions away on a debug game.* **The DEBUG list moved RECORD, ISLANDS and DIPLOMA to a JUMP page when a ninth row ran it off the screen, and a `STATIC_ASSERT` now keeps its help lines in step with its entries** — *the mistake that once blacked out the screen nearly happened again.* **Played to REVEAL.**
- ***T-232 and T-233: 8.4's edition split, measured*** — **197 of our Index entries are one sentence in both editions** *(nine CONTEXT drafts for the starter lines are on the private page)*, **and Tier 2's leaning rosters were never built** *(four whole-pair swaps proposed).*
- ***T-234 and T-235: the bible audited for designs with no ticket*** — **Penphin and RESONANCE**, *and* **the Five Witnesses' reward**, *recorded without its solution.*

---

## v11.262 — 2026-09-23

### The rest of what that sweep bent

- ***T-231: three more lines from September 10*** — **"got an REPLAY!", "received a INTERRUPT", and a HEARSAY story placed at "JITTER SPA"**, *a move's new name written over the place that is KETTLE SPRING on every map.* **Fixed; found by diffing every interface and dialogue line against upstream for a learned rename.**
- ***`check_lexicon` refuses an article that disagrees with its name***, *escapes flattened first* — **proved by putting the first one back.**
- ***The field-test route, walked on a fresh debug game***: *GOTO to CALLOW, its vanilla tune, the PORT (and T-230), OPUS on the shelf, the school's door.*

---

## v11.261 — 2026-09-23

### The PORT withdraws again

- ***T-230: the storage system said EDDY DAEMON*** — **the move WITHDRAW's new name had been swept into the interface's own verb**, *two weeks ago, in twelve places.* **Restored, and guarded in both `port_vocab` and `check_lexicon` so no re-run brings it back.** *Every other renamed move was checked against the interface text; this was the only damage. Found playing the field-test route.*
- ***The field-test page has a route*** *— the same checks ordered by place, with the two that depend on each other in the right order.*

---

## v11.260 — 2026-09-23

### The documents can be placed with one command

- ***T-224: `tools/gbadocs.py`*** — **the 24 documents' flags, slots, signs, silent filings and the museum card's hook, placing exactly what it is given approved text for.** *A page is read where it is found, full screen, and filed with the NOTEBOOK's own line — no new wording.* **Every spot validated; played with placeholders; all 21 real drafts dry-run** — *20 build and fit, PROSPECTUS 3 waits for its dates.*
- ***`check_lexicon` measures placed documents too***, *and the tool refuses a character the game cannot print.* **`engine.md` trap 26**: *a line break the reader reflows is a space.*

---

## v11.259 — 2026-09-23

### The two story documents catch up

- ***`story.md` and `story-readthrough.md` were 46 versions behind***, *and `check_lexicon` had said so on every run.* **Reconciled**: *the school and its honest exam, the Owl signing without looking up, OPUS on the shelf, CAIRN's NOTEBOOK, THE READING ROOM and the journals the diligent player reads first, the documents filing themselves in authored order, and why a peer reviewer lives in the bought city.* **Nothing added to either that `CLAUDE.md` keeps out of public writing.**

---

## v11.258 — 2026-09-23

### The follower, measured

- ***T-18 said "measure it before promising it", and now it is measured*** — **RAM is not the cost** (*one object slot and a few bytes, against 804 B of EWRAM free*), **nor the palette** (*three of four spare slots free in BLANCHE, read live*). ***The cost is ART and ROM***: *every overworld daemon sheet is vanilla and most have no walk; nine frames each is ~270 KB at 16×16 for the 240 named daemons, and ~1.1 MB at 32×32 against ~1.3 MB left.* **Still deferred, by choice; now with numbers.**

---

## v11.257 — 2026-09-23

### Every flag its own number

- ***T-229: `check_lexicon` refuses two names on one flag or var number***, *and any hidden item sharing another's flag.* **Audited first: clean** — *41 flags, 30 vars and 183 hidden items.* *Proved by breaking it twice.*
- ***The debug kit's lab, played***: *CRYSTAL greets a new debug game with the post-opening line and rates the INDEX; nothing else fires* (*T-228*).

---

## v11.256 — 2026-09-23

### A debug game that starts where it says it does

- ***T-228: the debug kit finishes the opening*** — **a brand-new debug game walking north out of BLANCHE was pulled into the starter scene**, *six daemons and eight MARKS in hand.* **Trap 23's audit, done: 36 scene triggers, five in a late save's way, all set now** — *the escort, the lab, CALLOW's parcel, SLATE's gym guide and the tea on BRAZEN's gates* — ***and MOM's running shoes, which a debug game walked straight past.*** *Played on a second new game.*

---

## v11.255 — 2026-09-23

### The log stays in the lab, and the chart is watched

- ***The POWER PLANT played *1001 Fatal Error*** — *the ruined lab's track, carried there because FireRed shares the slot.* **It is on the hideout's track now, as on the Game Boy.** *Every other map playing one of ours matches the Game Boy map for map* (*T-226*).
- ***`engine.md` trap 25: a slot you write over is every map's that shares it*** — *twice now, BRAZEN and SLATE; how to list what else reads a slot, and the four lines an appended one takes.*
- ***T-227: invariant 3 has a guard on the GBA*** — **`check_lexicon` refuses an edition conditional inside the chart, and compares both ROMs' charts byte for byte.** *Identical today; proved by breaking it.*

---

## v11.254 — 2026-09-23

### SLATE's theme goes home

- ***T-226: SLATE's music was playing in forty-two maps*** — **CALLOW, all seven floors of the school, BRAZEN's houses, the Reading Room, PROOF HALL and twenty gatehouses**, *because the port wrote it over a slot vanilla shares.* **The Game Boy build plays it in SLATE alone, and that is the record.** *SLATE now has its own appended slot, vanilla's is restored, and each town's houses play its theme.* **The September 3 claim that CALLOW's sharing matched the Game Boy was wrong, and is corrected.**
- ***`song-status.md` gains a GBA table*** — *which slot is ours and where it plays.*

---

## v11.253 — 2026-09-23

### An entry can reach its family

- ***T-202, built on R so it can be played before it is picked*** — **R on an Index entry opens the page its family is on**, *the cursor already on that daemon; B goes back to the list.* *The user asked for it; only the button was open, and R was the recommendation.* **DRAFT wording: `FAMILY`.**
- ***CALLOW plays SLATE's theme*** — *vanilla gave the two cities one track, so SLATE's new music reached CALLOW too.* **7.4 already names CALLOW's track; its hook is not in this repo, so the fix is a composition, not a script** (*T-05*).

---

## v11.252 — 2026-09-23

### The painted words, swept

- ***Every UI sheet read by eye*** — **130 images across eighteen folders, laid out as contact sheets**, *because a word painted into a picture is invisible to every text tool this project has.* **Three more were still vanilla's:**
  - ***The back of the USER CARD said TRAINER:*** — *now `USER:`, in its own two-pixel face* (`tools/gbacard.py`, *beside USER CARD and MARKS; the first pass only looked at the front*).
  - ***The summary's INFO page said TRAINER MEMO*** — *now `USER MEMO`, lifted from the pill's own letters with SPEED's S* (`tools/gbalabels.py`).
  - ***The move relearner said PP*** — *now `MP`, as the summary already did* (`tools/gbalabels.py`).
- ***And the towns are clean***: *five cities rendered from their map data* — **every painted sign is already ours**; *the `GYM` letters still in the general tileset are used by no metatile.*
- ***Two need a name, not a fix***: **`OT` and `PkRS`** — *in the Open log.*

---

## v11.251 — 2026-09-23

### Guardrails, and two things a player saw that no sweep could

- ***The storage screen said PKMN DATA and PARTY POKéMON*** — **both painted into the tile sheet, so no text sweep could find them.** *Now DATA and PARTY: the vanilla word erased and the rest centred in the same tiles* (`tools/genstoragelabels.py`, *from upstream's sheet*). ***Found walking a debug game's boxes.***
- ***A debug game sat black for a minute and a half*** — **the kit placed 386 daemons with a search from box 1 for each.** *Straight into the next slot now; the screen lights about a minute sooner.*
- ***The debug kit opens CALLOW's north road*** — **played on a brand-new debug game.**
- ***REVEAL's grove trees are generated*** *by `gbagrove.py`, so a new grove is one row and no C.*
- ***`check_lexicon` measures every NOTEBOOK entry that is a map's own text*** — *the seven syllabi and the eleven filed documents; proved by breaking it.*
- ***`engine.md` traps 20–24*** — *a generator that stopped running, `StringCopyN`, a redraw that drops presses, a debug kit that leaves scene variables, the TOOLKIT living in the save* — **and `CLAUDE.md` now says: run `check_generators.py` before committing.**

---

## v11.250 — 2026-09-23

### 4.35 — twenty-one documents, drafted and held

- ***T-224: the NOTEBOOK's other documents drafted*** — **21 of the 24 still to write**, *each against §10's spec, the verse it is drawn from, and the craft rules; on the user's private field-test page for approval, and in neither repo.* **Three left undrafted on purpose.**
- ***A contradiction found and logged***: **§10's LAB NOTES 4 is drawn from a passage 4.24 bans from the game** — *in the Open log, with the three ways out.*
- ***PROSPECTUS opens*** *with BRAZEN's review-scores notice, the eleventh document the game already had.* **The Reading Room's turn-away and REVEAL on the grove tree are PLAYED now**, *not just read.*

---

## v11.249 — 2026-09-23

### 4.35 — the notebook fills itself, and the first grove

- ***T-224: ten documents the game already shows are filed when read*** — **the Mansion's four logs (RUN LOGS), the lab's minute, requisition and founder's plate (THE FILE), the ITER log (LAB NOTES), and the Owl's concession and cover sheet (PEER REVIEW).** *Their own words; the only new wording is ten titles. The Owl's two are filed silently.* ***25 still to write, every one for approval.***
- ***T-221: the first grove, provisional.*** **THE UNDERTONE's lone tree leads into a clearing the map never showed, and the clearing's tree leads back** — *nothing said either way; REVEAL twinkles both.* **`tools/gbagrove.py` builds a grove from one table row**, *cutting the clearing from its forest's own map.* ***Played in and out.***
- ***The debug kit opens CALLOW's north road*** — *the old man lay across it waiting for a parcel no debug game delivers.*
- *The "copied into the NOTEBOOK" script moved to `data/scripts/notebook.inc`, so any map can file a page.*

---

## v11.248 — 2026-09-23

### Tonight — the morning's list, finished where it could be

- ***T-213: every generator must still RUN.*** **`tools/check_generators.py` runs all 94 tools with a `--write` mode in report mode** — *exit 0, under 180 s, and nothing written.* ***Its first run found twelve that could not run, and three were real***: *`genstreaks` had raised `NameError` since T-184; `genmentors` read its own output back as vanilla; `gentowns` crashed on the school's floors.* **And `gbainterior.py` with no arguments had not reached its end since its second building.** *Six excused, each with its reason.*
- ***T-201: the Index's ring pulses the type*** — **first type, dark, second type, dark.** *INDEXER goes VECTOR red, then SWARM olive. The hard case was not hard: every slot already had its own palette.*
- ***T-199 phase 3: a DRIVER is installed, not taught.*** **GOTO and VERBOSE are offered to any daemon while the driver is held, and a driver's routine may be forgotten.** *The debug kit now holds all eight; the TOOLKIT's `HM` badge reads `DRV`.* ***Whether the eight also leave the learnsets is in the Open log.***
- ***The school's seven tickets closed*** (T-214..T-220), **each with its commits.**
- ***Decisions prepared, not taken***: **T-209 the house palette, T-207 the POOL, T-202 and T-189 the Index's L and R, T-188 REASON and INSTINCT, the learnsets** — *and a first draft of the fourteen grove families* (`school.md` §8a). *All in the field test, for the user.*

---

## v11.247 — 2026-09-22

### 4.35 — the school from the street

- ***Batch 7 of 7 is in the ROM and was PLAYED*** — **CALLOW SCHOOL is complete, inside and out.**
- ***The exterior***: **the cottage is a seven-storey school, drawn from the inside** — *a glazed stair tower whose flights switch back floor by floor, six bands of classroom windows with a board at the back, the lift shaft with brass doors on every floor, glass doors under a brass canopy* (`tools/gbaschoolfront.py`).
- ***Its own door***: **the glass leaves slide apart, with the sliding sound** — *three frames in row 8, one row in `field_door.c`; the house above keeps the cottage door.*
- ***Settled by building it: SEVEN storeys, not nine*** — **the building has seven floors inside.** *And there is no room above: the house behind opens onto row 12.*
- ***THE READING ROOM's interior***: **a library that has outlived its reason** — *worn parquet, walls of books, green lamps, oxblood chairs, the catalogue, the journal on a lectern* (`gbainterior.py reading_room`, *its own tileset so Vermilion's fan club is untouched*).
- ***Verified in play***: *the tower from the road; out and back in through the sliding door; the Reading Room, every seat, shelf and the catalogue where they were.*

---

## v11.246 — 2026-09-22

### 4.35 — the two books, read like books

- ***T-223, on the user's playtest***: **a notebook page showed two lines at a time in the message box, with no page count.** *Both books now open full screen* (`src/book_reader.c`).
- ***The NOTEBOOK***: **the lists stay; a chosen page opens on a ruled sheet on a spiral**, *text reflowed to the width, a page count and a turned-down corner only when there is more.*
- ***The TEXTBOOK***: **an open book at CONTENTS — the seven floors as chapters, each with its board's chalk mark as a slate** (`tools/genbookicons.py`); *A opens a chapter, A on a topic prints it across the spread; LEFT and RIGHT turn; B walks back out.* **A floor not yet stood on is a ghost and will not open.**
- ***REVERSED***: **school.md §6's "one reader, not two."** *The boards leave the notebook; the textbook holds them.*
- ***Found in play and fixed***: **each redraw filled ~100,000 pixels one at a time and dropped presses** — *the blank page is drawn once and copied.*
- ***`check_lexicon` measures lines now, not bytes***: **a topic must fit its spread, an entry the notebook** — *both proved by tightening them until they fired.*
- ***DRAFT wording***: `CONTENTS`, *and the TEXTBOOK's description.*

---

## v11.245 — 2026-09-22

### 4.35 — the door in Brazen, and the driver that opens nothing

- ***Batch 6 of 7 is in the ROM and was PLAYED*** (T-218, T-220): **the DIPLOMA, THE READING ROOM, three lecturers, and REVEAL.**
- ***The DIPLOMA***: *the Owl signs it without looking up;* **it opens as a certificate — name, seven parts, mark and letter — and can be read again from the bag.**
- ***THE READING ROOM*** *(was the Trainer Fan Club)*: **an attendant who asks to see it, three lecturers on the sofas, a keeper, and six shelves that copy their pages into the NOTEBOOK** — *two new sections, `LAB NOTES` and `PEER REVIEW`, and two more LOOSE PAGES.*
- ***The lecturers teach to anyone***: **`LOCK ON`, `BLEND`, `REBUT`.** *The tutor table did not need widening after all.*
- ***REVERSED in the build: REVEAL is a flag, not a disc.*** **The TOOLKIT's 58 slots are laid out inside SaveBlock1; a 59th breaks every save.** *`ITEM_15B` stays unused.*
- ***REVEAL runs***: **every unclaimed hidden item within a screen twinkles, a second after arrival and every second and a half after** (`src/reveal.c`).
- ***Verified in play***: *the certificate; the gate admitting; REVEAL installed; BLEND taught over a known routine; a shelf into LAB NOTES and its page read; the twinkle on LURID CITY's hidden item.* **The turn-away was read, not played.**

---

## v11.244 — 2026-09-22

### 4.35 — the school, whole on the inside

- ***Batch 5 of 7 is in the ROM and was PLAYED*** (T-219, T-217): **5F LEARNING, 6F BIAS, 7F ERROR, the lift, the TEXTBOOK, exam season, and all seven sections of the paper — 84 questions.**
- ***The lift***: *brass doors in every floor's right-hand window, the floors listed by subject.* **The 1F bookcase stays — it unlocks CRYSTAL CLEAR's HEARSAY entries.**
- ***The TEXTBOOK*** *from 7F's teacher, bound in CONTENT's hue where the notebook is CONTEXT's;* **it files each floor's board in the notebook once you have stood on that floor.**
- ***Exam season***: **the book arms it; walking out starts it; coming back, the class is seated, the Owl is at the front, the desk holds the paper, and the stairs and lift are refused — the door never is.**
- ***Verified in play***: *the lift; the TEXTBOOK's boards; the overheard line and the walk out; the seated room; L and R across all seven sections; a shuffled answer; EXIT; the stairs refusing.*
- ***Two new measurements in `check_lexicon`***, *both proved by breaking them*: **TEXTBOOK board pages under 990 bytes; the paper's titles, questions and options inside their panes.**
- ***A labelling slip corrected before commit***: *batch 5's code had been tagged T-221, which is the groves ticket.*

---

## v11.243 — 2026-09-22

### 4.35 — four floors, and a stairwell that doubles back

- ***Batch 4 of 7 — 2F ATTENTION, 3F MEMORY, 4F CATEGORIES — is in the ROM and was CLIMBED*** (T-219).
- ***One building, four floors, one tileset***: **`gbainterior.py callow_school` rebuilds every floor from pret's pristine room on each run**, *read from upstream into a scratch copy so a dry run never touches the build.* **Batch 5's floors are a re-run.**
- ***A switchback stairwell***, *each flight coming out where it went in*; ***each board its subject in chalk***; **only the ground floor has a way out.**
- ***Each floor has the full set***: *label, placard, syllabus, a five-topic board, three people* — **all wording drafted for approval.**
- ***Verified in play***: *every flight both ways, every label, a board menu and topic, syllabi into the NOTEBOOK, and* **authored order: 4F's syllabus taken before 3F's, and the notebook still reads 1F, 2F, 3F, 4F.**
- ***The new maps are appended to their group***, *so every existing map keeps its number, and so every save keeps its place.*

---

## v11.242 — 2026-09-22

### 4.35 — the paper, built and sat

- ***Batch 3 of 7 — the EXAM — is in the ROM and was PLAYED end to end*** (T-217): **a scratch copy of the debug ROM, a new game, GOTO to CALLOW, the door, the teacher, the paper.** *First time anything in this project was walked rather than screenshotted.*
- ***Verified in play***: *resume, FINISH early ("5 still unanswered"), hand-in, and* **11 of 12 = 92, A-, a pass**; *THE PAPER in the NOTEBOOK keeps every sitting; a retake is blank.* **Batch 2's notebook and batch 1's `1F  LANGUAGE` label were verified on the way.**
- ***Answers, never a score***: **three bits each in `VAR_SCHOOL_EXAM_ANSWERS`**, *0x408C–0x40A9 reserved.*
- ***`engine.md` trap 19 was stale***: **T-179 had already given L and R back to the game**, *so the exam's paging needed nothing.* ***A trap document goes stale the moment its trap is fixed, and nothing tells it.***
- ***And a new section of `engine.md`***, *driving a new game through the theatre*: **`gSaveBlock1Ptr` moves on every map load; a house stair fires on a press while standing on it; space batched presses twenty frames apart.**

---

## v11.241 — 2026-09-22

### 4.35 — the NOTEBOOK, built, and twenty-five PATCHes nobody saw

- ***Batch 2 of 7 is in the ROM*** (T-216): **CAIRN hands over the NOTEBOOK after Benchmark 1**, *and a save that beat him before it existed gets it the next time it talks to him.*
- ***`NOTEBOOK`, because an item name is thirteen characters.*** *Its icon is drawn in code in CONTEXT's hue.* **It takes `ITEM_10B`, unused among the key items.**
- ***A script drives it***: **four specials put up a heap-allocated list of whatever is held and hand the choice back**; *an entry is read in the ordinary message box, so it pages like a sign and R = AGAIN repeats it.* **Sections appear only when they hold something; entries keep an authored order; every entry is a flag.**
- ***First two entries***: *SCHOOL NOTES — the LANGUAGE syllabus, the desk's own text;* **LOOSE PAGES — THE STONE, a child's page under THE UNDERTONE's carving.** *It is a type chart and never says so.*
- ***T-222: twenty-five lines of dialogue still said PATCH*** — **every gym leader handing over a `PATCH39`.** *The PLUGIN re-sweep matched words, and `PATCH39` is one token.* **All 25 fixed; `check_lexicon.check_numbered()` now refuses any numbered PATCH, TM or HM, proved by putting one back.** *It also holds every notebook entry under `gStringVar4`'s 1000 bytes.*

---

## v11.240 — 2026-09-22

### 4.35 — the first floor built, fourteen groves, and a regression of mine undone

- ***1F LANGUAGE is in the ROM*** (T-215, batch 1 of 7): **the subject named on arrival, a placard, the syllabus on the desk with its pass mark, a five-topic board, and the SPELLING student.** *Every word is a draft awaiting approval.*
- ***A floor label keyed by map***, *because vanilla's popup only fires on a map-section change.* **One row per future floor.**
- ***Flags 0x300–0x33F reserved*** — *the game had seven named flags left, but 629 were defined and referenced by nothing.* **So the notebook needs no save structure of its own.**
- ***`BIND` is unsafe in dialogue***: **the sweep learned vanilla's move BIND → LATCH.** *The lesson reads USER READS DAEMON.* ***And the girl's notes said fifteen kinds — Gen 1's count. Seventeen.***
- ***T-183b was wrong, and it caused a regression.*** **All 44 "drifted" PLUGIN descriptions differed only in LINE BREAKS**; *re-copying them undid a correct reflow and left each a line too long for the TOOLKIT.* **`port_vocab` said so and was not run.** *Restored byte-identical to `730d26bc9`; the tool now compares words; `check_lexicon` now holds every PLUGIN to three lines and 198px, proved by breaking one.*
- ***Fourteen groves — each world hides the other half***: *mainland groves hold psychology's lineage, island groves machine learning's.* **REVEAL installed. Three LECTURERS in the Reading Room**, *because the PLUGIN slots are spent.*

---

## v11.239 — 2026-09-22

### 4.35 — the user's answers: seven floors, a ninth driver, and CAIRN's notebook

- ***PERCEPTION cut, and the reason is the rule.*** **A floor that has to be careful has to be serious, and seriousness removes the cover** — *craft rule 6. The first draft fenced it; the right tool was not building the room.* **CATEGORIES replaces it**, *under the Index's feet.*
- ***Seven floors***: **LANGUAGE, ATTENTION, MEMORY, CATEGORIES, LEARNING, BIAS, ERROR** — *named, noticed, kept, sorted, changed, bent, corrected.* **ERROR is the top floor, where the TEXTBOOK is.**
- ***CAIRN hands over the notebook after Benchmark 1.*** **His creed — "if it is not written down, it did not happen" — is the one that later removes Crystal, so he gives the player the instrument that re-reads her.** *Every entry is a flag, so anything read before Slate is kept.*
- ***`LOOSE PAGES`, not `MARGINALIA`*** — *a margin-named section in Crystal's hand beside OPUS would quietly answer who left it, which 4.2 keeps open on purpose.*
- ***A ninth DRIVER, `REVEAL` — 1001 is nine in binary.*** **Reversed from the first draft's "no"**, *because the user's GROVES make the unreached places and make them findable blind.* **The first driver that is a lens, not a key.** *FORESIGHT is already named REVEAL here, and `ITEM_15B` is free directly after HM08.*
- ***Seven groves, entered through trees***, **4.20's grove seven times over.** *Some daemons live only there — so they are where `still-vanilla.md` goes to be finished, and each family is four jobs.*
- **THE READING ROOM in the Fan Club; 80% to pass.** *T-220 and T-221 filed.*

---

## v11.238 — 2026-09-22

### 4.35 — CALLOW SCHOOL and the RESEARCH NOTEBOOK, designed and built nowhere

- ***The full design is [`docs/school.md`](school.md)***, 549 lines: **seven floors, a published syllabus, a resumable exam, a diploma, a door in Brazen it opens, and eight notebook sections that fill as you play.** *Nothing is built.*
- ***The city was named for this six months early.*** **Viridian is `CALLOW CITY` — "green + unripe, UNTESTED" — and `ViridianCity_School` is already in the ROM with a blackboard that is already a topic menu.** *So floor one is a writing job.*
- ***A school is the second place where explaining is allowed***, and 9.16 settled it for the STREAM without knowing. **The stricter rule that replaces craft rule 1 here: every floor teaches something true in psychology AND in machine learning, and no floor ever joins them up.**
- ***PERCEPTION is the floor that can wreck the game.*** **It may say colour is constructed rather than found; it may never say what it is constructed from here** — *no line on it may contain `emotion`, `feeling`, `mood` or `context`.* **Craft rule 2 given a room.**
- ***The exam is the honest version of the thing 4.4 corrupted***: **material published, pass mark printed on the syllabus before the exam exists, walk out mid-paper without losing an answer, sit it again forever.** *Every clause is the negative of one of Scorn's, and no character draws the comparison.*
- ***The notebook is primary sources; HEARSAY is testimony.*** **4.24's ending is an argument about how a primary source was read**, so the player arrives at it already fluent in the only skill it needs. ***It is 4.10 made into a system***, which is why entries insert into an **authored** order rather than the order they are found.
- ***Eight sections named by the KIND of document and never the subject*** — `SCHOOL NOTES`, `MARGINALIA`, `LAB NOTES`, `RUN LOGS`, `CORRESPONDENCE`, `THE FILE`, `PROSPECTUS`, `PEER REVIEW`. **The player learns the story by reading the filing system.**
- **All 21 rock opera songs read back for this**, *and every proposed entry carries the song or the bible section it is drawn from.*

---

## v11.237 — 2026-09-22

### 9.4 — the type as a colour on the Index entry, and a generator that could not run

- ***The Index entry names the type in the type's colour*** (T-200), **and names BOTH types** — *vanilla showed two and we had dropped to one, which threw away the case the chart is hardest to hold in your head.*
- **One table, two screens**: *`sTypeTextColor` moved out of `battle_move_menu.h` into `src/data/type_colours.h`* — **a type cannot be one colour in battle and another in the Index.**
- ***Palette 1 was the answer.*** **All sixteen of palette 0's slots belong to the dex chrome**; *palette 1 is black in the whole dex palette and nothing draws with it,* **so the entry window copies palette 0 into it and paints two slots.**
- ***Two generators had been unable to run since 2026-09-21*** (T-212): **T-184 made the outline true black and deleted `ramp5`'s fifth coefficient**, *while `gbachart.ramp_step` was still reading `coeffs[3]`.* **The headers on disk stayed correct, which is exactly why it was invisible** — ***nothing re-runs a generator nobody is editing.*** *The regenerated table is byte-identical, which is the proof the fix restored behaviour rather than changed it.*
- ***44 of the 58 PLUGIN descriptions had drifted from their routine*** (T-183b): **T-181's fourteen new routine descriptions never propagated.** *A copying tool has to be re-run every time its source moves, and only re-running it says whether it has.*

---

## v11.236 — 2026-09-22

### 9.4 — the screen that was teaching the wrong chart

- ***The TOOLKIT is a colour chart and nobody designed it as one*** (T-211): **all 58 PLUGINs and DRIVERs share one drawing and are told apart only by a per-type palette**, *so the list the player opens constantly shows eighteen hues beside eighteen type names at once.*
- ***It was teaching vanilla's.*** **VECTOR is red and its disc was pale blue; LOGIC is steel blue and its disc was orange; OPAQUE is near-black and its disc was pale cyan; SIGNAL is cyan and its disc was yellow.** *A player building the intuition 9.4 claims they can build would have built it backwards, from our own screen, using our own names.*
- **`tools/genplugincolours.py` re-ramps all sixteen palettes from `gbasprite.py`'s `TYPE_COLOR`** — *the same table that colours the daemons, read at run time rather than copied, so a disc and the creature it teaches about cannot disagree.* **Vanilla's structure is kept**: *seven entries are the type ramp, the rest is the disc's shading.*
- ***The second half nobody had checked***: **each disc carries the type of the routine actually on it.** *All 58 did — and it is now checked, because a retyped routine would teach a wrong pair silently.*
- **`check_lexicon` gained `check_plugin_colours()`**, *proved by breaking both halves at once* — **a repainted WATER entry and a DRAGON routine coloured GRASS, both named, then both restored.**

---

## v11.235 — 2026-09-22

### 9.15 and 1.6 — all four healthboxes, and the thing on the ground

- ***The THRASHING mark shows on every battler now*** (T-187a), **and last night's "real limit" was a misreading**: *the four per-battler status icons are not four shapes, they are* ***one shape in four palette slots*** — `pltAdder += battlerId + 12`. **A pixel comparison said the art differed and I believed it**; *the tool found the truth by refusing to map nibble 13.* **The sheet gains a fourth row, which costs only ROM.**
- ***A PLUGIN on the ground looks like an installer, not a potion*** (T-208): **29 ground pickups show a disc** — *TM50 in VICTORY ROAD, HM07 in the ICEFALL CAVE, both of the POWER PLANT's.* **A plugin and a driver are the two things in this game that are INSTALLED rather than consumed**, *and a disc is what an installer came on.*
- ***A search that returns zero is a search to check***: *the first grep for these found none, because it looked for `finditem` and this codebase keeps the item in the script's NAME.*

## v11.234 — 2026-09-22

### 1.6 and 4.2 — the fourth surface, and the margin at 240

- ***The PLUGINs described themselves in vanilla's words*** (T-183a). **The TOOLKIT prints the ITEM's description and not the routine's**, *so all fifty PLUGINs and eight DRIVERs read as vanilla on a screen whose every other word is ours* — **and 32 of the last `foe`s were living there.** ***The fix is not fifty more descriptions***: **a PLUGIN is the routine, so the item takes the routine's own words and cannot drift from them again.**
- **With the three held items, the ten in each edition's Index entries and one line of the tutorial:** ***zero `foe` anywhere a player can read.***
- ***OPUS covers 240 daemons*** (T-197), **which is every one whose Index entry is ours.** *The remaining 113 cannot have a margin and the reason is not effort:* **a margin answers OUR entry, and annotating someone else's writing is a note in the margin of a page nobody here wrote.** *They are all unreachable, which is why T-40 left them — the same standard T-120 and T-131 use.*
- ***A trap re-found the hard way*** (T-210): **comparing our entries to upstream byte-for-byte counts SWEPT vanilla as ours** — *61 by that measure, 33 once the vocabulary is applied to vanilla first.* **T-40 wrote that down and I did it anyway.**

## v11.233 — 2026-09-22

### 4.2, 1.6 and 9.15 — the pronoun, the mark, and the margin at 124

- ***"The foe" is gone from everything a player can read*** (T-183). **154 routine descriptions, six ability descriptions and the help system**, *and the finding is that the rules were the easy half*: **19 pronoun breakages found on the first read of the output and 7 more on the second.** *Singular they needs the verb to agree and every other pronoun in the sentence to follow it.*
- ***The healthbox names what persists and marks what does not*** (T-187): **THRASHING is a sawtooth, not a tag**, *because it ends when the fight does* — **and because `THR` is already THROTTLED.** *It sits in the three tiles vanilla itself reserved and never filled, so nothing else in the sheet moves.*
- ***OPUS says something happened***, once (T-203): **"Something has been written in the INDEX."** *It does not name itself, and nothing mentions it again.*
- **The margin is at 124 daemons and 248 lines**, *which is the intended stopping point rather than a shortfall* — **a note on every page is a second Index.**
- ***`PATCH` lasted one day*** (T-206): **the bag already holds one, and a hotfix repairs a defect exactly as that item does.** *A routine taught is not a repair* — **`PLUGIN`**, *which pairs with `DRIVER`: install a plugin to gain a routine, install a driver to reach the world.* **The case is a `TOOLKIT`.**
- **Three HEARSAY names were clipped** (T-204) — *eight tiles is 56px and CRYSTAL CLEAR is 78* — **and the debug build owns six daemons where a margin needs one you own** (T-205), *so the boxes hold every species now, with the met level alternating so both halves of the writing sit on consecutive entries.*

## v11.232 — 2026-09-21

### 4.2 — OPUS, and the margin

- ***A thing on the end of a shelf in THE REPO with no price on it*** (T-197). **It writes one line under an Index entry and does not repair the Index**: *4.2's complaint stands, and this annotates it.* ***The entry measures the daemon; the margin notices the player, and never says so.***
- **Two lines per daemon** — *one for a daemon you levelled, one for a daemon you bound and put away.* **The test is levels gained since you met it**, *which needs no new save data, so an old save earns its margins retroactively.* **Eleven entries have one out of 386, and that is the design**: *a reader annotates where they had a thought.*
- **The page turns over**: *the entry window is full, so SELECT swaps the entry for the margin — and the control row says so only where there is one, which is the only way a player learns OPUS does anything.*
- ***Three readable shelves went in beside it***, *because a thing nobody points at needs a room worth reading.* **`additem` and our own message rather than `giveitem`**: *the fanfare announces a prize, which is the one thing this must not do.*
- **`ITEM_OPUS` is the first item this project has ADDED rather than renamed** — *appended, never inserted, because item ids are positional; and it turned up that `include/constants/items.h` is tracked and hand-maintained where `src/data/items.h` is generated.*

## v11.231 — 2026-09-21

### 1.6 and 2.8 — PATCH, DRIVER, and the end of the HM slave

- ***The last two vanilla acronyms*** (T-198): **`TM` → `PATCH`** (*applied once, changes behaviour, consumed*), **`HM` → `DRIVER`** (*what lets a system reach something outside itself*), **`TM CASE` → `PATCHSET`.** *59 item records, 31 files swept; the tool caught a 243px line and a pocket label whose honest expansion was 104px in a field built for 54.*
- ***A driver is INSTALLED, not taught*** (T-199, phase 2): **holding it is enough.** *The two keys are vanilla's — the MARK is permission, the driver is capability — but no routine slot is spent and no daemon is kept for its labour.* **Answered in one script command, so not one of the six field-move scripts needed an edit.** ***Additive***: *a daemon that knows the routine still works.*
- **Why it mattered here more than elsewhere**: *everywhere else the HM slave is an inconvenience;* ***in this game it is a contradiction*** — **a creature kept for its labour, in a game arguing it has an inside.**
- ***`OPUS` filed*** (T-197): *a thing that writes one line in the margin of an Index entry, after the daemon has been carried long enough, and never a measurement.* **The entry measures the daemon; the margin notices the player, and never says so.**

## v11.230 — 2026-09-21

### 4.2 and 9.4 — the Index names the mark, and two figures lose a seam

- ***The type is a word on the Index entry now*** (T-191, the user's, out of the field test): **9.4 claims hue is a label a player can READ and the game only ever asserted it** — *the body is ramped into the type's colour, T-175 put the type's mark in the footprint slot, and neither was ever named.* **The word sits beside the mark and is gated as the mark is** (*caught, not seen*), *so the two arrive together and each teaches the other.*
- **The battle hint names both screens**: ***`L INDEX.` / `R PERSPECTIVE.`***, *where it used to paraphrase the second as "looks across".*
- ***A seam across four figures*** (T-184a): **`gbaoutline` split every picture on 64 rows because a back pic is a strip of stacked frames** — *the four intro pictures are 64×96, one figure, and the split inked a line straight across CRYSTAL, the player in both poses and the rival.* **A strip's height is a multiple of 64; anything else is one picture.**
- ***T-185's premise was wrong and the play test disproved it*** (T-185a): **the seen-gate is in the page's FILL, not its draw** — *so vanilla never leaked anything; it **dropped** an unseen daemon and let the page close up.* **The unseen are kept and drawn as silhouettes now**, *because on a page that holds a habitat group — usually one or two whole evolution lines — the gap is the information.*

## v11.229 — 2026-09-21

### 9.4 and 4.2 — the ink reaches the daemons, and the Index stops telling

- ***The outline rule reversed where it still kept a trace of the hue***: **a daemon's outline is TRUE BLACK now**, *the same ink every portrait carries.* **Found by measuring the screen rather than the file** (T-184): *a GROWTH daemon's outline read `(24, 33, 24)`, a dark green, and eighteen types meant eighteen different "blacks".* ***The old reasoning survives the reversal*** — an outline that takes the hue stops reading as an outline — **and the way to guarantee it is to give it none.** *454 sprites rewritten; the hue is carried by the three entries whose job it is.*
- ***An unseen daemon is a silhouette*** (T-185): **vanilla's category pages draw every daemon lit and named whether or not it has been seen**, *and a page groups an evolution line* — **so meeting the first of a chain showed you the rest for free.** *Vanilla already prints `-----` for an unseen daemon in the list and already refuses to open its entry here, so the screen knows the rule and broke it in one place.* **Drawn in the ink, named `-----`, number kept.**
- **The move descriptions fit the pane they are printed in** (T-181): *the pane is 113px and `port_vocab` was inferring 108 from vanilla's widest line.* **356 descriptions, zero over, down from seventeen** — *and the fourteen that no wrap could fit were re-said with **them** instead of "the foe", which is 17px cheaper and is what this game already believes about the thing across from you.*
- **HELP could not be closed** (T-182): *the START menu polls a chosen entry's callback every frame, so T-179's HELP entry re-opened itself on the frame it closed.* **Only a reset escaped, and it shipped in all four ROMs.**

## v11.228 — 2026-09-21

### 9.4 and 4.2 — a true black outline, and the battle saying what L and R are

- ***The outline rule amended***: **a TRUE BLACK, not "the darkest colour the picture already uses"** — *one rule in two looks, a red daemon edged dark red where a grey one was edged near-black.* **One palette entry buys it**: *the darkest, unless forcing it would repaint more than a twelfth of the figure, in which case the least-used one.* **23 of 72 portraits and 2 of 4 hearsay pictures needed one.**
- **The battle says what the buttons are, once**: *the first two seconds of a fight the prompt reads* ***L reads. / R looks across.*** *Neither window has a spare line, so a permanent label would displace the question.*
- ***Measured, not guessed***: **the census stops counting art nothing can reach** (*a graphics id something SETS → its graphics info → the `.images` pic table → the file each symbol INCBINs*), **and `tools/gbafaced.py` answers the same for portraits.** *Overworld people 98%, hearsay 100%, and ZERO faced portraits still vanilla.*
- **`gbaowslots.py` re-run**: *the six legendaries a player walks up to, plus MUTEX, KABUTO and OMANYTE, stop being vanilla on the map.* **Overworld daemons 64% → 83%.**

## v11.227 — 2026-09-20

### 4.2 — R is PERSPECTIVE (T-180)

- **R on the battle action menu redraws the fight from where the opponent stands**: *their back where your daemon stands, your daemon's face where theirs was, from art every species already has.*
- ***The information is the argument***: **the two windows become two accounts — THEIR hit points to the number, YOURS only as a shape** (*untouched, marked, hurt, badly hurt, barely up*). **That is what each side knows**, *and nothing says so.*
- ***It costs nothing***: *charging for a perspective would make a player ration the one thing the game keeps asking them to do.*
- ***Three engine facts the work turned up***: **`CreatePicSprite` only assigns `paletteNum` when the tag is `TAG_NONE`** (*a real tag left both daemons black*), **`B_WIN_MSG` is not drawn while an action is being chosen**, *and the prompt box is about eleven characters wide.*

## v11.226 — 2026-09-20

### 4.2 — L is READ, R is AGAIN, and the Help System leaves the buttons (T-179)

- ***The shoulder buttons did nothing***: **vanilla gave the default button mode to its Help System**, *so L and R opened a help tab everywhere and the paging `LR` mode already implements was switched off.* **HELP is a START menu entry now**, *and it is no longer a button mode at all — a mode whose whole content was "L and R open a help tab" would now mean "L and R do nothing".*
- **`L` = READ**: *the opposing daemon's Index entry, from the battle action menu.* ***Which is the worst moment to consult it, and that is the point***: **the daemon is in front of you and the Index answers with a category, a height, a weight and one sentence.** *Nobody is told this* (craft rule 1).
- **`R` = AGAIN**: *the last line said again — a mistimed A loses a line permanently, and vanilla kept no history.*
- ***Held open***: **R in battle as PERSPECTIVE** (*9.2*), *which is a second battle layout rather than a convenience.*

## v11.225 — 2026-09-20

### 9.4 — Draw it at twice the size it is shown (T-178)

- ***The arithmetic nobody had done***: **the checkpoint draws on a fixed 8px grid, so a 512 canvas gives 64 ART PIXELS and a figure occupies about fifty** — *`sf_beauty.png` is 24×50.* **28 of 75 portrait sources were SMALLER than the sprite they became**, *and were upscaled into it.*
- ***Downscaling averages, upscaling invents***: **the portraits that always read are the hand drafts at 270–290px.** *This is why T-177's outline improved every portrait and could not rescue BEAUTY's horns — they are two pixels in the source.*
- **The rule is the canvas: 1024**, *which gives 128 art pixels and lets the reduction do the work.* **14 of the 28 redrawn and taken; 14 kept**, *because a source drawn small is a reason to look, not a reason to redraw — SWIMMER F, YOUNGSTER and LEADER KOGA read perfectly well.*
- ***What the pass recorded about the model is worth more than the redraws***: **it drifts SPECIES** (*three foxes for a jackal and two martens, a rodent for a hyena, a frog for a salamander — which would have put KOGA's species on a second leader*) **and drops CLOTHES** (*a plain seagull, a plain penguin*). *Both are standing negatives now, and a species is described by its features rather than named.*

## v11.224 — 2026-09-20

### 9.4 — Every picture of ours carries an outline (T-177)

- ***The ticket asked for a measure and the measure said no***: **nine statistics against a list made by eye** — *crumbs, blobs, churn, rare colours, thin structures, fringe, loose pieces, edge colours, outline share* — **and none reproduces it.** *Crumbs and churn rank a tweed jacket and a judo gi worst (texture, not breakage); loose pieces finds portraits with two figures in them.* ***The eye was judging legibility of the SUBJECT, which is not a property of the pixels taken one at a time.***
- ***But it found the cause***: **the pictures that read draw 65–74% of their silhouette edge in their four darkest colours; the ones that do not draw it in EVERY colour they have.** *A LANCZOS-resized drawing has a blended edge and a fifteen-colour adaptive fit spends its slots on the blend — BEAUTY holds five near-identical blues from one dress and has nothing left for her horns.*
- **So the fix is not cleaning files, it is the outline the quantizer cannot draw**: *every silhouette pixel takes the darkest colour its own picture already uses.* ***84 pictures, edge-in-its-darkest-four 38% → 100%***, *and idempotent.* **The pass runs inside `gbachar.index` too, so a picture cut in future is outlined as it is written.**
- ***Excluded on measurement***: **the overworld** — *at 16×32 an outline is most of the sprite (T-170).*

## v11.223 — 2026-09-20

### 8.2b — Twelve reachable species nobody had counted (T-131)

- ***Measured, not estimated***: **`tools/gbareach.py` reads the wild tables, every trainer party, every script, the trades, the starters and the closure of `evolution.h`** — *213 species are reachable, and twelve had never been converted at all: vanilla art AND vanilla names, while the register counted itself complete at 229.* **Ten are the Johto strays in the SEVII trainer parties and two are the legendaries at Navel Rock.**
- **POLL → SUPERVISOR, PILOT → SOUNDING, STARVED → QUOTA, FAKEROOT, DUPLEX, WARNING, CACHE**, *and* **TRITON and PHOENIX into the MYTH register** — *TRITON is the one who ended the quarrel between ORPHEUS, ASCLEPIUS and PROMETHEUS, so the myth now contains its own resolution; PHOENIX restarts ITSELF, where ASCLEPIUS restarts what has stopped in others.*
- ***STARVED → QUOTA is the one worth keeping***: **scheduler starvation**, *which is the only true thing about the weakest creature in the games — it is owed a turn and has not had one, and what it becomes gains nothing but its share.*
- **Art: eleven from the sprite server, DUPLEX from code** (*three rounds and eight seeds returned a single-headed quadruped or two separate animals — the DUALCORE wall again*). ***Daemon fronts 55% → 59%, every sprite 57.5% → 59.9%, and reachable-species-still-vanilla is now ONE: the egg picture.***
- ***The lesson is about measurement***: **a scope written as an estimate cannot be re-checked.** *T-131 said "about 190–200", T-176 found 43 it had missed, this found twelve more. The tool answers the question every time it is asked.*

## v11.222 — 2026-09-20

### 9.4 — Which instrument draws whom, and one impression withdrawn (T-174)

- ***The user's ruling: the named cast KEEPS ITS DRAWINGS.*** **The nine that remained went three rounds through the restyle** (*two seeds at 0.45, one at 0.32 with every failure named, judged at 64 pixels rather than at 904*) **and the art they already have is at least as clean as what comes back.**
- ***What the restyle does to a named character***: **saturates the fur** (*HOLT's otter returns ORANGE, which is the Clears' colour*), **dissolves a light garment on light fur** (*AL's cream shirt as a bare chest in three pictures of four*), **dissolves a small held object** (*CAIRN's slate*), **and loses a face's one mark** (*INIT's muzzle*). *The middle two are fixable at 0.32; the fur is not.*
- ***So the split is not old against new***: **a daemon's picture carries a TYPE and a SHAPE, which survive a restyle; a named character's carries an IDENTITY, which is the thing the model is entitled to reinterpret** — *and the overworld carries a walk cycle, which it cannot draw at all (T-170).*
- ***An impression withdrawn, on purpose and in the record***: **three cells suggested the server's portraits were the speckly ones; two measures over all seventy-five said otherwise in both directions**, *and the general question went to T-177 instead of into this document.*
- **`tools/prephires.py`**: *the high-resolution i2i source the CRYSTAL experiment settled, which had been inline and was lost.*

## v11.221 — 2026-09-20

### 4.2 — The Index footprint is the type mark (T-175)

- ***Spotted in play as "some symbol or ink smudge"***: **the 16x16 one-bit FOOTPRINT between HT and WT was vanilla's paw print on all 386 entries** — *the only body on a page whose every other line is a process.*
- **It now carries the daemon's TYPE**, *one mark per chart entry drawn from that type's own 2.2 clause* (`tools/genfootprints.py`, from `species_info.h` so it cannot drift from the chart). **Eighteen marks, 386 footprints, zero vanilla paws left in either ROM.**
- ***Why not a silhouette***: **the entry never says the type** (*Gen 3 keeps it on the summary screen*), *so the slot carries the one fact the page lacks* — **and at sixteen pixels in one bit a silhouette is mush.**
- **ORACLE's mark is drawn and carried by nobody**: *no daemon holds MYSTERY first; the chart is complete, the bestiary is not.*

## v11.220 — 2026-09-19

### 8.9 — MISSINGNO's drawing and colour brought up to T-163

- ***Asked for MISSINGNO's Index entry, and it already existed*** — **8.9 wrote and built it on 2026-09-10** (*category `UNRECORDED`; CONTENT: "assembled from the entries either side"; CONTEXT: "It is not rare. It is uncounted."*), **and T-163's note calling it "still vanilla's" was wrong.** *The user's ruling: keep it — it describes a missing record, not a look.*
- **8.9's two sprite paragraphs marked superseded, not deleted**: *it no longer wears the "??" placeholder and is no longer grey — T-163 gave it the backwards-L of falling green code, ramped to CORRUPT with the greens as accents.* **T-163's note corrected in TODO.**

## v11.219 — 2026-09-19

### 4.7 — RECURSION is shared: PIXELBYTE → REFORGE (T-165)

- ***The user's rulings***: **the two tools that drew this bestiary are daemons** — `PIXELBYTE` → `REFORGE`, *an evolution at 33 in the NUMEL → CAMERUPT slot, ENTROPY/STRATUM (noise made into bytes on the physical layer), no type change needed* — **given by the Celadon Condominiums 3F graphic artist at 25**, *and REFORGE learns RECURSION at 70, S.T.A.R.R.'s own level.*
- **4.7's "given to nothing else in the game" is withdrawn; "learned by nothing earlier" replaces it.** *The same routine in a mind reading its own state and in a tool reading its own output, byte-identical, and nothing in the game says which is which.*
- ***The name.*** **SPRITEFORGE is 11 letters and a species name holds 10** (*the save format's limit*), so it is the Index category, which holds 11. **`FORGE` was taken — MAGMAR has been FORGE since the Kanto seventy-nine** — and `check_lexicon.py` missed it, because it read each surface into a set and species + species collapsed to one label; `gbasprite.py` then built the new drawing over MAGMAR's. **Reverted, and the check now counts doubles within a table** (*trainer classes exempt: vanilla lists some twice*). ***`REFORGE`***: *it forges again from what it last forged.*
- **The room's sign read *GAME FREAK Development Room*** — the same false attribution 8.4's splash line removed — **and now reads *CODEMUSIC Development Room*.**
- **8.2b's register**: *PIXELBYTE → REFORGE join MUSAI and ROVER under "the project's own".*

## v11.218 — 2026-09-19

### 9.4 — The mirror: actors are animals, and a daemon may look like a person

- ***The user's ruling***: **the fable holds for the ACTORS — every person the player meets is an animal — and a DAEMON that reads as a person is allowed, and interesting.**
- ***A perspective twist, the game's subject turned on the cast***: *where the people are animals, the processes look human; the frame decides which one is the person.* **PROOF, THEOREM, MIME and LEMMA MIND, first flagged as drawing failures, are read as the design.**
- **Not licensed**: *an actor drawn human (treatment B made Crystal into Professor Oak), and not a quota — the human-looking daemons are the ones whose process is a human practice.*

## v11.217 — 2026-09-18

### 9.24 — Done: every animation is ours, and two readings the work forced

- ***0 of 356 move animations are still vanilla's*** (**T-134, T-139–T-162**). *Twenty-four families, each a vocabulary that says what its type does.*
- **Clause 3, when a type's colour is itself a neutral: LEGACY is drawn at the highlight of its own ramp**, *so old material wears pale where loss goes dull grey.*
- **Clause 6, one task and no graphic: `AnimTask_DaemonsBlendToUserType`**, *so CAST and RECAST end in the colour of the type the user has become.*

### 10 Open — self-alignment: RECAST answered

- ***RECAST is the COPY family's visible centre*** — **the frame noticed (the longest hold in the family), then the colour of the new type.** *The streaks-drift and ALIGN questions stay open.*

## v11.216 — 2026-09-17

### 2.8 — The "left alone" lists, corrected to what the game says

- ***v11.212 fixed RECOVER and missed five from the same pass.*** **Engine `a62aec091` (2026-09-10) also renamed `ENDURE` → `SURVIVE`, `MIMIC` → `CLONE`, `MINIMIZE` → `SHRINK`, `CONVERSION` → `CAST` and `CONVERSION 2` → `RECAST`**, *and the three "marginal" names `SWIFT`, `FORESIGHT` and `ENCORE` became `UNERRING`, `REVEAL` and `REPLAY`.*
- **"Twelve already work" is seven.** ***No reason was recorded for the five, and none is invented*** — *the lists now match the ROM, and whether each rename was right is left open, not settled by the correction.*

## v11.215 — 2026-09-17

### 10 Open — self-alignment, added to convergence

- ***"The one who holds the frame can become aware of it and shift the frame."*** **Three frame moves as one family: PERSPECTIVE (I take yours, built), ALIGN (you take mine, proposed), and self-alignment (I see mine and move it) — the heaviest of the three.**
- ***Self-alignment is already in the game unremarked***: **CAST changes the user's type to one of its own moves' types, and RECAST to resist the last routine that hit it** — *noticing the frame it was hit through, and shifting.*
- **It is 4.18a's inspectable BELIEF done by the holder to itself, and the answer to Benchmark 8 that is not another imposed frame.** *Open: RECAST as the family's visible centre, a body type that drifts toward its streaks over a run, and whether ALIGN keeps its name.*

## v11.214 — 2026-09-17

### 10 Open — convergence and divergence as a mechanic

- ***Recorded, not decided.*** **Convergence is worth something only when reached from real divergence** — *a mechanic that simply rewards agreement rewards Scorn, whose crime (4.18a) is forced consistency.*
- **Four candidate homes: the streaks (CONSENSUS scaling with a party's overlap, CONTEXT with a pair's difference), double battles, the two editions' records, and Scorn's own fully-converged party.** *Leaning toward Scorn's party and the streaks first; to be answered together with the reverse-PERSPECTIVE question, since both reach for `ALIGN`.*

## v11.213 — 2026-09-17

### 9.24 — What a routine's animation may show

- ***Approved on screen in the T-136 theatre.*** **An animation shows the process its routine names — never a body exerting itself or energy gathered from outside.**
- **The daemon's own palette is the medium and grey is the ground: loss drains toward grey, recovery is colour returning.** *The only colour an effect may add is the routine's own TYPE colour; the streaks go wherever the palette goes; in Halftone the greying wins.*
- ***Script first***: *vanilla's tasks and sprites re-sequenced and re-tinted; new effect graphics only where nothing existing can mean the process (T-137).*
- **Exemplars: RESTORE drawn as a state reloading in three steps; PERSPECTIVE as it already was; WRITE named as the attack case still to solve.**

## v11.212 — 2026-09-17

### 2.8 — RECOVER is RESTORE, and the list that said otherwise

- ***Both of 2.8's "left alone" lists still named `RECOVER`***, **but engine `a62aec091` renamed it `RESTORE` on 2026-09-10.**
- **The rename was right and is now recorded with its reason: `RECOVER` is the POTION** (*1.6d's ladder `RECOVER · DEEP RECOVER · FULL RECOVER · REBUILD`*) — *a routine and an item with one name make a bag and a battle menu disagree about the word.* **"Thirteen already work" is twelve.**

## v11.211 — 2026-09-17

### 9.4 — A streak's step, measured against the right tones

- ***v11.210 tested a streak's light step against the body's mid tone only***, **and a same-type streak's light step is the body's own light tone — distance zero, never measured.**
- **The floor (CIE76 20) is now tested against the body's highlight, light and mid tones; under it on any, the streak takes the dark step.** *118 of 324 pairs.*
- ***20 pairs clear the floor with neither step***, **worst on OPAQUE's near-black ramp (OPAQUE on OPAQUE 10.1)** — *they take the further-off step, and the limit is written down rather than hidden.*

## v11.210 — 2026-09-17

### 9.4 — A streak's step, corrected the day it was written

- ***v11.209 said a streak in the body's own type "reads as a vein" at the light step. The preview disproved it*** — **four CONTENT routines on a CONTENT body showed no streaks at all.**
- **A streak now takes its type's light step unless that sits under 9.4's separability floor (CIE76 20 on the body's mid tone), and then whichever of light and DARK stands further off.** *Measured over all 324 body-and-move pairs: 28 fail at the light step, not only a type on itself — LATENT on LEGACY was 4.3 — and all 28 clear at the dark step.*
- ***And the preview found a bug older than the streaks***: *`gbasprite.py` wrote each species' palette from whichever view it built LAST, the back, so the front drew through the back's accents* — **DEADLOCK's blue badge was black in battle.** *One palette per species now, the back mapped onto the front's accents.*

## v11.209 — 2026-09-17

### 9.4 — The streaks: what a daemon is, and what it understands

- ***A daemon's palette now carries four STREAKS, one per move slot, each the type of the move it knows.*** **The body keeps its own type's ramp — what it IS — and the streaks show what it UNDERSTANDS**, *three FLOW routines and one SIGNAL showing as three FLOW streaks and one SIGNAL.* **An empty move slot's streak disappears into the body.**
- ***It is the first per-individual colour in the game*** — **two daemons of one species that learned differently look different, and one daemon changes as it learns.**
- ***Streaks use the type's light step***, *so a streak in the body's own type reads as a vein rather than vanishing.* **Where there is no individual — the Index — the streaks are neutral grey**, *and nothing says why.*
- **Palette indices 11–14, which were unused; the accents keep 6–10.** *Measured cost: 27 calls in 11 files choose a daemon's palette, each returning compressed ROM data; one C function patches the streaks after load.* **Icons cannot carry it.**

## v11.208 — 2026-09-15

### 8.5 — "Nobody else changes" is struck

- ***8.5's 2026-08-29 ruling — "the Clears get ears, tail and value; nobody else changes" — is superseded and struck.*** **Its reasoning was a Game Boy fact** (*"at 16×16 a character has about three pixels of head… a badger and a bear are the same eight pixels"*), **and 8.5's own amendment of 2026-09-04 had already removed the floor from it**: the GBA portrait is 64×96, where a fox is a fox.
- ***9.4's fable rule (2026-09-06) governs the cast***, and it settled the question the amendment left open — **by generating four treatments and rejecting the animal head on a human body because *it failed on a bug catcher in shorts***, which is a generic class sheet tested directly. **Its three clauses are about rendering, not about who is an animal.**
- *Recorded because T-115 through T-120 are built on 9.4 and about a hundred sheets are in the ROM;* **the struck sentence contradicted them.**

## v11.207 — 2026-09-15

### 5.3 — TILT's room, redrawn

- ***Lurid's invisible-wall maze is new, in two halves*** **joined by four corner pads that turn you one way only, clockwise** — *the first half ends at the upper-left pad, the second begins upper right; the lower-left pad has a pocket of its own, so the first half cannot be skipped, and it is the second half's way back.* **This replaces 5.3's "keep vanilla's invisible-wall maze".**
- ***When TILT loses, the walls show***: **every leaning floor tile a wall mostly covers swaps its light and dark, and a lit way opens straight from his dais to the door.** *T-109.*

## v11.206 — 2026-09-14

### 9.23 — Brazen's roundels

- ***Brazen's two red GYM roundels are boards now***: **MARK before the BENCHMARK, as in the other seven towns, and QED before the PROOF HALL.**
- ***The CHECKPOINT and REPO drawn over each other*** **were Quicksilver's pair, which stand wall to wall** — *the shared drawing let one building's blocks show inside the other's footprint.* **T-85's town-tile redraw already gives each its own blocks, and they now read cleanly; no Sevii island has the two touching.**

## v11.205 — 2026-09-14

### 4.4 — The gold leaf, drawn

- ***Quicksilver's lab board is gold leaf with SCORN on it and one corner curled back over older lettering***, **replacing vanilla's red squiggle** (`tools/gbaislandsigns.py`); *One Island's Net Center board reads NET.*

## v11.204 — 2026-09-14

### 9.23 — The buildings in detail, on town tiles

- ***35 of 37 buildings are redrawn on their own town's tiles*** **with far more detail than the shared tileset can hold** (`tools/gbacivictown.py`); *the shared drawing stays as the fallback.* **Lurid's BENCHMARK (beside a connection) and Brazen's REPO (no room) keep it.**

## v11.203 — 2026-09-14

### 9.23 — Buildings that are not houses

- ***The BENCHMARK is a colonnade, the CHECKPOINT a rotunda, THE REPO stacked containers***, **chosen from concepts.** *A BENCHMARK's two door pillars wear its leader's type colour from each town's unused palette row 7; its frieze carries the mark's name; its board reads MARK.* **The CHECKPOINT's checkmark plate goes.**
- ***Detail is bounded by the General tileset.*** **45 duplicate tiles were freed (`tools/gbadedupe.py`)**, *and the drawings use 127 of 132 slots.*

### 9.22 — The sandbar, small, and why the first one glitched

- ***The engine does not redraw the screen when you cross a connection***, **so the first sandbar's same-id-different-drawing trick showed Blanche's drawing in Quicksilver's palette.** *Reversed the same day:* **a three-row bar with sand arms down both sides and a channel seven cells in from each edge**, *so nothing secondary, the border included, is on screen at the crossing.*
- ***A sketch under the visitor log***: **one rabbit three times — faceted, split, whole** (*4.6's forms, never named*).

## v11.202 — 2026-09-14

### 4.3 — Al calls her CRYSTAL

- ***What AL calls her read oddly on playtest*** [private: SECRETS §2]. **Her name, as 4.1 already says of her: every other authority has a role and she is just her name.** **Eleven lines in the lab and the Clears' house; logged in Reversed.**

### 8.2b — The last eight a player can meet

- ***TOGEPI → TOGETIC is TRUST → HOPE, AZURILL is VALENCE, WYNAUT is RANKLE*** *(islands)*; ***OMANYTE → OMASTAR is MAGTAPE → MAINFRAME, KABUTO → KABUTOPS is DRUM → PUNCHCARD*** *(Kanto).* **Each with a new Index entry and category.** *LUGIA and HO-OH are not meetable; the other 183 stay unnamed.*

### The RUNNING SHOES

- ***Mom tells you to hold B, in her own voice***, **and running works indoors on every map but the five link rooms.**

## v11.201 — 2026-09-14

### 9.22 — No seams, and the station under the sandbar

- ***A style may change; it may not change on open ground.*** **Route 1's trees follow the grass** — *broadleaf wherever it is coloured, birches only in the pale stretch* — **and Blanche's chalk path runs unbroken to the ledge at row 26**, *the grass changing at the first pale ledge's lip.* ***Route 21's line of rocks becomes a sandbar the width of the sea***, **deep enough that no water is in view as you cross into South.** *Reverses two rows of* Where the pale ends.
- ***Why the joins garbled:*** **a connection draws seven rows of the neighbour with your own tileset** (*engine.md trap 14*, `tools/gbaseams.py`). **The sandbar's water sliver has the same ids in both tilesets and a different drawing in each.**
- ***A hatch on the sandbar leads to an emptied research station*** — **the room of Crystal's session with BunnyArtsai, cleared: a visitor log reading `CRYSTAL CLEAR. SEPT 3. PURPOSE: SESSION.` and `TRANSCRIPT: WITHHELD.`** *It proves the session and shows nothing of it (4.10); the date repeats SEPT 3 rather than adding one.* **Chosen over showing the session.**

### 4.7 — S.T.A.R.R. knows GOTO

- ***It is what later flies the player***, **so it learns GOTO at 70 beside RECURSION and is HM-compatible**; *the debug party's GOTO moves to it from SEEKMUSAI.*

### 9.23 — No GYM, and not houses

- ***Every sign and line says BENCHMARK; the title stays LEADER***, *chosen over PROCTOR.* **Next: each kind its own silhouette (T-77), and a BENCHMARK's pillars in its leader's type colour (T-78).**

## v11.200 — 2026-09-14

### 9.23 — CHECKPOINTS, THE REPO and the BENCHMARKS, as buildings

- ***A symbol per kind replaces the Poké Ball*** — **a restore arrow, a stacked package, a gauge needle** — *on doors, signs and the CHECKPOINT floor; signs carry no letters.* **Roofs are teal, amber and slate in our own shapes.** ***Inside, a rack of BOX slots restores daemons, the REPO shelves package bins, and BENCHMARK statues become a scoreboard plinth.*** *T-61's grass also reaches Blanche's pale tall grass.* **T-62 to T-65.**

## v11.199 — 2026-09-14

### 9.22 — The world's own trees, water and grass

- ***The General tileset's nature is redrawn in place for every outdoor map.*** **Trees are a round broadleaf, traced piece by piece from vanilla's standalone and forest trees; water is ripple dashes on vanilla's blues in both animated groups; grass is a meadow green with our own sprig, tall grass a field of blades, and the walking effect to match.** *Exact colour replacement across 58 outdoor palettes keeps every seam.* **T-61.**

## v11.198 — 2026-09-14

### 9.22 — Where the pale ends

- ***The pale runs out along both roads, so the colour returns away from the edge seen from town.*** **Route 1's last ten rows, its sides and its top row are birches and pale ground; all of Route 21 North is pale — channel, sea, rocks, sand bars and shore — ending behind a line of rocks with a surf gap.** *Route 21 South keeps Quicksilver's tileset and its colour.* **Signs read BLANCHE, LAB, ? and RT1 in a 3x5 font.** *Build: map changes now reach the ROM (engine.md trap 13).* **T-60.**

## v11.197 — 2026-09-14

### 9.22 — Two households, two buildings

- ***The player's house is a timber cottage; the Clears' house is the lab's pale stone with a glasshouse.*** **Both stay on vanilla's footprints and share the one animated door, each with its own frame around it.** *The cottage is drawn in row 11, the stone house in the lab's row 9 with two new greens; no gold, so the lab keeps the only warm note.* **The daisies are bolder (T-58).** **T-59.**

## v11.196 — 2026-09-14

### 9.22 — Blanche's ground, drawn

- ***The runtime wash was the stopgap; Blanche's ground is now drawn.*** **Silver-green grass almost white at the tips, white chalk paths, white-barked birches, white flowers and a clear pale pond** — *no colour anywhere, so the lab's gold stays the only warm note.* **Drawn as Blanche-only copies in its own tileset and rows 7 and 12; the flowers and water get their own animation; the wash comes off whatever the new tiles replace.** *The sprite workflow gains `view: terrain`.* **T-58.**

## v11.195 — 2026-09-14

### 9.22 — Crystal's lab, from inside

- ***A working lab, lived in.*** **Oak's red machine becomes the PORT a BOX connects through (1.3); the long shelves hold her journals (4.24), never remarked on; the two tutorial posters get new text.** *Every piece stays on its tile, so every script and wall stays valid.* **T-57.**
- ***The Blanche lab and the ground wash are built*** — **T-53 to T-56 closed**: *the lab exterior, the pale houses, the runtime ground wash, and the lab's own interior tileset.*
- ***The sprite workflow draws rooms***: **`view: interior`.**

---

## v11.194 — 2026-09-14

### 9.22 — Blanche's buildings, and the one warm note

- ***Environment art starts with CRYSTAL CLEAR's lab***: **pale stone, a flat slate roof, tall windows, and one line of gold at the door** — *the Clears' family colour, carried as a colour and never as lettering.*
- ***Blanche goes pale and the lab does not.*** **The houses and fences move onto Blanche's own palette rows with pale copies of the common colours; the ground and trees wait for a Blanche-only runtime wash.** *The lab's interior splits from the Quicksilver lab's tileset.* **T-53 to T-56.**
- ***The n8n sprite workflow draws buildings***: **`kind: environment`, top-down three-quarter or front, no lettering.**

---

## v11.193 — 2026-09-14

### 9.21 proposed — time; the GLOBAL INDEX plan; THE ANNEX reachable again

- ***9.21, proposed and not built:*** **a clock made of play time** (*FireRed has no RTC; `SaveBlock2` already saves play time, so nothing new is stored*), **day as CONTENT and night as CONTEXT**, ***and the four seasons as the Review Board's four humours*** — *spring VECTOR, summer ENTROPY, autumn LATENT, winter FROZEN* — **leaning the wild tables.** *Built on two precedents already in the engine: ALTERING CAVE's table switch and 8.6a's palette pass.*
- ***The GLOBAL INDEX in the islands*** **goes to the Open log with a derived placement for review** (`tools/plan_global_index.py`): *235 species past #151, 33 met today; edition by Tier 2's lean, habitat by type, stage by island.* **It collides with 2.10 — about two hundred more names.**
- ***THE ANNEX is reachable after 4.34***: **the ARDOR CITY ferry sails there once Crystal has read the package.** *PROTEUS had been standing on an island nothing could reach.*

---

## v11.192 — 2026-09-14

### 4.34 — THE SCHOLAR, and S.T.A.R.R. says where to take it

- ***The Owl's house is THE SCHOLAR'S HOUSE***, **and the TM line names him the same way** — *"MR. CONSTRUE" was a vocabulary sweep's name for vanilla's MR. PSYCHIC, not anybody's.*
- ***S.T.A.R.R. speaks once, the moment it is caught***: **ONE READER IN BRAZEN HAS NOT DECIDED YET. TAKE ME TO THE SCHOLAR.** *On playtest nothing pointed at the Owl scene. It names a place and a person, never what the argument is.*

---

## v11.191 — 2026-09-14

### 4.10 — the founder's photo is Crystal, and the plate carries its file number

- ***The photograph in the Quicksilver lab is Crystal***, **redrawn in the Lab tileset's four photo tiles** — *vanilla's was Dr. Fuji.*
- ***The plate's file number is `PR-0903`***: **a personnel record numbered by the day it closed**, *so it repeats SEPT 3 rather than adding a date to the scheme.* **The first date stays unread and the plate does not name her** — *CLEAR is found under the gold leaf.*

---

## v11.190 — 2026-09-14

### 9.10 — the player walks, and REASON and INSTINCT differ by the tail

- ***The player's overworld sprite is the grey monkey from the portraits*** **— wide brown hat, long cream coat open over black, the strap to the BOX, boots, a tail — for walking, running, the head-shake and raising an item.** *Bike, surf and fishing are T-52.*
- ***The one difference between the two figures is the tail:*** **REASON's curls up on its right, INSTINCT's hangs and curls down on its left.** *A face cannot carry "two people" at sixteen pixels; a tail can, from every side, without being an opposite.*
- ***`player.pal` is remapped by role***, **because all seven player sheets share it** — *so the sheets not yet drawn read as a rough version of the figure rather than as noise.*

---

## v11.189 — 2026-09-14

### 4.34 — the Owl signs something, and S.T.A.R.R. is seen arguing

- ***Ruling 1 reversed on playtest.*** **The Owl said he would put it in writing and sign it, then handed over nothing — so a playtester came out of the scene unsure anything had changed.** *He now writes, signs and seals a* **PEER REVIEW** *addressed to the people who signed the first one; the player gives it to Crystal with the package.* ***Its contents are never shown***, **which is what the ruling was protecting.**
- ***S.T.A.R.R. is narrated, never quoted.*** **Three lines — a page of handwriting, an answer, an answer that does not stop — so the Owl is visibly answering something**, *and the machine's argument is still never written down.* **After the concession it turns toward the door; without the package it says it is waiting.**
- ***MR. CONSTRUE is an owl*** **in the overworld**, *in his own sprite slot: the balding man he replaced stands on 29 maps.*

---

## v11.188 — 2026-09-13

### 8.6a — in Halftone, everything is grey

- ***Reversed on playtest:*** **v11.187 kept your own daemons and the menus in colour in Halftone; a grey town with a coloured team and a coloured message box read as a filter with holes.** *Now the whole screen is grey there — you, your daemons, the healthboxes, the menus, every text window — except during PERSPECTIVE's flash, which brings all of it back for a second.*
- ***Built as one pass, not many loaders.*** **The grey is applied once a frame to the faded palette buffer, just before the vblank copies it out**, *leaving the unfaded buffer in colour so the flash is a single copy and a flag.* **The per-loader greying in `battle_bg.c` and `battle_gfx_sfx_util.c` is gone.** *EWRAM unchanged at 261040.*

---

## v11.187 — 2026-09-13

### 8.6a, 4.6, 4.7 — Halftone's grey reaches the tower and its battles; PERSPECTIVE flashes; RECURSION exists

- ***Halftone's tower was in colour*** **because the tint checked the town's map section and the tower has its own.** *All seven floors are grey now, tiles and people.*
- ***A battle in Halftone keeps the world's rule.*** **The scene and the side you face are grey — daemons, the tower's ghost even once the RESOLVER unmasks it, and the trainer — while your own daemons and the menus keep their colour**, *because "a daemon has as much colour as it has accumulated" and the move menu's type colours are how the chart is read.*
- ***PERSPECTIVE flashes the colour back in Halftone***, **about a second, spanning the moment the form changes.** *4.6's open question — would MOCK make the flash common? — is settled by place: the flash only happens in the one grey town.*
- ***RECURSION is built***, **on Fury Cutter's counter rather than the Bide surgery 4.7 assumed for the Game Boy build**: *+50% of base per consecutive use to ×2.5, reset by a miss, a skipped turn or any other move.* **Base 60, EMERGENT, S.T.A.R.R.'s at 70 — its Doldrum Cave level — and forbidden to Metronome, Mimic, Sketch and Mirror Move.**
- ***ARTSAI now carries PERSPECTIVE when met at 50.*** **It was learned at 10 and always pushed out of the four newest moves**; *it is taught again as ARTSAI's level-50 move.*
- **Debug kit:** *ARTSAI ignored every command because Gen 3 makes a player's Mew obey only with the official-event flag, which a created daemon lacks — the kit sets it. The kit also carries the RESOLVER now, and SEEKMUSAI carries the HMs instead of S.T.A.R.R., whose four slots had all been field moves.*

---

## v11.186 — 2026-09-13

### 9.4a — the move menu: a type as a word, and what a move does

- ***A move now carries two things on two channels.*** **Its name is written in its type's colour** — *step 4 of the ramp, the same step a badge's ground uses* — **and a 4px mark before it says what it does**: *blank for a move that hits, then ▲ raise, ▼ lower, × afflict, + mend, ■ guard, ○ other.* **The info box names the highlighted move's type in that colour, with no `TYPE/` label** — *the label was 23px and already pushed EMERGENT and HARDENED past the box.*
- ***No hue changed for contrast*** — **step 4 of every type reads on white, worst FROZEN at 5.7:1.** *The font's own arrows are 8px and would overflow fourteen names; the marks are 4px and overflow none, drawn into seven font cells nothing uses.*
- ***HARDENED is tempered straw and OPAQUE is near-black*** — **`TYPE_COLOR` had fifteen entries for seventeen types.**
- **Not reached:** *the type badges, whose sheet has thirteen colour slots for eighteen types.* **Still open:** *LOGIC and LEGACY are nearly one colour as text, and the dark types read as plain text at step 4 — the measured alternative is one flag.*
- ***`tools/gbamovemenu.py` imports its classifier, marks and colour maths from `tools/gbachart.py`***, **so the chart a reader checks and the ROM a player holds cannot disagree.** *The chart is generated now too.*

---

## v11.185 — 2026-09-13

### 8.10 — the self-model was rehearsing its faults

- ***`<self>` is read back every turn and the aside speaks as the person it describes.*** **Asking for "a tendency, a habit, a fault named plainly" cast every fault as a character to perform** — *and the field's own good example, "I commit to a route before I have checked it", came back as four of six entries.* **Now it describes the player it is becoming**: *"someone who checks the collision data before committing."* **Still a description, not an instruction.**
- ***An example inside a description is not illustration, it is the most likely output.*** *And an exact-match dedup needs the writer told to repeat itself exactly, or paraphrases fill every slot.*
- **Also in engineAi:** *the progress loader now takes step definitions from the template by id and only progress from the run* — **the running server had been writing its in-memory copy back over two corrected files**; *and memory, playtest and the backchannel scroll.*

---

## v11.184 — 2026-09-13

### 8.10 — what the playtest channel taught about asking

- ***Five changes to get one honest entry into `playtest.json`, and none was a bug in the tool.*** **Arrival-only was too rare; an ACTION cost the agent its only tool call per turn; "USUALLY EMPTY" produced `kind=""` for 130 steps; an open question with a sanctioned no got the no; and `NOTED` had no test to fail.** *`aside` had already solved every one of them* — **it is a field, it describes a stance rather than a policy, and it never gives the model a drawer.**
- ***`NOTED` is removed.*** **18 of the first 20 entries, sixteen of them play narration on consecutive turns**, *and "an observation with no verdict" is exactly what `aside` already is.* **Replaced by one test: *would this still be true tomorrow, for somebody else?*** *Plus a 15-step throttle as a backstop, since removing the drawer does not stop flooding arriving under another label.*
- ***A person at the controls was invisible to it.*** **The first CONFUSED that looked like a bug was the author saving the game** — *the agent pressed B, a person drove to the save screen, and it filed a confident causal claim about a cause that was not it.* **There is now a pause**: *the wanted state rather than a toggle, gated above the loop's `try` so idle is not counted as work, and the agent is TOLD on resume rather than left to guess.* ***And `aside` and `playtest_kind` both now say a person may take the controls without warning.***

---

## v11.183 — 2026-09-12

### 8.10 corrected — the harness is not blind, and the finding is sharper for it

- ***v11.182 said the harness "cannot see colour at all" and that the agent was "playing with the type labels removed." Both are false.*** **`screenshotService.js` sends TWO images every step** — *the frame upscaled ×3 nearest-neighbour, and the same frame with a coordinate grid composited over it* — **and nothing in that path desaturates anything.** *`keepLastNUserMessagesWithImages` defaults to 2, so the current screen is always in the request.*
- ***So 9.4's hue was in front of it, the type badges were on screen, the summary screen was one menu away — and it still reasoned in Grass and Electric.*** **Which makes the finding worse than a missing channel and much more useful:** ***the names do not merely have to carry a model, they have to beat the model the reader already has.*** **2.6 asks whether a player can generalise or only remember; this reader could do either and chose to remember.** *A pretrained reader translates back whenever translation is possible — a cost of renaming 2.6 never priced and cannot price from the chart alone.*
- ***And the harness already knew this about itself.*** **`promptBuilder.js`, written about an unrelated bug:** *"the agent was being told, **in structured text it trusts more than the screenshot**, that it stood in a battle colosseum inside a dialogue."* **The screen is sent; the text is believed.** ***A channel that is present and under-weighted fails exactly the way a missing one does and is far harder to notice*** — which is how this section got it wrong the first time.
- **New fork, recorded rather than decided:** *nothing tells the agent that colour IS the type.* **Saying it makes the run measure 9.4 — whether a reader handed the model can use it. Leaving it unsaid keeps the run measuring 2.6 — whether the words win against priors.** ***Both are worth measuring and they are not the same run.***

---

## v11.182 — 2026-09-12

### 8.10 — the first playtest finding came from the empty file

- ***Asking only on first arrival was too rare, and the run proved it in one number.*** **Step 871, last new map at step 666** — *205 steps with nothing to trigger on* — **and it fails worst exactly where it matters, because a stuck agent stops entering new maps and a stuck agent has the most to say.** *Arrival now has a floor: sixty steps without an entry and it is asked about the last stretch anyway* (`engineAi` `ccaf769`). **Two counters, because one would re-ask every turn for as long as the agent declined.**
- ***But the run had already produced a finding, in `objectives.json`, where nobody was looking.*** **"AERON alone still struggles vs FLOW gym. Need to level JINX, find a *Grass or Electric* type in tall grass…"** — ***it read FLOW off the screen and then reasoned in vanilla types.*** **The chart is legible enough to navigate and it is not learning that from us; it is remembering Pokémon.** *Which is 2.6's question arriving as evidence: can a player generalise, or only remember?* ***This reader remembered.***
- ***And then it ground Route 4 for 205 steps for something that is not there.*** **Route 4 land is PING, NIBBLE, WORM, PREEMPT, SECTOR — no GROWTH and no SIGNAL**, *and the nearest is `WEED`/`SNARE` on Route 5, past Doldrum.* **That is vanilla's structure, not our bug.** ***The finding is the other half: it could not tell from five names that none of them was what it needed, and had to bind them and look.***
- ~~*Which reframes what the AI playtester is: the harness reads RAM by symbol name and cannot see colour at all.*~~ ***WRONG, and corrected in v11.183.*** **It sends two colour images every step.** *The claim was asserted without reading `screenshotService.js`.*

---

## v11.181 — 2026-09-12

### 8.10 — the slice was played, and the record was what was missing

- ***8.1's last line said the next milestone was Benchmark 1 beaten on hardware and 8.6 recorded that as binding. Both were true when written and neither was updated.*** **The slice has been played through by hand and an agent has run it unattended** — *770 steps, eight MARKS, thirteen maps, past Slate and out toward Doldrum.* **The sentence stood for eleven days and 171 version bumps while it was already false.**
- ***This is 8.7's unswept-ruling rule arriving somewhere worse than a name.*** **A stale FACT costs a reader one correction; a stale INSTRUCTION costs them their next decision** — *and "the next milestone is X, not another section" is the one sentence in the bible whose whole job is to say what to do next.* ***The milestone was met and the milestone was not closed, and only one of those two is a project problem.***
- ***And the unattended run's empty file is the other finding.*** **`playtest.json` is `[]` after 770 steps, while `asides.json` holds 200 — every one of them tactical.** *The tool was never the problem:* **`playtestActionSchema` is in the LEAN set and `playtest.js` is one of the better-designed things in the harness**, *with `CONFUSED` correctly called the valuable one and the file deliberately never returned to the agent.* **The difference is that asides are ASKED FOR** — *playtest's only ask was the last paragraph of `<reflect_now>`, which fires solely when the primary objective is replaced,* ***and which carries a comment warning that the reminder block is exactly where `reflect` itself went unused for 357 steps.*** **The same burial, applied to a different tool, by the person who wrote the warning.**
- **So the file's own opening line was still literally true — *nobody has ever asked it what it thought of the place.*** **Fixed in `engineAi` `df80922`: asked on FIRST ARRIVAL at a map**, *which is the one turn where the agent is a cold reader of a place — and being a cold reader is the entire reason its feedback is worth more than ours.* ***Walk the same room twice and it has already worked out what the sign meant, which means it can no longer report that the sign was unclear.***
- **Rate-limited by steps since the last entry rather than per map**, *so a building with four doors asks once.* **And it is allowed to say nothing** — *"most rooms are just rooms"* — **because a nudge that demands an answer manufactures one.**
- ***The next milestone is no longer "play it".*** **It is `playtest.json` with entries in it, read once and acted on** — **T-50.** *Every check this project owns reads a table.* ***Nothing reads a session.***

---

## v11.180 — 2026-09-12

### Open log — does the frame family want its reverse?

- ***`PERSPECTIVE` is TRANSFORM and every copy move in the game runs the same direction.*** **`ASSUME`, `CLONE`, `IMPRINT` and `COPY STATE` are all *user ← foe*; `SWAP SCOPE` is the only mutual one.** *No generation of the source game has a target-becomes-user move at all* — **Pokémon has a move for empathy and none for imposition.**
- ***The reading is 4.18a's.*** **A clarifier weighs two threads at a perspective stage and 8.5 records the failure as *one vote could be raised***, so the reverse is not *"you become me"* but ***"your resolution comes out where I wanted it."***
- **The mechanic with a visible argument is *the target's type becomes the user's*** — ***you hand them your weaknesses.*** *Entrainment (the ability version) is nearly free in C and 2.11 makes it the more chilling read, but a player will never notice it.*
- ***CONTEXT, and never CORRUPT.*** **CONTENT for *I become you*, CONTEXT for *you become me*, and 0.4 says neither input wins** — *the two frame moves as the two halves of recognition, never stated.* **CORRUPT would make the type the moral, which is craft rule 1 breaking.**
- **`ALIGN` is the name**, *and Benchmark 8 is alignment.* ***And the risk is the vehicle***: **the CC-7 is the obvious source and 4.32's point is that nothing points at it.**

---

## v11.179 — 2026-09-12

### 2.13 — the names, read against their own tables

- ***Every check this project owns compares names to OTHER names.*** **`check_lexicon` finds collisions, vowel-drops and stale prose; `gbacoherence` reads a daemon's ROUTINE LIST against its type.** *Nothing had ever read a NAME against the row it sits on* — **which is the axis "some of these feel like generic renames" is actually about.**
- ***The check fires on CONTRADICTION only, and the bound is 2.6's own:*** **silence costs a lookup, a contradiction costs trust.** *`PRUNE` dealing flat damage is silent and fine; `REINFORCE` lowering the target's DEFENSE is not.* **And 2.8's bound holds too — `WRITE`, `FLIP` and `PUSH` were settled on purpose, so plainness is never a fault here.**
- **Seven of 574**, *which is the honest headline: the impression was right about the axis and wrong about the scale.* **`REINFORCE` → `FATIGUE`** *(metal fatigue is armour giving under repeated load)*, **`DEPRECATE` → `LONG SUPPORT`** *(an LTS release is old, still maintained, and better than you expected)*, **`DISSOLVE` → `PASSIVATE`** *(the layer that makes metal unreactive — acid and armour in one word)*, **`NOISE` → `RESIDUAL`** *(ENTROPY's clause is "noise and heat"; `RESIDUAL · ANOMALY · OUTLIER` keeps 4.26's statistics line whole)*.
- ***And a class the original count missed.*** **`CHARM` → `TRANSPOSE`**: *vanilla's CHARM is our `DOWNCLOCK`*, **so two moves answered to one name and the wrong one had it.** *A name that is vanilla's name for something else is invisible from either table on its own.*
- ***`IRON TAIL`'s DESCRIPTION had doubled down on the error***, reading *"adds more of what was already holding"* in front of an effect that takes armour away — **so it was not tolerating the wrong name, it was arguing for it.** *Four descriptions rewritten with the names, and four trainer-tower nicknames on CLEFFA followed the species.*
- **Three stayed, each a ruling with its reasoning in the tool.** `SUBSTRATE` is 4.25's on purpose; `SUSPEND` is *a verb it performs, not a type claim*; **`FAULT` is not an exemption at all** — *STRATUM owns the compounds and not the bare noun, so it is a word the check deliberately does not list.* ***A ruling that can never fire is worse than no entry.***

---

## v11.178 — 2026-09-11

### T-48 — the last two vanilla place names in the game

- ***`KANTO` → `GAMUT`, `SEVII ISLANDS` → `THE MARGINS`***, and `SEVII ISLE 6`–`24` → `MARGIN ISLE 6`–`24`, *which keeps 8.2a's grace note that a place carrying its island's number is a place nobody named.* **3.1 renamed eleven cities and port_sevii named twenty-one island places; the two containers were never asked.**
- **A `GAMUT` is the complete range a system can reproduce, and no device covers what an eye can see** — *0.2's image-making vocabulary and 0.4's sensation/perception split in one word, for the region whose towns are each one colour.* **A `MARGIN` is the zone between the mainland and the deep, the band at a classifier's decision boundary where the hard cases live, and the edge of a printed page.** ***Each region is named in the other one's language.***
- ***`THE HOLDOUTS` was the recommendation for a day and the check retired it.*** **`LOOKOUT` — SENTRET and FURRET — is edit-distance 3, the same `<word>`+`OUT` shape, and ISLAND-ONLY**: *a player standing in THE HOLDOUTS would be catching LOOKOUTs.* **`check_lexicon` could not have seen it — its near-collision rule is vowel-insertion only.**
- **27 substitutions in 14 files, 7 mapsecs, one item description, one authored rewrite.** *SevenIsland's naming joke was a folk etymology for `seven`, twice over;* **the shape is kept and only the thing explained wrongly changed.**
- ***Two of the tool's own bugs are the part worth keeping.*** **`THE MARGINS` carries its own article and the first sweep wrote `the THE MARGINS` seven times** — *tree reverted whole and redone, not patched.* **Absorbing the article then ATE a `.string` boundary**, *because a three-word match replaced by two words drops a gap* — **caught by the tool's own re-split guard before a byte was written**, and the gaps that carry a boundary are now kept first.
- ***And the same seam caught the verification.*** **`gbastr` reported `out of paper` missing from the ROM because the line breaks between `of` and `paper`** — *the fourth time in one session, now at the last step instead of the first.*

---

## v11.177 — 2026-09-11

### 2.12 — five later-generation mechanics, four worth having

- ***The berry premise needed correcting first: Gen 3 IS the berry generation.*** **43 of them ship in FireRed and 1.6d already named the lot as `TRAP` handlers.** *Berries are not a thing to add.* **What is genuinely later-generation is the TYPE-RESIST berry**, ***and it is the best fit in the whole question***: *seventeen `<TYPE> TRAP` handlers beside seventeen `<TYPE> GAIN` items* — **one shelf of the Bag turns a channel up and the other catches it, and 1.6c's claim that reading the rack is reading the chart becomes true both ways.** *One hold effect, one check at `TypeCalc`, seventeen items.*
- **The physical/special split is `IS_TYPE_PHYSICAL(moveType) (moveType < TYPE_MYSTERY)`, `battle.h:475`** — *so `TAMPER` is physical because CORRUPT is, and tampering with data is not a physical act.* ***The code is +355 bytes and 7 call sites; the job is 354 judgment calls***, and **5.3b already had to design around the Gen 3 rule in so many words.** *1.6d's `WATTAGE` and `BANDWIDTH` are the distinction the split would make legible.*
- ***The overfit state is Benchmark 4's own lesson and it is not a mechanic.*** **Same routine several turns running: stronger at that one, weaker at everything else** — *overfitting and habit, neither said.* **`FURY CUTTER`'s counter already exists.** ***`OVERFIT` is a species***, so the seventh state needs a name first.
- **Temperature as a room at Benchmark 7** — *widen the damage roll, lift crits, drop accuracy, both sides, on a flag.* **5.3b built that plumbing for SCORN already.**
- ***Catastrophic forgetting is already in the game and nobody has noticed.*** **Four routines and learning a fifth costs one** — *vanilla's oldest mechanic, sitting in this design since before the design.* **It needs no code, only a STREAM line that does not explain it.**
- ***And one rejected, on 2.6's own grounds:*** **an effectiveness preview that is sometimes wrong.** *It is the thesis as a UI element and it must not be built* — **"a contradiction costs trust in the chart, and the chart is the argument."** ***The test for anything further: does it make the argument legible, or unreliable?***

---

## v11.176 — 2026-09-11

### 0.6 — the bridge, and the direction it runs

- ***The intent was there before the first line was written and it had never been written down***, which is why it kept arriving in pieces: **8.2b found it in the bestiary, 8.2a found it in the tone rule, and 4.32 built a whole room out of it.**
- > **KANTO teaches machine learning by reaching for the reader's own mind.**
  > **THE ISLANDS teach the mind by reaching for machine learning.**
  > ***The name is the subject. The unsaid half is the bridge. And the bridge reverses at the ferry.***
- **Why it has to reverse:** *you explain an unfamiliar thing with a familiar one, and which one is familiar changes during the game.* **By Act 2 the player is fluent in a vocabulary they did not have in Blanche Town**, ***so Act 2 hands them a mind and describes it in the language they were taught on the way here.*** *The player is what got carried across, and nobody says so.*
- ***The rule is about the unsaid half, not a word in every entry.*** **A quota would wreck the writing and break craft rule 1 in one stroke**, *because a gloss that names both halves has stated the connection.* **`NIBBLE` already obeys it with no psychology in it at all, and `RUMINATE` is the same move mirrored** — both are entries written before the section existed.
- **So T-45's island register stands**; *what is new is the second half.* **The pass is a READ, the shape of T-07 and T-08** — **T-47**.
- ***And it renames the last two vanilla place names in the game.*** **`KANTO` is 3 strings and 12 dialogue lines; `SEVII` is one string, 14 mapsecs and a handful of lines** — *measured, and neither is expensive; they were simply never asked.* **Recommended: `GAMUT` for the mainland** — *the complete range a system can reproduce, and no device covers what an eye can see* — **and `THE HOLDOUTS` for the islands** — *the data deliberately kept out so you can find out whether the model generalises.* ***Each region is named in the other one's language, and neither name is ever explained.*** **The pick is not 0.6's to make — T-48.**
- ***`OUTLIER` and `PROOF` were the two obvious first choices and both are already species***, which is why there are two proposals rather than four.

---

## v11.175 — 2026-09-11

### 2.6 — the clause was the fault, not the name. Both type renames declined

- ***A 0 / 16 is not evidence about a word. It is evidence about a sentence.*** **The two types that fail
  the one-clause test are the only two whose clause describes *what the thing is* rather than *what it
  does to other things*** — *and the chart contains nothing but relations.* **A clause that says what a
  type IS cannot predict one of them.**
- **Which is why the reading this section had been carrying was backwards.** *"The failures are the two
  whose renames are the most abstract"* is **wrong**: `CONTEXT` is more abstract than `LEGACY` by any
  measure and scores 11 / 11. ***The failures are the two most concrete names in the set.***
- ***Re-clauses, same words, both pass.*** **`LEGACY` — *old material that everything else has had time
  to work on* — 0 / 16 → 12 / 16**, no contradictions, *and `← FLOW ×2` (the relation Slate is built on)
  stops being opaque*. **`VECTOR` — *a direction that never touches the ground* — 1 / 13 → 10 / 13**,
  and ***the one relation the old clause contradicted, `← STRATUM ×0`, is now its best prediction.***
- **So `LEGACY` → `RUST` and `VECTOR` → `FLOAT` are declined** — *8.7's two best proposals, closed with
  reasons rather than left open.* **`FLOAT`'s entire argument was the STRATUM immunity and a sentence
  recovers it for nothing.** *And the design-side cost was measured for the first time:* **4.32's
  museum rests on one sentence — *"a legacy mind is precisely one that still runs the faults it shipped
  with"* — and a rust mind is not a thing**; `VECTOR` is half a deliberate pair with the item
  `EMBEDDING`; **31 and 39 occurrences in the ROM, plus a gym, a badge and the help pane.**
- ***2.6 calls itself "an instrument, not a verdict" in its own opening.*** **The instrument was right
  every time it ran. What a verdict would have cost here was a room.**

---

## v11.174 — 2026-09-11

### 2.6 re-scored at seventeen types — and CONTEXT went up

- ***The open question assumed OPAQUE would break CONTEXT's 8/8. It does the opposite.*** **`→ OPAQUE
  ×0` is the cleanest single prediction the clause makes anywhere in the chart:** *you cannot reframe
  what you cannot read.* **`← OPAQUE ×2` is the same sentence backwards.** ***CONTEXT is 11 / 11.***
- ***And the real gap was somewhere else entirely.*** **`HARDENED` is in 21 relations — more than any
  other type in the game — and had never been scored at all.** *`OPAQUE` (10) had not either.* **Both
  pass**: HARDENED at roughly 17/21, *because eleven of its relations are resistances and one clause
  predicts all eleven at once*; OPAQUE at roughly 6/10, *with `← LOGIC ×2` being 8.7's own triangle —
  rules open black boxes.*
- **The original run walked 83 relations. The ROM has 111**, read out of `gTypeEffectiveness` rather
  than recounted by hand — ***so it was missing 28, a third of the chart***, and every type gained at
  least one relation.
- ***One contradiction recorded rather than argued away:*** **`HARDENED → SIGNAL ×0.5`.** *Metal
  conducts.* **A clause about resisting predicts the opposite of a conductor doing less**, and it is the
  only mark in the re-score that goes the wrong way.
- **And the two failures failed harder.** *`LEGACY` is 0 / 16 now, not 0 / 14; `VECTOR` is 1 / 13.* **Both
  gained a relation and neither gained a prediction** — ***which is what a naming problem looks like when
  the sample grows.*** *That strengthens the case for `RUST` and `FLOAT` and does not decide it: those
  are type renames, a gym and a museum and a badge each, and they stay their own decision.*

---

## v11.173 — 2026-09-11

### T-11 — the unreachable routines stopped being unreachable

- ***Nothing about the routines changed.*** **T-45 named 52 island daemons, and naming a daemon is what
  brings its learnset into scope** — *so 50 still-vanilla routines were suddenly on the list of something
  a player can encounter, and 2.10's own rule applied to them by its own terms.* **A ticket that had sat
  in Blocked since September was released by a different ticket's side effect.**
- **Forty renamed. 309 of 356 are ours**, up from 269.
- ***Three groups got a shape rather than a word each***, which is the part worth keeping:
  - **the KICK family is LOGIC, and LOGIC's register is argument** — `JUMP KICK` → **`LEAP`**,
    `HI JUMP KICK` → **`GREAT LEAP`**, `ROLLING KICK` → **`LOOP BACK`**, `TRIPLE KICK` →
    ***`CHAIN RULE`***, *three linked steps each resting on the last.*
  - **`STOCKPILE`, `SWALLOW` and `SPIT UP` are one mechanism, so they are one metaphor:**
    ***`ENQUEUE` · `DEQUEUE` · `EVICT ALL`.*** *You fill it, you drain it, or you throw the whole thing
    away.*
  - **STRATUM is 2.6's physical layer everything else runs on**, so its two bone routines are memory
    faults: **`HARD FAULT`** and **`PAGE FAULT`**.
- ***Nine proposals were refused before anything was written*** — `SYLLOGISM`, `CAVITATE`, `EVICT`,
  `SPINLOCK` and five more were already taken.
- ***And `SNAPSHOT` got past that check and was caught by `check_lexicon` afterwards***, **because the
  collision check I wrote by hand read moves, species, abilities and classes — and not ITEMS.** *The
  same surface that 4.26's original check missed, for the same reason, four weeks later.* **It is
  `IMPRINT` now.**
- **Ten routines are still vanilla on a reachable list and every one is already ruled:** *seven of
  2.10's thirteen deliberate keeps, plus `LICK` which carries SLURP's ruling and `PRESENT` which carries
  REPAY's.* **`SUBSTITUTE` was the only one never written down and is now the fourteenth keep.**

---

## v11.172 — 2026-09-11

### T-46 — all four coherence flags report none, and three of them are rulings

- ***23 daemons, not 32.*** **The ticket counted flag LINES**, and `SILENT TYPE` and `NO STAB` name the
  same nine creatures twice.
- ***T-36's central finding held a second time:*** **the dominant fault is a SECOND TYPE WHOSE
  VOCABULARY NEVER APPEARS.** *Five daemons had a SWARM half that never showed up; six had a VECTOR or
  STRATUM half that never did.* **So most of this was restoration rather than invention, exactly as it
  was in September's pass** — 18 substitutions, one routine out and one in, so the count and the pacing
  are untouched.
- **Twelve more for `MIXED SIGNAL` and `LATE TYPE`, mostly two routines trading places:** *DREAD
  startles at 1 instead of 11, STARTLE's first on-type moves from 29 to 15, PERIPHERY's from 34 to 17.*
- ***`PROTEUS` needed the same fix twice.*** **Vanilla splits that learnset on `#if defined(FIRERED)` /
  `#elif defined(LEAFGREEN)`** — the Attack forme and the Defense forme — *so the first substitution
  fixed one edition and the tool went on reporting the other.*
- ***And three are not fixed, deliberately.*** **`SYMBOL`, `REPAY` and `PREMISE` know exactly one
  routine each, and in all three the single routine IS the creature:** *`PRIOR`'s type is decided by the
  individual carrying it; `PRESENT` helps or harms at random; and `WRITE` is all a premise knows before
  it becomes three different arguments.* **Each has a ruling in the tool now, so the next reader meets a
  decision rather than a gap.**
- **Off-type overall 42 per cent against 2.7a's 45 per cent baseline.**

---

## v11.171 — 2026-09-11

### T-45 — fifty-two island daemons, and PROTEUS put back

- ***The ticket said thirty and the answer is fifty-two***, and the difference is the interesting part.
  **33 species have wild encounters.** *Then the evolution check found sixteen more, and a second pass
  three after that* — **because a base named with its evolution left vanilla is T-39's exact bug.**
  *So the lines are named whole:* `RUMINATE` → `BROODING` → `GRIEVANCE`, `WHIM` → `CAPRICE` →
  `ABANDON`, `ATTACHMENT` → `CLINGING`. ***It also caught `SUBSTRATE` → `PORYGON2`, which predates
  today entirely.***
- **The register is 8.2b's new fourth row, and the map earned it:** *all 33 seeds are island-only, zero
  on the mainland.* **Kanto's creatures are machinery; these are mind** — `WHIM`, `DREAD`, `OMEN`,
  `RECALL`, `STARTLE`, `SYMBOL`, `APATHY`, `ILLUSION`, `HOARDING`, `RESENTMENT`, `BLINDSPOT`.
- **98 Index entries across both editions**, in the voice the rest keep. *`TYRANITAR`'s needed its own
  pass — vanilla splits that entry on `#if REVISION` and the pattern could not see it.*
- ***`HERACROSS` is `DRIVE`, which makes the Six Island measuring house better than it was:*** **a woman
  who measures DRIVES in inches, which is exactly what you do with drives.**

### PROTEUS — the puzzle is timed, not removed

- ***T-29 hid Deoxys outright and that was wrong.*** **In vanilla the island needs the AURORA TICKET, an
  event item never distributed — so it was unobtainable on any ordinary cartridge, and OUR change is
  what made the island reachable at all.**
- **So it is timed.** *While 4.34's scene is unfinished the island is bare and she is the only thing on
  it; once she has gone home, the island has its puzzle back.* ***The place where a woman was left, and
  afterwards something else is standing on it.***
- *One engine detail that made the first gate a no-op:* **vanilla's own `TryShowDeoxysPuzzle` CLEARS the
  meteorite's hide flag**, so ours has to run after it.
- **`DEOXYS` → `PROTEUS`**, in 8.2b's myth register: *the god who changes shape to avoid answering and
  tells the truth only to whoever holds on.* **Four formes, one myth, no gloss.**

### And naming them is what made the next job visible

- ***`gbacoherence` defines "ours" by whether a name was renamed***, so fifty-two daemons walked into
  its scope at once and **32 trip `SILENT TYPE` or `NO STAB`** — *vanilla Johto learnsets nobody has
  curated.* **T-46.** *Off-type overall is 43 per cent against 2.7a's 45 per cent baseline even so,
  which makes it coherence rather than coverage.*

---

## v11.170 — 2026-09-11

### The machine counts in binary, and nobody explains it

- ***Renaming the islands to `001`–`111` was considered and refused.*** **The numbers are not only on
  the islands** — *`SEVII ISLE 22` would be `10110` and the scheme breaks on its own family* — **and a
  signpost reading `101 ISLAND` announces the machinery in the half of the game where it is meant to be
  quietest.** *Plain numbers say nobody bothered; binary says a system did this deliberately, which is
  the wrong claim for Act 2.*
- ***So a MACHINE says it instead.*** **Celio's Network Machine readout now ends `NODE 001. RANGE 001 TO
  111.`** — *and the player is standing on ONE ISLAND while they read it*, **which is the whole of the
  connection.** *The range says there are seven without saying seven.*
- **Same device 4.7 already uses for `S.T.A.R.R.` versus `STARR`:** *the institution spells it out and
  everyone else says the word.* **Here the machine addresses and everyone else points.**

### 8.2b's bound moved — 30 names, in a register the map earned

- ***Two of our own rules had quietly come into contradiction.*** **8.2b said "name nothing there";
  2.10 says "name what the player can meet in this game."** *245 species still carry vanilla names, and
  **30 of them have wild encounters*** — a player meets `HERACROSS`, `SKARMORY`, `LARVITAR`, `UNOWN`
  and twenty-six others by name, in ordinary play.
- **T-39 had already broken that tie once on principle**, naming fourteen cross-gen relatives. ***This
  carries the same principle to its edge: meetable gets a name, data-only does not.*** *30, not 69, and
  the remaining ~215 stay exactly where 8.2b put them.*
- ***And the register is the finding rather than the ruling.*** **All 30 are ISLAND-ONLY — measured,
  with zero appearing on the mainland** — *so they are not an appendix to Kanto's bestiary.* **They are
  Act 2's, and Act 2 is the rise of perspective thinking.** ***Kanto's creatures are named for
  machinery; the islands' are named for mind.*** *Nobody says this, and the map makes it true.*
- **T-45 opened.**

---

## v11.169 — 2026-09-11

### T-38 — the story documents, split into the half a machine can judge

- ***Two documents with no build behind them, so no diff could ever say they had drifted.*** **The
  ticket asked for staleness to be VISIBLE. It is now partly CHECKABLE, which is better, and the part
  that cannot be is reported rather than failed.**
- **`check_lexicon` refuses a name in either document that the game no longer uses.** *It caught three
  on its first run* — **`KINDLE ROAD`, `TREASURE BEACH` and `BOND BRIDGE`**, *a single day after the
  islands were renamed, in the very paragraph that explains the naming rule.*
- ***And `BOND BRIDGE` was missed by the first scan, because the paragraph wraps it across a line.***
  **Prose is flattened before matching now** — *the fourth time today that one seam has hidden
  something, after `ROCK SMASH`, `EXP. SHARE` and "too scared to move".*
- **The other half is a `Reconciled against the bible at vX` line in each document, and it is REPORTED,
  NOT FAILED.** *A story document legitimately trails the bible by a few versions, and failing a build
  for that is the crying-wolf failure this project has already had twice today.* ***The number prints
  every run whether it is zero or forty***, which is the whole of what the ticket asked for.

---

## v11.168 — 2026-09-11

### T-33 — the stone already had a name, and five other items did not

- ***Proving the ticket first: `MOON STONE` is `REFLECTION`, and has been.*** **So is the whole set** —
  `EXPOSURE` · `AXIOM` · `EMBEDDING` · `AFFECT` · `REWARD`, *the six things a mind is built from* — **and
  4.30's room already reads "A REFLECTION", which was the single worry the ticket carried.**
- ***What was real is the class of bug the ticket implied.*** **Five lines still offered the player a
  `POKé DOLL` and an `EXP. SHARE`** — the `DECOY` and the `WEIGHT SHARE`. *The fifth spanned a line
  break, which is the seam that hid `ROCK SMASH` for weeks.*
- **The stale-name check covered places, moves and species and not ITEMS.** *Items live in JSON rather
  than a header and needed their own reader* — ***which is exactly why they were skipped, and exactly
  why nothing noticed.***
- ***And the filter had a bug that hid the one name that mattered.*** **It kept only names where
  `o.isupper()`, and `"POKé DOLL".isupper()` is `False`, because `é` is not an uppercase character.**
  *So on the run that added items, the single item name with an accent in it was still invisible.* **The
  test is now "contains no lowercase ASCII", which is what was meant all along.** *Verified by putting
  `POKé DOLL` back and watching it fail.*

---

## v11.167 — 2026-09-11

### 2.10a — `KILL` and `WEED` decided, and the test caught a third word

- ***The ticket asked for a decision on two words. Both stay*** — **and the check that settled the first
  one turned up a third that nobody had decided anything about.**
- ***`KILL` is not a tonal break, and the evidence is that the lexicon already held the whole event.***
  **`KILL` is the routine (`GUILLOTINE`), `SIGKILL` is a daemon (`SCIZOR`), and `DETACH` is what vanilla
  calls fainting.** *You kill a process and it detaches.* **Two halves of one event, each named
  correctly — with the middle term sitting in the bestiary the whole time and nobody putting the three
  together.**
- ***Its three siblings agree, and a SET is testable where one word is not.*** `GUILLOTINE` → **`KILL`**,
  `SHEER COLD` → **`TERMINATE`**, `HORN DRILL` → **`WIPE`** — *and `FISSURE` was still `FISSURE`.*
  **A vanilla geological word among three process words, learnable at level 41, when 2.10's rule is to
  name every routine the player can meet.**
- **`FISSURE` → `SEGFAULT`.** ***A segmentation fault is a fatal fault in the layer everything else runs
  on, and 2.6's STRATUM is "the physical layer everything else runs on"*** — *so it is now the only one
  of the four whose name says which layer it breaks.*
- **`WEED` is settled by the line it is in:** `WEED` → `BLIGHT` → `BADSEED` → `GOLDSET`. *The other
  reading exists in isolation and does not survive three evolutions of agriculture.*
- ***The general form is worth more than either ruling.*** **A word with two readings is disambiguated
  by its neighbours, so the test is never the word alone — it is the word among the four things next to
  it.** *That is how `KILL` was cleared and `FISSURE` caught, in the same look.*

---

## v11.166 — 2026-09-11

### T-40 — thirty Index entries, and two wrong counts on the way to them

- ***The ticket said ten. The number is thirty*** — **25 in FIRERED, 29 in LEAFGREEN.** *It had counted
  only T-39's fourteen, which were the ones anybody had looked at.*
- ***And the first measurement said ten as well, and was wrong for a better reason.*** **Comparing our
  entries to upstream byte-for-byte reports almost everything as rewritten, because the vocabulary sweep
  turned `POKéMON` into `DAEMON` inside every single one.** *The comparison has to apply our own
  vocabulary to vanilla and diff against that.* **`PULSAR` — the daemon that raised this ticket, visibly
  still describing "a geometric body the locals suspect is an alien creature" — did not appear in my own
  first list.** ***That absence is what exposed the method, and it is the second time today a check
  passed by not looking properly.***
- **Thirty entries written to both editions**, in the voice the authored ones already keep: *short,
  present tense, a process rather than a creature, and the last line lands.*
  - **`GUARDIAN`** — *It stays at the door. Nothing has come. It has been right about that for years, and
    will be wrong once.*
  - **`GOLDSET`** — *Every answer in it was checked by hand, once, a long time ago. Nobody has checked
    the hands.*
  - **`STAMPEDE`** — *One of them moves and the rest resolve to move. Nothing decided this.*
  - **`FUSE`** — *It fails on purpose, and first, so that the rest does not. Its whole working life is
    one moment.*
- **Same text in both editions**, *which holds the divergence reduction the ticket measured rather than
  spending it* — 8.4's question of how many entries should disagree stays open and unspent.
- **`check_lexicon` now refuses a renamed daemon whose Index entry is still Kanto's** — ***applying our
  vocabulary before the diff, because the naive version is the mistake this very ticket made first.***
  *Verified by restoring PULSAR's Kanto entry and watching it fail.*

---

## v11.165 — 2026-09-11

### 2.7a reversed the same day — `LABEL`, `CLUSTER`, and EXEGGCUTE moves

- ***The rule promoted this morning is withdrawn, and the git log is what killed it.*** **`LABL` and
  `CLUSTR` landed 2026-08-31 in the Game Boy build; `CLUSTER` landed 2026-09-10 in the Kanto sweep and
  had never existed there at all.** *So `CLUSTR` was never avoiding a collision —* ***EXEGGCUTE walked
  into one that was ten days old, and the newcomer is the one that moved.***
- **`LABL` → `LABEL`, `CLUSTR` → `CLUSTER`, and EXEGGCUTE `CLUSTER` → `BOOTSTRAP`** — *which sharpens
  that line's own joke rather than spending it:* ***bootstrap aggregating is literally how an `ENSEMBLE`
  is built***, and a bootstrap is a thing that starts itself, which is an egg.
- ***8.2b's register was the argument all along.*** **The technical surface is `HEAP`, `STACK`, `FORK`,
  `THREAD`, `PACKET` — every one the undisguised word** — *so `LABL` was the odd one out against our own
  rule, not merely against a dictionary.* **A game teaching these ideas should spend its first three
  names on the terms themselves.**
- **And the paradigm was never carried by the spelling.** *`LABEL` → `RUBRIC` → `CANON` is one
  annotation, then a scoring scheme, then the authoritative body; `CLUSTER` → `LOCUS` → `MANIFOLD` is a
  group of points, then a defined set, then a surface.* ***The progressions were doing the whole job and
  the missing letter was decoration on top of them.***

### The check that could not see it, and the three narrowings that failed

- ***Exact-duplicate testing passes `CLUSTR` beside `CLUSTER` because they are different strings.***
  **On a party screen they are one word with a letter knocked out.**
- **The narrowing took four attempts and the three failures are the useful record:** *edit distance 1
  reports 23 pairs and all are fine (`LOCK`/`LICK`, `LATIAS`/`LATIOS`); stripping vowels **equates
  `SCAN` with `SUICUNE`**; inserting any character still reports 13 (`MUTE`/`MUTED`, `LOCK`/`BLOCK`).*
- ***Inserting a VOWEL is the misspelling case and reports nothing at all now.*** **Verified by
  restoring all three old names and watching it fail.**

---

## v11.164 — 2026-09-11

### T-34 — 2.7a, and the missing letter promoted to a rule

- ***The ticket said the starter names were placeholders. Seven of the nine were load-bearing.***
  **2.7a curated all three lines' learnsets to the learning paradigm each name carries**, the type
  table at 2.7 is keyed to them, *`LABL` is 2.8's own worked example for the punctuation rule*, and
  there are 24 references outside the name table. **Renaming them is 2.8's trap — the pass that renames
  what already lands.**
- ***But two of them really did look unfinished, and the test proved it.*** **Checked against a
  dictionary rather than by eye: `LABL` and `CLUSTR` are the only two names in 151 that are not whole
  words.** *Every other base form is — CRAWLER, PACKET, HEAP, WISP, SNARE, STUB. The only near-misses
  are `S.T.A.R.R.`, an acronym, and `TARPIT`, a real compound.*
- ***And no engine ever forced it.*** **The Game Boy's `NAME_LENGTH` is 11 and the GBA's is 10.**
  *`LABEL` is five letters; `CLUSTER` is seven.* **Both fitted on both machines, so the compression was
  always a choice** — which is what makes it promotable instead of a workaround being rationalised.
- **The rule is NOT "baby forms have short names".** *That would be a claim about age and it is false —
  every other stage-1 daemon has a whole name.* ***It is a claim about how the thing learns:*** **the
  two paradigms that learn FROM A CORPUS begin with a letter missing; the one that learns BY DOING is
  whole from the first day.** *Which is why `ROVERCUB` is exempt without special pleading, and 8.2b pays
  for the exemption twice since the ROVER family is the project's own register.*
- **The craft reason came first and is the plainer one:** ***the whole word is a noun and the compressed
  word is a name.*** *`LABEL` and `CLUSTER` read as two things you were handed; `LABL` and `CLUSTR` read
  as two creatures.*
- ***And for the supervised line it is sharper than a device.*** **A label is the exact thing supervised
  learning has and unsupervised learning has not** — *so an incomplete `LABEL`, handed over as the
  supervised starter, is the paradigm spelled into the name.* **Nobody ever says so.**

---

## v11.163 — 2026-09-11

### T-26 — tier 3b was a read, not a rewrite

- ***Eighteen blocks of roughly seven hundred and fifty, across all seven islands.*** **8.2a's rule
  held exactly as written** — *checkable on a single line, without thinking about the thesis* — **and
  its estimate was wrong by an order of magnitude.**
- ***The shape of the eighteen is the finding, not the number.*** **Eight are island SIGNS, three are
  public NOTICES, four are SHOPKEEPERS, and three are the REVIEW BOARD's own leader** carrying
  mainland authority onto the island she was born on. ***Not one is an ordinary islander.***
- **Because vanilla already wrote its Sevii NPCs as people who happen to be somewhere**, which is what
  8.2a asks for and what it never checked. ***The tone rule did not need applying to the islands. It
  needed applying to the institutions standing on them*** — a population you can search for, which is
  why the last four islands took an afternoon between them.
- ***Every remaining island sign was doing two things at once.*** *It delivered a verdict* — `Where
  Time Goes`, `Island of Family Bonding`, `Island of Infinity` — **and it asserted a SECOND VANILLA
  NAME for an island the map calls a number**: *Chrono, Boon, Kin, Quest, Knot.* **8.2a's grace note is
  that nobody named these islands, and the signs had been naming them twice the whole time.**
- **The notices were the other habit.** *"Be friendly and share BERRIES with others and DAEMON"* is now
  **"BERRIES grow here. Other things eat them"**; *"DANGER! FAST CURRENT! Fishing and surfing
  prohibited!"* is now **"The current runs hard here. It has carried people out"** — ***which warns
  harder, and does it without an ordinance.***
- ***One thing deliberately left.*** **The house on SIX ISLAND where a woman measures HERACROSS and
  keeps a chart, next door to a man who knows his height to one decimal because a neighbour measured
  him.** *8.2a says the islands are where nobody is measuring YOU, and those two rooms are that stated
  by contrast.* **Rewriting them would delete the joke and the argument in one pass.**

### `MT. JITTER` — a mountain in neither column

- ***Five signposts named a mountain the game has never had.*** **The map says `MT. SMOULDER`; every
  line of dialogue said `MT. JITTER`.** *It got in when the move rename EMBER → JITTER reached a PLACE
  months ago, and then T-23 named that mapsec something else entirely.*
- ***And that is why nothing caught it.*** **Every check here compares two columns — is dialogue still
  saying the VANILLA name — and `MT. JITTER` is neither vanilla nor ours.** *A third state, invisible
  to all of them, sitting on a signpost for weeks.*
- **`check_lexicon` gained the narrow version:** *a place-shaped phrase no map bears, **built out of
  one of our own renamed move or species names**.* ***The broad version — is every place-shaped phrase
  a real mapsec — reports seventy things and nearly all are fine***, `CYCLING ROAD` and `PROOF HALL`
  and eight kinds of `DAEMON GYM`. **The narrow one reports the failure mode and nothing else.**
- **It found a second on its first run, pointing the other way:** *dialogue says `TAPPOINT'S CAVE` and
  the mapsec still said `DIGLETT'S CAVE`* — **months after DIGLETT stopped being a daemon.** ***The map
  was the stale one.***

---

## v11.162 — 2026-09-11

### T-44 and T-35 — the check cried wolf twice and was blind in three places

- ***The ticket was two false positives and both were the same kind of mistake:*** **a rule that knew
  one shape of a thing.** `PRIORITY/Paralyze Heal` is **the glossary working** — the agent naming ours
  against vanilla, inline — and the exemption only knew the table's *own row* shape. *`backtracking
  confusion` is English*, and the innocent-list named the adjectives one at a time, so it was always a
  run behind the agent's prose.
- ***The interesting half came from testing the checker against sentences it SHOULD catch, rather than
  reading it.*** **Three holes it had been silent about:**
  - **The eleven town patterns were UPPER-ONLY.** *"head back to Pewter" in the agent's own notes was
    invisible to every run there has ever been.* **Widening them caught a live leak in the first
    second.**
  - ***Species were not checked at all.*** **A hand-written list cannot hold 151 names, so nobody wrote
    one** — and the prompt was telling the agent to bind **Mewtwo** in **Cerulean Cave**, to expect
    **Zubat** *"the cave classic"*, and that **Gyarados** is Water/Flying.
  - ***Abilities were the same hole from both sides.*** **`port_gamedata.py` was missing `ABILITY_NAME`
    from its table list**, so the bridge reported `TORRENT` at a daemon the ROM calls `SPILLOVER` —
    ***77 of 78 stale.*** **The tool and the check were blind in the same place, which is exactly why
    neither could catch the other.**
- **33 occurrences of 24 names swept out of `game.txt`, from the build rather than by hand**, so the
  glossary rows that name the vanilla word *on purpose* are untouched.
- ***And the design question the ticket actually asked — should the LIVE prompt be checked — is
  answered by what happened next.*** **`mappings.json` went clean and the live prompt went on saying
  TORRENT**, because it is *a snapshot written before the fix*. **So it is still scanned, and a hit
  whose word no longer exists in anything we author is reported as history rather than counted as a
  fault.** *Reporting history as a fault is the same mistake the archived prompts caused, one directory
  along.*
- **T-35 closes with it, and not on its own terms.** ***Its premise was that the tables go stale and
  want re-running; the finding was that one table was never in the tool***, so re-running it faithfully
  would never once have fixed abilities.
- **Eight regression cases, four that must fire and four that must not.**

---

## v11.161 — 2026-09-11

### 2.7f — the fourteen daemons no check could see

- ***Found by reading COLDREAD's line for T-36***, not by running anything: **SMOOCHUM is Jynx's
  pre-evolution, it is in the Index, it evolves into a daemon we named — and it was still called
  SMOOCHUM.** *CROBAT, CLEFFA, POLITOED and SLOWKING had already been done, so it was not a scope
  boundary either.* **Fourteen, not the thirteen the ticket listed — `HITMONTOP` was missing from
  both.**
- ***The reason none of them were visible is worth more than the names.*** **`gbacoherence` and
  `port_vocab` both define "ours" by DIFFING against upstream**, so *a daemon we forgot to rename
  is identical to upstream and invisible to every tool that decides what to look at by what we
  already changed.* **Same shape as `check_lexicon` passing on an empty README.**

### Each named from its own line

- **The sleep ladder was missing its lightest state**: `STANDBY`, below SUSPEND, below HIBERNATE.
- **The argument line branches three ways and only two branches had names**: `PREMISE` is what an
  argument starts from, and `CIRCULAR` completes the triad — ***the axiom, the rebuttal, and the
  one that goes nowhere.***
- ***`GOLDSET` is the clean twin of `BADSEED`*** off the same BLIGHT — **one was fed poison and one
  was fed ground truth, and the types already said so**: BADSEED is GROWTH/**CORRUPT**, this is
  GROWTH alone.
- **`TURBULENCE` is what a flow becomes that nobody designed** — the canonical example of emergence
  in a fluid, on the daemon that ***gains EMERGENT at exactly that stage.***
- **The four MUSAI keep their shape**: CARE · SEEK · CODE · **LENS** · **MASK** — *four letters
  each, and every one is its eeveelution's type stated as a noun.*
- `STATIC` · `TELL` · `CRANK` · `CINDER` · `HARDLINE` · `HEARTBEAT`, and **`SIGKILL`**, which is
  *deliberately adjacent to T-43's `KILL` question and should be decided with it.*

### Measured, not assumed

- **`TURBULENCE` is exactly `POKEMON_NAME_LENGTH`** — fine, vanilla ships `FARFETCH'D` at ten.
- **Trainer Tower nicknames follow**, because vanilla sets the nickname equal to the species name
  and those daemons would otherwise announce their Kanto names in battle.
- **All four ROMs build and `gbastr` confirms all fourteen through the charmap**, which is the only
  evidence that counts here.
- ***A thing suspected and cleared***: the two editions are **not** drifting apart. Our FR and LG
  Index texts differ for **191** species where vanilla's differ for **252** — *the port reduced
  divergence rather than creating it.* **T-40 is about authorship, not consistency.**
- **T-39 closed** (`e9dcc84c4`). *Ten of the fourteen still carry vanilla Kanto Index text, which
  is T-40 and is now considerably more visible — the honest cost of doing the cheap half first.*

---

## v11.160 — 2026-09-11

### 2.7e — a withdrawn word came back twice, and one character is why

- ***`TAINT` was refused as a MARK name in 5.2*** for a well-known vulgar reading — *"a second
  meaning the design did not choose is not a second meaning; it is a leak"* — **and it was still
  the name of `MOVE_POISON_STING`**, and still the punchline of a Viridian City line:
  **"Mind the TAINT."** *Second town of the game.*
- **The ruling was made for one surface and swept to none of the others**, so the fix is a check:
  **`VETOED` in `check_lexicon`** fails on any withdrawn word in anything a player can read, and
  *says what to write instead rather than only what not to.*
- **`TAMPER` takes the routine** — 2.6 reads CORRUPT as *"data that has been **tampered** with"*,
  so it is the type's own clause as a verb, which is `DESCEND`'s justification from 2.7b.
  ***`SKEW` could not take it: `SKEW` is MARK 5.***

### The root cause is one character

- **The check found `MANIAC` immediately** — refused by craft rule 3 in the same breath as TAINT,
  still in **six** player-visible lines.
- ***`port_vocab` filtered its learned renames with `k.isupper()`, and `é` is a LOWERCASE cased
  character.*** `"POKéMANIAC".isupper()` is `False`. So is `"POKé DOLL"`. **The filter was
  silently dropping every vanilla name containing the accent — exactly the set the vocabulary
  pass exists to remove.**
- **`POKéDEX` is hardcoded in `VOCAB` by hand**, which is somebody hitting the symptom and never
  finding this. *The filter now says what it meant: no lowercase letters.*
- Same family as the escape trap that has hidden substitutions in four tools: **a rule about
  characters written in terms of a function that means something slightly different.**

### And the article was never agreed

- Fixing the filter renamed five `POKéMANIAC`s automatically **and produced "a ARCHIVIST" three
  times.** Reading those lines found **"was an HUNCH" two lines below**, from an earlier pass —
  ***so it was never one bad run, it was a missing rule every rename since could trip.***
- **Sound, not spelling.** A/E/I/O take *an*; **U is "yoo" and H is aspirated**, the two a letter
  rule gets wrong. ***Guarded to words the tool introduced***, because an acronym read letter by
  letter takes *an* before H and M — **"an HM01" is correct English.**
- **Seventeen found, nearly all pre-existing**: *a AFFECT · an MUSAI · a INDEX ×3 · an SURCHARGE ·
  a ANOMALY · a ECHO ×2 · an QUERY · an GREP ×2 · an BACKBONE · A ANOMALY doll.*

### Three left for a human, which is the division

- **No rename could reach them** — free prose, not the class name. *The Two Island tutor's joke is
  an ECHO* — "MOVE MANIAC", then "also a mushroom maniac" — **so the replacement repeats too, or
  it stops being a joke.** All three measured against the 196px box; the longest is 193.
- **All four ROMs build**, `port_vocab` reports nothing on a second run, and the harness mappings
  were re-ported inside the rename rather than after it (T-35).
- **T-42 closed** (`b8e509ed6`). **T-43** records `WEED` and `KILL` as decisions rather than
  oversights; **T-44** the harness's two live-prompt hits.

### And the ticket check could not see a closed ticket

- ***`check_tickets` exists to enforce "a finished ticket is struck through, never deleted" — and
  its pattern could not match a struck-through row.*** It missed **T-41 silently on the day it was
  closed**, and only spoke up once T-43 existed.
- **A gap at the TOP of the range is invisible to a check that derives its range from `max()`.**
  *The check was not wrong about the rule; it was blind to the approved way of keeping it* — which
  is the third check this week that passed by not looking.

---

## v11.159 — 2026-09-11

### 2.7d — the flag was arguing with 2.8, and 2.8 wins

- ***Twenty-two of `THIN OPENING`'s forty-one hits were daemons that open with `WRITE`, `FLIP`
  or `PUSH`*** — TACKLE, SCRATCH and POUND — **and 2.8 settled those deliberately**: *"`WRITE`
  is the plainest operation there is and every daemon can do it."*
- **A check that fires on a thing the design decided is not measuring the design, it is arguing
  with it.** *Same shape as 2.7b's baseline finding, and found the same way — by reading the
  output instead of trusting it.*
- ***CONTENT is excluded by RULING, not by exception.*** **An exception list that grows to
  twenty-two entries is a tool nobody reads**, and 2.8 already gives the reason in one clause:
  *CONTENT is the type that hands you no verb.* **Opening with it says nothing false. Opening
  with somebody else's type does.**

### Two flags replace one, and catch four it was missing

- **`MIXED SIGNAL`** — *before level 10 it does something typed, it is the wrong type, and it
  never does its own.* **Ten.** The NIDORAN male line **opened with a flying routine on a
  creature made of poison** while its sister line opened with the neutral primitive; the ZUBAT
  line spent its whole early game as two types it does not have; **INDEXER's only typed routine
  before 28 was `MISREAD`, and it had it twice.**
- **`LATE TYPE`** — *first on-type damaging routine after level 25.* **Thirteen, and some are
  worse than the silent ones were**: HANDLER's first FLOW attack was at **58**, PARTITION's
  first STRATUM attack at **52 for fifteen power**, and ***the RHYHORN line did not touch the
  ground until the level cap.***
- Two corrections the old flag needed either way: it fired **even when an on-type routine sat in
  the same window** (*coverage is not a fault — 2.7b*), and it **counted damaging routines only**,
  so `DAMPEN` at level 1 on a FLOW daemon read as silence.

### The method, and the one exemption

- ***`PROBE` was not deleted when the NIDORAN line lost it. It went to ECHO*** — the daemon that
  navigates by sending something out to find what is there, carrying **no VECTOR routine at all
  before level 21.** ***The vocabulary was already right; it was on the wrong creature.***
- **SLURP is exempted rather than fixed.** *`LICK` is the daemon's NAME as a verb*, and vanilla
  types that routine LATENT on a creature that is not. **Swapping it for a CONTENT primitive
  would fix the report and delete the creature** — and 2.8's counter-test, which exists to stop
  CONTENT annexing what other types need, **cuts that way here: the routine IS the thing itself.**
- **Eighteen substitutions, nineteen daemons, all four ROMs build.** *Off-type overall 42% → 41%
  against the 45% baseline.* **T-41 closed** (`7f2df046d`).

---

## v11.158 — 2026-09-11

### 2.7c — T-36's structural half is closed

- ***SILENT TYPE reports none. NO STAB reports none.*** **Off-type overall moved 44% → 42%**
  against 2.7a's 45% baseline — *the right direction, and small enough to say the pass did not
  overshoot into making every daemon a monotype.* **All four ROMs build** (`38d65ba08`).

### Eight of the thirteen were one fault wearing different names

- **A line carries both its types and the routines for both, and then the LAST evolution drops
  the second type's entire vocabulary.** *INJECTOR knew no CORRUPT routine while **SCRAPER, the
  larva it grows out of, knows TAINT at level 1**. COLDREAD lost MISREAD and CONSTRUE that
  SMOOCHUM has. TARPIT lost ETCH. BADSEED lost ADULTERATE. **ENSEMBLE — the most GROWTH-shaped
  daemon in the bestiary — lost BATCH, SEED, SATURATE and STARVE in one step** and came out
  knowing no GROWTH routine at all.*
- ***4.26's PORYGON2 rule running backwards***, which means **most of this pass was RESTORATION
  rather than invention** — the routine each daemon needed was already in its own line, one
  stage down, under the name we had already chosen for it.
- **Where that was true it was taken, even when a better joke was available.** *COLDREAD states
  what you are about to say slightly before you say it, and `SCHEDULE` is the one routine that
  resolves a turn later than it was invoked — and it still lost to restoring what the line
  already had.* ***The cheaper claim is the truer one.***

### The other five, and the one worth the whole tool

- **2.7a's ROVERBYTE case**: a second type *arrives on evolution and arrives without a verb.*
  SCHEDULER and PIPELINE take `SEDIMENT`, **which drops the target's speed, which is SCHEDULER's
  Index entry stated as a mechanic.** **ESCALATE is *vanilla's own oldest joke surviving the
  retype intact* — a Flying type that cannot fly.** ***PULSAR is the funniest***: BEACON, which
  is FLOW and only FLOW, carries two CONTEXT routines, and PULSAR, which IS CONTEXT, carried none.
- ***STARR.*** CONTEXT/EMERGENT, an Index entry that is an account of runaway recursion, and no
  EMERGENT routine. **`RUNAWAY` locks the invoker in for several turns with no way out and leaves
  it incoherent afterwards** — ***the only routine in the game whose DRAWBACK is the daemon's own
  Index entry***, and at 90 against 60 on-type, *the numbers agree with the reading for once.*

### What was left alone is the same decision, written down

- **SCHEDULER and PIPELINE keep their 120-power off-type finishers**; **ESCALATE keeps two
  EMERGENT routines** (*a thing that was doing nothing and now has every permission **is**
  emergence*); **the GASTLY line keeps its whole off-type spine** — `DEFER` + `INTERPRET` is a
  combination vanilla built on purpose and **`ORPHAN` is HAUNTPROC's Index entry as a verb.**
- *Each is argued in a comment above its learnset rather than left to be rediscovered.*

### Two gaps found by reading, not by the tool — T-39, T-40

- **The cross-gen relatives of our Kanto lines are HALF renamed.** `CROBAT`, `CLEFFA`, `POLITOED`
  and `SLOWKING` have our names; ***PICHU, IGGLYBUFF, TYROGUE, SMOOCHUM, ELEKID, MAGBY, BELLOSSOM,
  ESPEON, UMBREON, STEELIX, SCIZOR, KINGDRA and BLISSEY do not.***
- ***And the sweep cannot see any of them.*** **`gbacoherence.py` defines "ours" by DIFFING
  against upstream**, so *a daemon we forgot to rename is invisible to the check that would have
  caught it.* **A tool that decides what to look at by what we already changed cannot report what
  we failed to change.**
- **PULSAR still carries its VANILLA Index entry** — *a geometric body the locals suspect is
  alien* — on a daemon whose name is a timing signal. `port_index.py` wrote the entries we had;
  the ones we never wrote kept Kanto's, and nothing checks.

---

## v11.157 — 2026-09-11

### 2.7b — the coherence sweep read all 151, and the premise had moved

- ***Off-type overall is 44% against 2.7a's 45% baseline.*** **The bestiary is sitting exactly
  on coverage**, so *ranking on the percentage would have produced a list of nothing.*
  `tools/gbacoherence.py` **reports it and refuses to rank on it.**
- **It does not score coherence and does not try** — *whether ECHO invoking REFLECT reads right
  is a judgement and nothing in a script can make it.* It finds **the three faults that ARE
  computable**, which are the three 2.7a found by hand: ***SILENT TYPE 19 · NO STAB 4 ·
  THIN OPENING 41.***
- **ROVERBYTE came back clean**, because CARRIER is in its list now. *The tool agreeing with a
  fix made by hand a day earlier is the only validation available and it is a good one.*

### `EXEMPT`, keyed by *(daemon, fault)* rather than by daemon

- **So a creature excused for one thing still reports the other two**, and *each entry carries
  its ruling* — **a report that accumulates permanent known noise stops being read, and the day
  it stops being read is the day a real flag hides in it.** Same device as `check_lexicon`'s
  `ALLOWED`, same reason.
- ***STUB is the case that proves it.*** 4.26 calls it *"a placeholder that does nothing, until
  it does"*, and **a stub that knows no routine of its own type IS the joke.** *The tool flags
  it; a human says that.* **PENDING and BUFFER are cocoons with nothing to make on-type;
  CRAWLER is a larva with one attack that evolves at 7.**

### The first three lines fixed — `61d7d03e4`, all four ROMs build

- ***CHILLER is typed FLOW and only FLOW, and its entire list was FROZEN and CONTENT*** — Seel's
  vanilla set carried across untouched. **The type defended, it was read in the Index, and it
  never once ACTED.**
- **Two substitutions, because the two jobs sit at opposite ends of the curve.** `TRICKLE` takes
  level 1 from `COLLIDE` — *40 with the bonus is 60 against 70, which is nothing* — because
  **the first routine is what teaches a player what the daemon is.** ***`DESCEND` could not sit
  there***: only attack until 17, *and it spends a turn under water before it lands.*
- **`DESCEND` takes 37 from `FORCE`** instead, where a charge turn is affordable — **the same 90
  once the bonus applies, without the recoil** — *and it is FLOW's own clause as a verb.* **A
  seal dives.** **CRYOGEN takes both**: 4.26's PORYGON2 rule, *a line fixed at one stage is half
  a fix.*
- ***CLAMPJAW was the last NO STAB that was not a joke.*** `FANOUT` for `LATCH` at 7 — **15 and
  off-type becomes 14 × 2–5 with the bonus**, stronger on every roll, *and a mandible daemon
  that sprays its holds outward reads better than one that binds a single target and waits.*
- **NO STAB reports none. SILENT TYPE is down to thirteen**, and T-36 carries their names.

---

## v11.156 — 2026-09-11

### docs/story.md — the story in the order it happened

- ***It existed only in a conversation and had to be found by grepping a transcript.*** **The
  project has a file for what a player meets and a file for where the ideas came from, and had
  none for the story** — so the one document a person reaches for to remember what happens was
  the one place nothing was written down.
- **One page**: before the game, Act 1, Act 2, the ending. *Crystal, Ty, Scorn and S.T.A.R.R.
  in causal order, which is an order no player is ever given.* **Internal** — it carries the
  4.10 sequence and Ty's parentage.
- **A pointer table at the foot** says where each beat is actually argued, *so the page stays
  a shape and never becomes a second home for the reasoning.*
- ***And a rule at the end that the form requires:*** **no moral.** 0's shape is *a fable with
  its last line removed*, and **a synopsis is exactly where that last line tries to reattach
  itself.**

### story-readthrough.md, eleven days and one act behind

- **It had one commit, from 2026-08-30**, and the project had moved through the GBA pivot, the
  ERRATA, Scorn's crack and the whole of Act 2 since.
- **Sections 14–22 added**: the islands and the register change, the machine that needs two
  halves, PHLEGMATIC met again with nobody scoring anything, the gem under text you cannot
  read, **both men in one room with Scorn not recognising him**, the seven chambers, Doldrum
  Cave, the Owl, and she reads it.
- **Three corrections in the existing thirteen.** Slate is the `MUSEUM OF ERRATA` with `KNOWN
  FAULTS` upstairs. Callow gains the beat where **he hears the sentence he just said**. And
  Callow's gloss that Scorn *"had never met her"* was retracted in 4.4 — *he was introduced to
  her by Ty, in her own building, and it left no mark*, which is worse.
- ***And a claim that had quietly become false.*** Umbra said it was **the only place in the
  game where colour appears**. `CLAUDE.md` invariant 5 is explicit that 8.6 is **OPEN, not
  settled**, and the GBA build already ships 66 type-coloured daemons. *Corrected, with the
  invariant named, so the page cannot be read as authority for a greyscale pass.*
- **T-38**: both story files go stale silently. **Every other surface has a tool or a check;
  these two are prose, so the check cannot be a diff** — a *last reconciled against vX* line
  would at least make the staleness visible.
## v11.155 — 2026-09-10

### T-37 — a ROUTINE is invoked, an item is used, everywhere now

- ***1.6's rule reached the battle log and the menu and stopped there.*** **Now it is on the map
  dialogue, the help system, the battle prompts and the TM descriptions** — *four surfaces, 140-odd
  blocks.*
- ***Most `use` survived, and that is the rule working rather than an omission.*** **A TM is an item**,
  so *"I used TMs to teach good ROUTINES"* and *"Using it writes the ROUTINE into a daemon"* were
  already correct. **Thirteen blocks are frozen** because the word is the verb or the PC's own `MOVE`
  command.
- ***Three false positives, each caught before anything was written:*** **"I'm too scared to move!"**,
  **"mimic my every move?"** and **"you may need to just move to a new town"** — all three came out as
  ROUTINE in a dry run. *Every one is a phrase split across a line break*, which is why the guard had
  to stop being per-line and become **per-block**. **The first only surfaced because it overflowed the
  box**, so the later passes read every changed line instead of only the wide ones.
- **A pre-existing 291px line turned up in the matchup pane** — *43px past vanilla's own widest, shipped
  and never measured.* **The help pane's budget is 248px, not 196**, and that number is vanilla's
  widest line rather than a guess.
- **Two TM descriptions would not fit three lines once ROUTINE replaced move**, so they are said more
  tightly rather than wrapped to four.

### The STREAM's fifteen lesson titles

- ***Vanilla's are the same sentence in different clothes*** — *"Teach me how to battle."*, *"How do I
  register an item?"*, and eight of *"About the X MARK."* **Widest was 146px; widest now is 124px, and
  none of them is a question.**
- **Written after reading the shows rather than off the old titles.** *HOSTING's script ends "A hosted
  DAEMON is running. It is just not running here."* — **so the title is `Still running elsewhere`.**
  Beside it: `The first exchange` · `When a process stalls` · `Reading the chart` ·
  `Binding a stranger` · `What a TM costs` · `One item, one button`.
- ***The eight MARK shows stay plain — `The SLATE MARK`, and so on down.*** **A list where every row
  reaches for a phrase has no shape**, and the marks are the institutional half of it: *they are
  certificates, and a certificate does not get a turn of phrase.*

---

## v11.154 — 2026-09-10

### 1.6 — the verb reaches the log, and three surfaces that had not

- ***The menu said INVOKE and the battle log said "used."*** `sText_AttackerUsedX` read
  `{B_ATK_NAME_WITH_PREFIX} used\n{B_BUFF2}` — **the verb the player presses and the verb the
  game reports, disagreeing on the single most-read line in the game.** A routine is a
  subroutine and a subroutine is the thing you invoke; the word was already right on the
  button and had simply never been carried to the sentence the button produces.
  **`ECHO invoked REFLECT!`**
- ***THE RULE, now recorded:*** **a ROUTINE is INVOKED, an ITEM is USED.** *You use a thing
  and you invoke a procedure*, and **collapsing the two verbs would cost more than the
  inconsistency ever did** — `{B_PLAYER_NAME} used {B_LAST_ITEM}` stays, and so does every
  other item frame.
- **Measured before it changed**, because it is the line a player reads ten thousand times:
  **145px worst case** — `Remote ` plus a ten-character nickname plus `invoked` — against the
  196px box. *Fifty-one to spare, so no name can overflow it.*

### The three that were still about bodies

- **`defrosted`, three times, for a state called HUNG.** SUSPENDED's recovery already read
  *"resumed!"*, so this is its pair: **a hung process that comes back has RESPONDED**, and one
  a move brings back is **RESET** — *the word WATCHDOG's own description uses.*
- ***`cured its {B_BUFF1} problem` could not survive the rename, and had been broken since it
  happened.*** `B_BUFF1` fills from `gText_Paralysis` and its siblings, and 1.6 turned those
  into **adjectives** — so the line rendered ***"cured its throttled problem!"***. Four of six
  are adjectives and two are gerunds, so **no frame holds the word inline**; it drops out, and
  the noun is `state`, which is what 1.6 calls it.
- **Three of the six bag cures had been left behind by their own siblings.** THROTTLED and
  OVERHEATED already read *"is no longer X"*; LEAKING was still *"cured of"* and SUSPENDED and
  HUNG were still *"woke up"* and *"thawed out"*. ***They now match the battle log word for
  word*** — a player meets both lines for the same event minutes apart, and **a vocabulary
  that only holds in one of them is not a vocabulary.**
- *Ten strings, every one measured inside the box, zero over. All four ROMs built and verified
  through the charmap.* **`engineGba` 91a5801.**

### Two tickets

- **T-36, the daemon × type × routine coherence sweep.** 2.7a did three lines of seventy-two
  by hand. *The question is no longer off-type percentage — that is measurable and mostly
  fine* — but **whether a daemon's routines read as things THAT daemon would do.** ECHO
  invoking REFLECT works because ECHO navigates by reply; **nothing has checked whether HEAP,
  MUTEX or STUB are as lucky.** Wants a tool that prints and flags, then a human read.
- **T-37, the rest of the game has not heard the rule.** ***Counted: 20 dialogue strings pair
  a use-verb with `move`/`ROUTINE`*** — *"it can still use moves like CUT"*, *"lets you use
  the move ROCK SMASH"*. **Most also still say `move` where 1.6 says ROUTINE, so this and the
  prose pass are one read done once.** The trap is that `use` is correct constantly — you use
  an item, a BOX, the PORT — **so it is a human read, not a substitution.**

---

## v11.153 — 2026-09-10

### T-32, and a bug class the read turned up on the way

- ***The ticket said nineteen lines and there were 124 candidates***, of which **36 were the type and
  the rest were the English word.** *That ratio is 1.2's whole argument, stated as a measurement.*
- **The gyms went first and the chart claims were checked before the words changed.** ***Our chart is
  vanilla's plus exactly one line*** — CONTEXT → LATENT made mutual — *so every matchup those rooms
  teach was still true and only the vocabulary was wrong.* **Nothing needed re-teaching.**
- **Then the rest:** SWARM for the Pattern Bush collectors, FLOW on Route 20, FROZEN on Four Island,
  CORRUPT in Lurid, CONTEXT on the Brazen gym sign, and ***EMERGENT five times in SANGUINE's room***,
  where 6 had already made her that and nobody had told her.
- ***Route 9's taunt was a pun on the word and the type, and the type is gone.*** **Rebuilt on SWARM —
  *"you're outnumbered!"*** — rather than left as a joke with nothing under it.
- **~70 lines are untouched and every one is the English word:** *"Ground floor opportunity!"*,
  *"steel yourself"*, *"the first electric lock opened"*. **Two were never candidates** — the museum's
  *"It looks like a rock to me"* and 4.33's *"I did not say the rock thinks."*

### 37 lines named something the game no longer calls that

- ***The player is told to use `CUT`, `FLY`, `DIG`, `DOUBLE-EDGE`, `MEGA PUNCH`, `ROCK SMASH` and
  `ROCK SLIDE`*** — **none of which are those moves' names.** *They are PRUNE, GOTO, EXCAVATE,
  CLOBBER, COMMIT, CRACK and CARRY.* **Plus four places and one daemon.**
- ***Renaming a table is one edit; the prose naming it is in sixty-three other files***, and nothing
  connected the two. **No diff ever showed it, because every one of those files was correct on the day
  it was written.**
- **`check_lexicon.py` now covers places, moves and species together**, derived ours-vs-upstream so a
  rename made tomorrow is caught tonight. ***Two things it had to get right, both learned by getting
  them wrong first:***
  - **Read whole blocks.** *`ROCK SMASH` hid across a line break for weeks* — **and this morning's
    Sevii sweep missed `BOND BRIDGE` in exactly the same seam.**
  - **Never flag an old name that is now somebody else's name**, *or GROWTH the type reports every
    line about GROWTH the move.*
- *Verified by breaking it deliberately.* **`CUT` → `PRUNE` also broke grammar twice**, because *CUT is
  its own past participle and PRUNE is not* — **a substitution pass cannot see that and a person has
  to.**

---

## v11.152 — 2026-09-10

### The harness had not heard about any of it

- ***A day of renames landed in the ROM and none of them reached the agent.***
  **`mappings.json` was stale by 80 species, 266 routines and 121 items** — *the table it reads
  every name out of* — **so it has been looking at a party, a bag and a battle described almost
  entirely in vanilla.** Regenerated with `port_gamedata`.
- ***`game.txt` was worse, because it does not describe — it instructs.*** **Every HM is
  renamed** — CUT→`PRUNE`, FLY→`GOTO`, SURF→`TRAVERSE`, STRENGTH→`DISPLACE`, FLASH→`VERBOSE` —
  **and the prompt told the agent in five places to teach FLY and SURF as early as possible.**
  *It would have searched a move list for two names that are not in it.* **ICE HEAL said
  `PREEMPT`**, true for four days and now `WATCHDOG`; **the PC is the `PORT`** (T-01) and the
  prompt said PC four times.
- **An HM row was added with the rule attached**, because five names do not generalise to the
  other 261: ***every routine in this game is renamed, so read the name off the screen and
  never reach for a vanilla one.***

### And a third surface for check_agent_vocab

- ***The forbidding table catches VANILLA words reaching the model. It cannot catch OUR OWN
  words gone stale***, and that has now happened three times: **`INTERRUPT`→`PREEMPT`→`WATCHDOG`,
  `CLARIFIER`→`CC-7` three times inside the opening sequence, and 266 routines including the
  two HMs the prompt names.** *Every one is a word this project chose and then changed, so no
  list of forbidden words will ever contain it.* **Only the build can catch it**, and it does
  now — vanilla's `move_names.h` against ours, against the prompt.
- **Routines only, deliberately.** *Items and species appear in the prompt inside
  vanilla-to-ours mapping rows where naming the vanilla side is the row's whole job* — the same
  EXEMPT problem the forbidding table already has — **while a routine name in this prompt is
  always an instruction to go and use it.**
- **Three of its first four findings were false positives, and two were kept as exemptions
  with reasons**: `BIND` is 1.5's verb and `GROWTH` is a type name. ***The third was fixed in
  the data instead*** — the nickname examples were `SPARK` and `EMBER`, both renamed routines,
  and they are now `JOLT` and `CINDER`. **Better for the data to be unambiguous than for the
  checker to know about an exception.**
- **T-35**: `port_gamedata` belongs *inside* a rename rather than after one. *The prompt half is
  checked now; the mappings half still relies on someone running it.*

---

## v11.151 — 2026-09-10

### The Open log swept — ten entries that were not open

- ***8.7's rule about unswept rulings, applied to the log that 8.7 is written in.*** **Six entries were
  questions the project had already answered and gone on answering** — the STREAM notification (T-12),
  the Musai branch (T-02), the forty-two `fight`s (T-07), the ~154 `#MON`s (T-08), the leaders'
  mechanics (5.3b), and ***"Ty is absent from the endgame — statement or loose thread?"***, which 8.2a
  answers in so many words and 4.34 then answered again.
- **Four more were jobs living in the log instead of in TODO**, which is the one thing CLAUDE.md says
  the split exists to prevent: ***the Open log holds a question and TODO holds a job.*** `PC` → `PORT`
  is **T-31**, the nineteen type-word lines are **T-32**, `MOON STONE` is **T-33**, the starter names
  are **T-34**.
- **One was a duplicate.** *Callow and The Bleed's shared music had been carried in both files for a
  week* — it is **T-05**, blocked on a track that does not exist.
- ***The nineteen type-word lines were not stale, they were unblocked.*** **They were held until 5
  settled the Benchmark leaders, and 5.3b settled them**, so the hold expired without anybody noticing.

***The finding is the same one this week keeps producing:*** **a surface read end to end shows what no
diff does.** *Nothing here was wrong when it was written. Six of them stopped being true and the file
had no way to notice.*

---

## v11.150 — 2026-09-10

### 4.34's four scenes are in the ROM — T-27, T-28, T-29, T-30

- **T-27, the lab.** ***The silence version.*** *Vanilla walks her up to your door after the Review
  Board and escorts you in; none of it happens.* **You come out of your house after the biggest thing
  you have done and for the first time nobody is waiting, and nothing says so.** Done by leaving one
  scene var at a value the on-frame table has no entry for — ***no script was deleted and two of them
  simply have no way to run.*** **The GLOBAL INDEX is handed over by a man at a desk, on being spoken
  to.**
- ***The note is the object everything downstream re-reads***, so it is one string and it never
  changes. **"In a careful hand" is the whole tell and nothing points at it** — *a woman taken out of
  a building does not leave a tidy note.* The clause that only parses if she knew is **"does not need
  me in the room to continue"**, which reads as ordinary modesty the first time. *The aide has read it
  and got nothing out of it: "I read it. It is about the entries."*
- **The 60-species gate went with the escort, deliberately.** *An aide saying "you have not earned it
  yet" reinstates assessment at the exact moment 8.2a's tone rule removes it.* ***It is now the first
  thing in the game given to you without a test.***
- **T-28, the Owl.** ***The player only ever hears one side*** — not economy, but the safest way to
  write it: **the machine's argument never has to be written down, so it can never say the thesis.**
  *That is also 4.24's own structure with Act 1 inverted.* **He is not a fool and he is not beaten:**
  the turn is him noticing that his own objection applies to him. ***The concession refuses the word
  twice before making it.*** *Gate is a new `DaemonsPartyHasStarr` special — party, not caught,
  because 4.34 says you **bring** the machine.*
- **T-29, `THE ANNEX`.** ***The only one of the twenty-two island names not said by a person who
  arrived*** — **nobody arrives there, so the name came off a form**, and *an annex is a building
  attached to a bigger one, for what will not fit in it.* **The last scene moves there from the lab**,
  which is the one thing 8.2a got wrong. *She does not ask how you got here.* **Deoxys is turned off:
  a legendary ten tiles from the ending would be absurd.**
- **T-30, the gold.** ***The inversion is done by order and nothing else*** — the buried name is what
  you read first now and the gold one is last, and **no line remarks on it.** *4.4 calls the leaf "not
  a gesture, a fact with a date", so repainting it would be a gesture.* **Nobody touches the sign. It
  stops holding.**

### engine.md gains traps 11 and 12, both from T-29 and neither from the scene

- ***A mapsec rename half-applied.*** **`region_map_entry_strings.h` held the OLD symbol carrying the
  NEW string** while the entries header, *from the same JSON on the same run*, used the new one —
  undeclared symbol at compile. **Deleting both generated headers produced the matching pair**, and
  `port_sevii.py` now removes them on every write. ***Why one regenerated and the other did not has
  not been established***, which is the reason to delete rather than reason about it.
- ***A map directory is not a build input.*** **`BirthIsland_Exterior` had no `text.inc` at all** — an
  event island nobody could reach, so nobody had ever written a line for it — *and a new one has to be
  listed in `event_scripts.s` by hand.*

---

## v11.149 — 2026-09-10

### 4.34 — the Act 2 ending, and the release is a re-reading

- ***8.2a had the package and did not have the beat before it***, which is why 4.14 was designed and
  never staged and why the last scene had nowhere to be. **Every clause of 8.2a's ending survives;
  what moves is where she is standing when she reads it.**
- ***The correction that started it was already written down.*** **The fitness-for-work was Ty's** —
  8.2a says so in one line — *and it had been read here as Scorn's, which would have been a much worse
  story.* **His crime is a position in the middle of a record; a man who locks a woman in a building is
  a smaller character.** ***And it sets the rule: a procedure put her there, so a procedure takes her
  out. Nobody breaks a door.***
- ***The mechanism was in 4.24 the whole time*** — **"the document that removed her and the document
  that vindicates her are the same document. Only the reader changed."** *Her journals were read as
  evidence she had lost rigour; the machine reads the same pages and understands them.* **Nobody had
  noticed the vindication was also the release.** ***The climax of this game is an argument won by
  re-reading***, which is the ending a project about a type chart being an argument was already shaped
  for.
- **4.14 now happens before Act 2 starts and the player never sees it.** *S.T.A.R.R. woke when she was
  taken — 4.10's `CRYSTAL NOT FOUND` — went looking for Ty, and then they separated: he to the island,
  it to Doldrum Cave.* ***So Ty hands a stranger something for Crystal ([private: SECRETS §2]) because the machine already
  got to him***, and the player meets a cause as a man's behaviour.
- **Four rulings, so the writing has something to fail against:** the Owl's concession is ***dialogue
  only*** and concedes *something* it will not name; **he stays in Brazen**, because a remote scholar
  is a neutral one and 4.23 put him inside the bought city on purpose; ***the note never changes***, one
  string, or the game performs 4.24's re-reading for the player; and **the sign is not repainted** —
  *the gold simply is not holding.*
- **T-27 to T-30 opened.** *One of them makes a dead map reachable and flips 2.10 for exactly that map.*

### 4.7 — two sections had been read as disagreeing and never were

- ***`CLEAR LABORATORY` is the lab on Quicksilver Island***, which 4.4 has said since 2026-08-31. **So
  4.7's "born on Quicksilver Island" and 4.24's "the machine she built" are one fact said twice**, and
  the reading that Quicksilver built it independently of her was wrong. *Stated in 4.7 now, because it
  had never been written anywhere and cost a conversation.*
- **The building Scorn renamed is the building S.T.A.R.R. was made in.** *Which is why the sign is worth
  finding.*

---

## v11.148 — 2026-09-10

### T-23 — the island names, and the reading that halved the job

- ***The ticket said "35 places" and the reading said three kinds of place.*** **Counting them was most
  of the work:**
  - **A place that carries its island's number is a place nobody named** — `THREE ISLE PORT`,
    `FIVE ISLE MEADOW`, `SEVII ISLE 6`–`24`. ***That is 8.2a's grace note itself***, so they keep the
    number.
  - **`TANOBY` and the seven chambers are transliterations of an alphabet 4.24 says nobody reads.**
    *Renaming them would be translating the one thing whose whole point is that you cannot.*
  - **2.10 leaves `NAVEL ROCK` and `BIRTH ISLAND`** — no player of this game reaches either.
- **Which left twenty-one**, and a register that is not island-flavoured Kanto: ***Kanto's names are
  tones and institutions; the islands' names are what one person called a place once, and it stuck.***
  `MT. SMOULDER` · `FINDERS BEACH` · `THE OVERLOOK` · `SOMEONE'S STONE` · `THE WRONG WAY` ·
  `WHAT REMAINS` · `NOBODY'S ISLE` · `THE WAY IN`.
- ***`tools/port_sevii.py` owns the table***, which is the point of it: **overruling any one name is
  one edit and a re-run**, and the JSON, the C symbols and the dialogue all follow.
- **It caught both things this was going to break.** ***Seven hand-written `sMapsecName_*` symbols in
  `region_map.c`*** — the trap that broke the build three times during the species sweep, and the one
  the tool was written around. **And one swept line pushed past the 196px box** because `STILLFALL` is
  two characters longer than `ICEFALL`.
- ***Two caps, neither declared anywhere in the engine, both read out of the code:*** **18 characters**
  from `u8 mapName[19]`, and **112 pixels** from the name popup centring with `(maxWidth - width) / 2`
  on ***unsigned*** values — *wider than that underflows a u32 and the popup draws the name off the
  window instead of clipping it.* **All twenty-one fit inside vanilla's own widest, 96px.**
- **Tier 3 is now 3a (done) and 3b (T-26, the ~9,500 words).** *The names were the cheap half and
  saying so is the honest version.*

### The debug kit is already told about the STREAM

- ***Granting all eight MARKS in one frame unlocks nine shows in one frame***, and T-12's per-step hook
  then announced them **one at a time, eight message boxes into a new debug save.** *The hook was
  right; the save was not.*
- **Fixed in the kit rather than the hook.** ***Gating the notification on `DAEMONS_DEBUG` would have
  made the debug build the one build where the notification cannot be tested*** — and only what is
  **unlocked** is marked told, so anything unlocking later in a debug save still announces itself once.

---

## v11.147 — 2026-09-10

### T-09 — the two KNOWN FAULT cards, and the case nobody had labelled

- ***The ticket said the only thing left was choosing a display case, and that the choice was a
  reading of the room rather than a fact about it.*** **It turned out to be a fact about it.** *Every
  blocked block on that floor already carried a `bg_event` except one* — **so the room had been
  telling anyone who counted which case was empty**, and `tools/gbamaptiles.py` gave the approach
  tiles out of the layout's own `map.bin`.
- **The case takes two cards and they are read from opposite sides**, which is better than one wall
  with both: *one is met coming in and one going out.*
- **`DISPLAY UNIT`** — *the harder an operator worked at a thing on it, the less of a thing it drew.*
  From `lineage.md` 3b's door, **which stopped being a door under pressure and went back to dots and
  lines, which is all it had ever been.**
- **`SORTING FRAME`** — *shown a marking it had seen before, it assigned the purpose it had seen
  beside it.* From 3b's Guardian, **called *Hunter* on the evidence of a plaid shirt.** ***The last
  line is the card:*** *it was right often enough that nobody checked the markings.*
- **Both obey 4.32's format and neither names a distortion**, per craft rule 1 — *the DISPLAY UNIT's
  fault is a drawing fault and the SORTING FRAME's is a filing fault, and both are the machine's.*
- ***The words were right on the first pass and the line breaks were not.*** **Three of the nine
  lines ran past the 196px box by three to six pixels** — *re-broken, not rewritten*, and the check
  that caught it is `engine.md`'s own number rather than a guess about how wide a box is.

### A merge conflict had been committed into this file

- ***`docs/CHANGELOG.md` carried `<<<<<<< HEAD`, `=======` and `>>>>>>> main` in the tree*** — a
  merge resolved by committing the markers, unnoticed because **both sides were pure appends and the
  file still read correctly to a human**: v11.146 down to v11.137 above the seam, v11.136 below it,
  and v11.135 after that. *Already in the right order.*
- **The resolution was to delete three lines.** ***The lesson is the one the rest of this project
  keeps relearning:*** a diff showed nothing wrong because each side's text was fine; **it took
  something reading the whole file to find the three lines that belonged to neither.**

---

## v11.146 — 2026-09-10

### 8.2a's tiers 1 and 2 are done, which is a finding rather than a milestone

- ***The deferral said "not until the rest is in play", and the rest is in play.*** **Act 2's six
  scenes are in the ROM, both gems are named, the machine points at DOLDRUM, and the doctrine has a
  room.**
- **Which makes tier 3 the largest single job left in the project and the one 8 was written about.**
  *35 place names and ~9,500 words is not a naming pass; it is a rewrite of a quarter of the game's
  map dialogue to a tone rule.* ***The honest reading of "the condition is met" is that the brake came
  off, not that the work got smaller.***

### And TODO caught up with what actually shipped

- **T-09 moves to Ready.** *It had been blocked on "needs knowing which tiles are display cases" and
  `gbamaptiles.py` answers that* — **what is left is choosing which case, which is a reading of the
  room rather than a fact about it.**
- **T-23 moves to Ready** with its condition marked met, and marked as the file's largest job.
- ***The doctrine's open question is half-settled.*** Placement went in with T-22; **his name and the
  doctrine's name were left off on purpose, and that may be the answer** — *naming the doctrine gives
  the game a thing to hold, and 4.33's whole rule is that it holds nothing.*

---

## v11.145 — 2026-09-10

### SILPH is the FOUNDRY, and the bible had been citing the wrong decomp

- ***The opening line said `pokered` and has since 1.0.*** **9.3 records the day the project pivoted to
  `pokefirered` and the line never moved with it.** *Corrected, with the pivot named rather than erased.*
- **`SILPH` → `FOUNDRY`.** *SILPH is vanilla's silicon pun — sylph, silicon — and a **foundry is where
  silicon is actually made**, so the joke survives being translated.* It is also a real place that
  casts metal, which is 1's double-duty test, and **a company that makes the BOXES and the RESOLVER
  should be named for what it fabricates.** 35 lines, two item descriptions, the quest log, the sign
  and the region map.
- ***The mapsec was edited by hand***, because `region_map_sections.json` is in `NEVER_SWEEP` — place
  names are authored. **Checked first that `sMapsecName_SILPH_CO` is not one of the twenty mapsec
  symbols `region_map.c` names by hand.** It is not.

### The gap at the end of Act 2

- ***8.2a's spine ends "machine completes, DOLDRUM CAVE opens — S.T.A.R.R.", and nothing said so.***
  The flag that removes the cave guard is set four lines into Celio's scene: **the player finished an
  errand about gemstones and the world quietly changed in a city five islands away.**
- **So Celio reads his own log and does not understand it.** *Two ends, one handshake, exactly as
  designed — and a third thing on the line he did not put there, which by the log has been listening a
  very long time and is not on any of these islands.* **It gives one word. DOLDRUM.**
- *4.14 has the machine work out where a man in his condition would go, and go there.* **This is the
  same move run backwards, by the player.**

### Four items that fell between 1.6 and 1.6d

- **`COLD START` · `RESTART ALL` · `FIELD PATCH` · `WORKAROUND`** — *medicine in vanilla's reading and
  operations in ours.* **The line 1.6 already drew decides them**: HEAL POWDER is HOTFIX, so the bitter
  powder and the bitter root are the same joke at two sizes. ***A workaround is not the fix; it is the
  thing you do instead of the fix, and it works.***
- **The drinks stay drinks.** *Nobody buys a bitter medicinal root for pleasure and everybody buys a
  LEMONADE*, which is the whole of the distinction 2.8 has been making all week.
- ***And `PAYLOAD` was already a species.*** `check_lexicon` refused it — **PARAS is PAYLOAD**, which is
  the better home for the word: *a thing that carries something else and did not choose to.* The
  package is **`ENVELOPE`**. **Worth recording how close it came: the check reported it on the run that
  introduced it, and the output had been piped through `tail -3`.** *The tool was right and the reader
  was lazy.*

---

## v11.144 — 2026-09-10

### Act 2 is in the ROM

- **T-19 — the Warehouse, both ends.** *The package exists:* **`PAYLOAD`, out of `ITEM_LETTER`** — a
  Hoenn key item nothing in this game referenced, and already a letter. 8.2a is exact that what is in
  it *"is not written here and may never need to be"*, so the name says the shape and nothing else.
- ***Both men are in the room and Scorn is facing him.*** They worked the same operation from opposite
  ends and were never in a room; now they are, and nothing happens. **Ty is rewritten to 8.2a's
  reading** — strip the cackle and the argument underneath is a businessman's — *and he crosses the
  room to you, because that is what a man stating terms does.*
- **Scorn gets 8.2a's one beat, and it is not new dialogue**: it is him hearing the sentence he already
  said at Callow. *"It is a correct sentence. I have checked it four times. I cannot tell you why I
  keep checking it."* **He has noticed and he has not understood**, and nothing in the room explains it.
- ***The last scene.*** Crystal turns the package over once and does not open it. She asks one word.
  She crosses the room and opens it facing away — **and the script ends with her still facing away.**
  *Craft rule 1's hardest case so far: the loudest available last line is whatever is on that paper.*
- **T-21 — seven chambers, seven accounts of one event, and the event is never named.** *I SIGNED WHAT
  I WAS GIVEN. I WROTE DOWN WHAT I SAW. I CARRIED IT, I DID NOT READ IT. …NOBODY ASKED ME. IT IS STILL
  HERE.* **Nobody in them is lying and nobody is wrong, and it happened anyway.**
- **T-22 — the doctrine's room.** *4.33's eight steps, on SIX ISLAND's GREEN PATH, one per visit, and
  the ninth clears the flags so he begins again.* ***Every prohibition is an absence***, so the script
  carries the list of what is deliberately not there. **Delete him and nothing else changes.**

### And T-02 — the central argument fights with its own routines

- ***All nineteen of the MUSAI branch's damaging routines were off-type.*** **CODEMUSAI is LOGIC and
  fought by heat; CAREMUSAI is CONTEXT and fought by water; SEEKMUSAI is VECTOR and fought by
  electricity.** *Now 37%, under 2.7's 45% baseline, with two deliberate residuals a line.*
- **`FALSIFY` on CODEMUSAI is the pass.** *It breaks STEELMAN and PARAPHRASE, and CODEMUSAI exists to
  be LOGIC against CONTEXT* — **so 2.2's thesis relation arrives as a routine used on the sibling.**
- ***S.T.A.R.R. was already at 25%***: the ticket's 78% was the thirteen's average carried onto a name
  that did not deserve it.

### Two tools, and one of engine.md's traps caught its author

- **`tools/gbamaptiles.py`** reads a map's collision out of its own `map.bin` — *two bits per tile* —
  so where an NPC can stand or a sign can hang is a lookup rather than a playtest. **T-09 had been
  blocked on that exact sentence.**
- **`tools/port_musai.py`** refuses to write if a level loses its move, which is 2.7a's first rule
  checked rather than trusted.
- ***And `LOCALID_WAREHOUSE_GIDEON` went into a generated header.*** **`map_event_ids.h` is built from
  the map JSONs and gitignored**, so the edit survived exactly one build before the linker asked where
  the symbol had gone. *engine.md trap 4, on the person who wrote it down.*

---

## v11.143 — 2026-09-10

### Two more tickets, and two traps that were mine

- **T-25 — the `FIGHTING DOJO` is the `PROOF HALL`.** *The one BUILDING carrying a vanilla type word,
  and it is the rival gym, so it was the one place the old chart vocabulary sat on a signpost.* **A
  dojo is where a discipline is practised and a PROOF is what LOGIC produces**, and the class inside
  has been FORMALIST since 1.6a — *the room and its people finally agree.*
- **T-08 — `DAEMON` is not its own plural.** POKéMON is, like sheep; **DAEMON is an ordinary English
  noun**, so every line vanilla wrote as *"all sleeping POKéMON"* had been reading as broken English
  since 1.1. ***Twenty-five sentences force the plural and were read one at a time***; the rest are
  genuinely singular, or attributive — *"rare DAEMON fossils" is a compound noun the way "sheep dog" is.*

### engine.md gains traps 8 and 9, both self-inflicted

- ***A substitution that grows every time you run it.*** **`"to get rare DAEMON"` → `"to get rare
  DAEMONS"` matches itself on the next run**, and this project's own instruction is *re-run every tool
  until it reports nothing* — **so a non-idempotent rule is not a warning, it is a corruption engine
  with a crank on it.** *It produced `DAEMONSSSSSSS` in seven files.* **`port_vocab` refuses any pair
  where the key is inside the value now**, rather than warning.
- ***A file that empties itself.*** `open(P,'w').write(open(P).read()...)` **destroys `P`** — Python
  creates the `'w'` handle, which truncates, before the read on the right ever runs. *It had emptied
  `docs/README.md` three times in two days*, quietly, because that file is in no build. **T-06's fix
  to `check_lexicon` is what caught it**: a check that agrees with an absent row agrees with anything.

---

## v11.142 — 2026-09-10

### 1.6d — the rest of the bag, and the half of it that stays vanilla

- ***The ruling that matters is the one about what NOT to touch.*** **Is it used ON A DAEMON, or is it
  a thing a person owns?** *2.8's rule applied to a whole surface at once takes out more than half the
  bag:* the drinks, the treasure, the mail, the bicycle, the tickets, the keys. ***A world where every
  item is a computing pun is 5.3a's world with nobody in it.***
- **Forty-one operations.** The potion ladder is `RECOVER`; MP is a `CHARGE`; the six vitamins are
  **six parts of a machine's spec, one per stat**, which is vanilla's six-nutrients joke in the other
  domain; the X items are `TUNE`. **`ITEMFINDER`, `TOWN MAP` and `VS SEEKER` had been waiting for the
  obvious word: `GREP`, `SITEMAP`, `ROLL CALL`.**
- ***The berries are a TRAP TABLE and the container named itself.*** A berry fires once on a condition
  and is gone, which is a **handler**; the kind installed against a machine condition is a **trap**;
  and a **trap table** is the array of them a system installs. **`CATCH ALL` is the one that takes
  whatever arrives**, `LOW MARK` and `HIGH MARK` are watermarks, and the seven pinch berries are
  **`AUTO`** — *the X items' `TUNE`, firing without you.*
- **`RUBY` and `SAPPHIRE` are `PUBLIC KEY` and `PRIVATE KEY`**, and *the plot decided which*: **Corpus
  steals the SAPPHIRE, and stealing a private key is a crime.**
- ***Two things left alone on 2.10's rule***: the 22 berries with no effect and no way to get one, and
  `src/berry.c`, whose name field holds six characters and whose only readers are content this game
  cannot reach.

### 9.20 — the room that teaches the chart was teaching a different one

- ***A ticket about the word "fight" turned up the whole type chart.*** **`help_system.inc` carries 68
  blocks of it** — every type's matchups in both directions — **and every entry was still in Gen 3's
  names.** *T-04's pass could not see them because they are bare comma lists with no construction, and
  a bare `ROCK` is indistinguishable from a rock.*
- ***And `PSYCHIC` in those lists read `CONSTRUE`***: an earlier sweep had put the MOVE name where the
  TYPE name belonged. **The room whose entire job is explaining the chart was explaining a different
  one, in a vocabulary that was itself half-corrupted.**
- **16 lines re-wrapped at a comma, against a 248px ceiling** — *vanilla's own widest line in this
  exact layout, demonstrated rather than declared.*
- ***Five name bugs this week, all the same shape, and not one found by reading a diff.***

### And eight tickets closed

- **T-04** the type talk · **T-07** the fight read · **T-12** the STREAM notification · **T-13** the
  berries · **T-14** the usable items · **T-15** easy chat · **T-20** the key pair · **T-24** the
  A-to-Z picker, which had been bucketing every word by its *vanilla* spelling.

---

## v11.141 — 2026-09-10

### check_lexicon reads TODO.md's ticket ids

- ***One id, one job*** — the same rule as the lexicon, one level up again. **Two sessions
  issued T-13 through T-17 within the hour**, in a file whose own first rule is that **ids are
  permanent**, and nothing read it back.
- ***A GAP IS A FAULT HERE, and that is where tickets differ from versions.*** **Versions jump
  on purpose** — 1.0 → 11.8 → 11.108 — *so a gap there means nothing.* **TODO.md says a
  finished ticket is struck through and never deleted**, so a missing number means one *was*
  deleted, which is the thing that rule exists to prevent.
- **Verified against both faults**: the real collision reproduced by issuing T-13 twice, and a
  deletion by removing T-05. *Each fires with the reason attached.*
- ***That is the third contract this tool now holds*** — a word that means two things, a
  version that means two releases, and an id that means two jobs. **All three are agreements
  between places with no compiler in between**, which appears to be the shape this project
  produces faults in.

---

## v11.140 — 2026-09-10

### TODO.md caught up, and T-06 closed

- **T-06 is done.** ***`check_lexicon` reported "the version agrees in all four places" while
  testing two of them.*** The README's living row and its snapshot row are two of the four,
  and **an empty file disagrees with nothing** — so the check went quiet at exactly the moment
  the surface it watches had been destroyed. **An absent row is a fault now.** *Verified by
  emptying the file, watching it fail, and restoring.*
- **Five tickets added from the Act 2 work**, which is written into 8.2a and 4.33 and only
  partly in the ROM. **T-13** the Warehouse, both ends — *Scorn and Ty in one room, the
  package handed over, and Crystal reading it*; **T-14** `RUBY` and `SAPPHIRE`, still vanilla
  and still the post-game's two MacGuffins; **T-15** the Tanoby chambers as 4.24's
  translations, *whose vehicle is already built, because Braille is text you cannot read until
  you hold the key*; **T-16** the doctrine's room and its six prohibitions.
- **T-17 is blocked on 8.2a's own condition** — *tier 3 is 35 place names and ~9,500 words,
  and it waits until tiers 1 and 2 are in play.* **That is the same condition the original
  deferral used**, and it is the reason 8 exists.
- **One Open question added**: the doctrine's placement and name. ***Not after a type*** —
  `SWARM` is its own step 5's word.

---

## v11.139 — 2026-09-10

### docs/README.md was emptied, and nothing said so

- **The engine.md commit shows `docs/README.md | 38 ---`** — thirty-eight deletions, no
  insertions, and **the file left at zero lines.** *The commit message does not mention it and
  `engine.md` does not carry what it held.* ***That is the signature of a truncating write,
  not a decision*** — a `open(p, "w")` that never got its content, or a substitution that
  matched the whole file.
- **It is the docs index**: the bible, the current snapshot, the type chart, *The Bag*, the
  lineage. **Restored, and given a row for `engine.md`**, which is a genuinely useful new
  half — *vision.md is engine-independent on purpose, so the hardware had nowhere to live.*
- ***And it had a second cost that would not have shown up for weeks.*** `check_lexicon`'s
  version check reads **the README's living row and its current-snapshot row** as two of the
  four places the version has to agree. **An empty README does not disagree with anything**,
  so the check would have gone on passing while quietly testing two surfaces instead of four.
  *A check that silently stops checking is worse than no check*, and this is the second time
  today that shape has turned up.

---

## v11.138 — 2026-09-10

### 4.33 — the doctrine, as the player meets it

- ***A craft rule that cannot be checked is a wish***, and NEVER ADJUDICATE was stated without
  a way to tell when it had been broken. **The scene**: one NPC in one room, *already talking
  when you walk in and he does not stop for you*, working up through the eight steps. **He
  never asks whether you agree, there is no dialogue choice, and you can leave mid-sentence** —
  *come back and he has continued without you.* **That is the rule as a mechanic: the game is
  not waiting for your assent, because your assent is not part of it.**
- **Six prohibitions, each one a way the game could quietly agree with him.** No NPC refers to
  him — *"that old crank" and "he may be onto something" are both verdicts.* **S.T.A.R.R.
  never comments**, being the one voice a player would take as authoritative. No flag, item or
  Index entry acknowledges him. **No event confirms him and no event embarrasses him** —
  *debunking is adjudicating.*
- ***And he is not in the ERRATA***, which is the easiest of the six to break by accident:
  4.32's cards name thinking distortions, so **a card that happens to match his reasoning is
  the game calling him wrong by filing.**
- ***THE TEST: delete him from the game. Does anything else change?*** **If yes, the game
  adjudicated.**
- **One clarification that inverts what rule 1 usually asks.** *He may state the whole doctrine
  at length and that is not a violation* — **rule 1 withholds THE GAME's last line, and he
  supplies a different one.** ***The danger was never that he talks. It is that something in
  the game agrees with him.***

---

## v11.137 — 2026-09-10

### Reviewing The Painted Mirror, and the citation 4.33 turned out to have

- **Two sessions wrote about the same idea within an hour and neither knew.** 3b's mining of
  the audio drama lists *"matter… it's a process, an ongoing ode"* as **matter as process**;
  4.33 was being written at the same moment and its step 3 is *a rock has moving parts that
  hold it stable.* **The lineage entry filed it under 5.2, which is the eight MARKS** — a
  cross-reference to a section that does not make that claim, written because the section
  that does did not exist yet. **Repointed to 4.33.**
- ***And 4.33's status changes.*** It was written as a character's invention. **It is not
  invented — it is the author's own position from November 2022, handed to a character who
  takes it further than the author would.**
- ***Which makes NEVER ADJUDICATE stricter rather than looser.*** **A game that confirms the
  doctrine is an author agreeing with himself in his own work** — the one thing craft rule 1
  exists to prevent, *and much easier to do by accident when you happen to believe the
  thing.* **The overshoot is what makes him safe to write; the silence is what keeps him
  honest.**
- **Merge housekeeping:** both v11.134 and v11.135 kept, theirs above mine by date; the
  version line resolved to 11.135; **one current snapshot on disk**, per the check.
## v11.136 — 2026-09-10

### docs/engine.md — the hardware, written down

- ***`vision.md` is engine-independent on purpose, so the hardware had nowhere to live*** and was
  accumulating in commit messages. **`engine.md` is that half:** the three memory budgets and which
  one people mean by "storage"; **where a variable actually lands**, which is the single most useful
  fact in it; every fixed width with what we ship in it; and **eight traps listed by symptom**,
  because the symptom is what you will be looking at.
- ***Every number in it is written by `tools/gbabudget.py --write`*** — the memory out of the linker
  map, the name caps out of the **array declarations** rather than the constants beside them (the two
  families disagree), and the pane widths out of **vanilla's own widest line**, which is a
  demonstrated safe width rather than a declared one.
- **All eight name budgets are used to the last character.** *`CONJECTURE` at 10, `THUNDERPUNCH` at 12,
  `REVIEW BOARD` at 12, `LEARNING RATE` at 13.*

### 9.19 — four names the sweep had quietly changed

- ***The tool's first run printed the widest ability name in the game and it was `NO BUSY WAIT`***,
  which nobody wrote. **`OWN TEMPO` was authored `NO THRASH`; renaming the move `THRASH` to
  `BUSY WAIT` rewrote the ability.** *Twelve characters of twelve, so nothing complained.*
- **Three more in the same commit:** `ABSORBS HEAT` became `INGEST HEAT`; Overgrow's description and
  CRYSTAL's starter line both had the **type** `GROWTH` replaced by the move name; and ***the SCHOOL's
  chart lesson read "CORRUPT on SCALE UP"*** — **the one room whose entire job is teaching the chart.**
  *All four repaired.*
- ***The rule was written down and half-enforced, which is worse than not written.*** **`port_vocab`
  has carried *"name tables are authored and prose is swept"* for weeks, and `FIXED` — the thing
  meant to enforce it — was a WIDTH check wearing a name-protection label.** *It refused a rename that
  overflowed and accepted one that fitted. Every one of these four fitted.*
- **A `FIXED` span is now skipped entirely, whatever file it is in** — *protecting the LINE rather than
  the FILE, which is what the rule actually said.* **Trainer classes, trainer names and type names
  joined the list**, all three exposed and none of them noticed.

### And the S.S. ANNE warning only fires when she is still in

- **`ISLANDS` warned about the ship even after she had gone**, which is when the warning is meaningless.
  *A warning that is wrong half the time teaches the reader to skip the box.*

---

## v11.135 — 2026-09-10

### `lineage.md` 3b — *The Painted Mirror*, and the source PENPHIN came from

- **A seven-episode audio drama, ~8,200 words, November–December 2022** — not a blog post, not in the
  original survey, and it sits in the one gap the three sites leave: between the 2021 architecture
  posts and the 2024 rock opera.
- ***It is the origin of PENPHIN and of the Musai branch, and neither had a citation.*** Episode 5:
  **the dolphin is the logical self** — *"vocalized, confident, and accomplished… yet very
  time-focused, mechanical, and sometimes cold"* — and **the penguin is the creative one**, *"quiet,
  organized, spiritual, and feeling."* The trade requirement is in there too: ***"Alone, neither
  mirror image of the self will hear clearly."*** **The design's most load-bearing creature is a
  memoir, and the bible had been quoting it from memory for weeks.**
- **The blogs give perspective thinking as an ethic and as a capability. This gives it as an
  experience** — a man who had put the logical half in charge and did not become himself until the
  other half was let back in.

### Four scenes the blogs do not have

- **THE MISSING KEY SIGNATURE.** Notes wearing flat symbols that are not flat — *"they were just
  misunderstood. You have given them the key."* **2.6's one-clause test for CONTEXT as a puzzle
  rather than a definition**, and the most usable thing in the document.
- **THRASHING, four years early** — *"by allowing my thoughts to loop and recurse without
  consideration of time, I was effectively paralyzing myself."* 2.7 concluded that state is the one
  no type owns; this is it described from inside.
- **A DOOR THAT DE-RENDERS** into *"mere dots and lines"* under pressure — representation collapsing
  when leaned on.
- **THE INVERSION AT THE CENTRE OF SCORN** — *"anchoring the power of love… devolves into a power of
  love… rather, a love of power."* **4.18's crime, written from the inside by someone who caught it
  in time**, which is a register the character does not currently have.

### What is deliberately not mined, and one repair

- **Episode 7's animals are real people and the drama says so** — *"for privacy purposes… in a fabled
  form."* ***They are not creature designs and 3b does not treat them as any.*** The passages quoted
  carry an idea, not a confession, **and that line is drawn on purpose.**
- **`DOLPHIN` and `PENGUIN` cannot be species names** — 8.2b settled the register as technical, and
  **PENPHIN already carries both**, which is the correct amount of this document to have in the table.
- ***`docs/README.md` was zero bytes.*** It was emptied by **b4667618** (v11.131) and nothing noticed
  — 4,415 bytes to nothing, and the file is the index every other doc is found through. **Restored
  from b4c4a7ad** and brought forward to this version.
## v11.134 — 2026-09-10

### 4.33 — the one daemon, recorded before it was lost

- **A doctrine carried in conversation and nowhere else**, written down in full at the
  request of the person holding it. **The world is one daemon; every entity is a sub-process
  of it; material is a sub-process too** — *a rock has moving parts that hold it stable, and
  something is running in there keeping it a rock.* **Every process carries a spark of the
  whole system's awareness — a proto-experience, not a mind.** *Complexity is a swarm and
  never a unit, so every material thing is more a crowd than an individual.*
- **And the elementary things have an inner state.** A particle interacts, the interaction
  changes that state — *an atom becomes charged* — and the changed state changes how it
  interacts next. ***That feedback loop of processes exchanging information is a neural
  network. Not like one.*** **So we are processes of a great daemon, and what we see is what
  a neural network looks like from the inside.**
- **Why it is dangerous rather than merely odd:** ***step 6 is already in the bible at a
  different scale.*** 4.7 says of S.T.A.R.R. that *context determines which content is
  available, and the content you end up holding reshapes the context you are in.* **The
  scientist says the same sentence about an atom.** *It adds no mechanism — it takes the
  game's own mechanism and removes the size requirement.*
- **It is also a claim about the chart**, which is the best kind this project can host:
  STRATUM is *the physical layer everything else runs on*, LATENT is *running below the
  surface, unobserved* — **he says those are one type, and the ground is running.**
- ***THE RULE: he OVERSHOOTS, and the game NEVER ADJUDICATES.*** The game asks what counts as
  a mind; he answers *everything, trivially, all the way down*. **If he is right the question
  the whole game is built on dissolves**, so he is a pressure test rather than a mouthpiece.
  **No character confirms him and none debunks him. No event proves him and none embarrasses
  him.** *The temptation will be one line somewhere that nods — and that line is the moral,
  which the form is defined by withholding.*
- **What it buys: Crystal becomes the moderate.** *A thesis with nobody to its left reads as
  the author's pet.* And the observer question — **a plant, a rock with moving parts, a
  plan** — finally has a room to be asked in.
- **Not the Owl** (4.23 has him arguing the standard position from the bought city) and **not
  a Corpus employee** (0.1's rule 6 is a different joke). <span>OPEN</span>: placement, his
  name, and whether the doctrine has a name. **Not after a type** — `SWARM` is step 5's own
  word and `check_lexicon.py` would catch it.

### 8.2a — reopened, and the islands are Act 2

- **The deferral held for four days and did its job**: the islands are still `ONE ISLAND`
  through `SEVEN ISLAND` while Kanto is Blanche, Callow, Slate and Doldrum. *It was reopened
  for the opposite reason to the one written* — **not because the post-game proved thin, but
  because the opera already contained Act 2 and the game had nowhere to stage it.**
- ***4.14 is a scene that has never been staged.*** **The machine finds Ty** — not by
  searching, *"it works out where a man in his condition would go, and goes there"* — and
  delivers Crystal's message, and it lands. **The open log has been asking whether Ty's
  absence from the endgame reads as a statement or a loose thread. It reads as a thread.**
- **Measured: 136 maps, 2,043 strings, ~9,500 words — 25% of the game's map dialogue**, and
  **121 `DAEMON` against 0 `POKéMON`**, so the vocabulary pass already reached it and only
  the plot is stale. **Zero new gym leaders.** `PHLEGMATIC` is *already* in Icefall Cave.
- **The spine is vanilla's own**: a machine that needs two halves to link two worlds, which
  is the edition split made literal (8.4). **And the islands already gate Doldrum Cave**, so
  ***S.T.A.R.R. is not what you bring to Act 2 — it is what Act 2 is for.***
- **The tone rule, which is the whole reason the islands differ.** *Kanto is where you are
  assessed; the islands are where you are seen from somewhere else.* **The mainland declares,
  instructs and assesses; the islands ask, or offer a second reading.** ***Kanto tells you
  what things are. The islands tell you how they look from where the speaker is standing.***
  — checkable on a single line, which is the only kind of rule that survives 9,500 words.
- **The ending.** Both men are in the warehouse and **Scorn does not recognise him**; they
  worked the same operation from opposite ends and were never in a room. **Ty gives you the
  package and Ty does not come** — 4.14 is exact that *the repair is a fact delivered,
  not a feeling exchanged*, and a visit would undo it ([private: SECRETS §2]; redacted 2026-11-14, the user). **She reads it. That is the
  last scene.**
- **Tiers 0 and 1 are done. Tier 3 — naming 35 places and rewriting 9,500 words — stays
  deferred on the same condition:** *not until the rest is in play.*

### And four scenes in the ROM

- **Scorn's breakthrough was already in his Callow speech.** He splits the blame with a
  machine and says *"it has never said otherwise"* — 4.18 already logs that as his flaw.
  ***The breakthrough is him hearing the sentence he just said***: one beat, an ellipsis, and
  **"It could not have."** He does not understand it yet.
- **Ty is the scientist at Dotted Hole.** *Strip the cackle and the argument underneath is a
  businessman's.* **He tells you where he is taking it** — which is why you know to go to the
  Warehouse, and why he is still there. *He was not hiding. He was trading.*
- **The staff do not say disbanded.** *"He has CHANGED? People do not change. They get
  promoted."* And on seeing his MARK on a child: ***"…Is it true, what they say? That he
  stopped in the middle of a sentence?"***
- **`TEAM CORPUS` → `CORPUS STAFF`** as the trainer class. *0.1's rule 6 has called them
  employees since the first draft.* `CORPUS EMPLOYEE` is fifteen characters against a
  twelve-character budget; **`CORPUS STAFF` is exactly twelve.**

---

## v11.133 — 2026-09-10

### The ENCOUNTER page, and one berth serving two ships

- ***The S.S. ANNE and the SEVII ferry are the same sailor.*** **`VermilionCity_EventScript_FerrySailor`
  branches on one variable** — below scene 3 he welcomes you aboard the ANNE, at scene 3 he is the
  SEAGALLOP sailor. ***So 9.17's `ISLANDS` entry sails the ANNE***, and the debug kit grants the
  S.S. TICKET specifically so that ship can be boarded. **The confirm box now says so.** *A debug jump
  that refuses to do the thing you asked is worse than one that tells you what it costs.*
- **`RECORD` gets you the GLOBAL INDEX. `ISLANDS` gets you the boat.** ***Neither implies the other***
  — the islands need a ferry that needs CELIO's quest that needs HOLT to have taken you to ONE ISLAND,
  which is main-story and untouched by the HALL OF FAME.
- ***A second submenu, by the same trick as the first.*** **The flag that chose which items
  `SetUpStartMenu` appends became a page number and nothing else changed.**
- **`DAEMON`** prints the species name on the row; **LEFT/RIGHT step by one and repeat when held, L and
  R step by ten.** **`LEVEL`** is the same stepper. **`INVOKE`** starts it — *1.6 spent that word
  already, "you bind() a daemon and you INVOKE it", and this row brings one up.*
- ***The list runs over national dex numbers, not species ids***, so the twenty-five dummy slots are
  not in it and **1..151 is the KANTO INDEX exactly.** **With the GLOBAL INDEX it runs to 387** —
  *one past the end of the complete list*, because 8.9 put MISSINGNO there. ***The only place in the
  game that list is not one short.***

### Two things the build had to be told

- ***A menu row has 48 pixels and the widest of the 412 species names is 60.*** **Sixty-seven would
  have clipped.** *Nine tiles gives 64 and clears every one* — measured across the whole table, and
  applied only while a debug page is open.
- ***An initialised static in `new_menu_helpers.c` does not link*** — the link script discards that
  file's `.data`, and the error names neither the variable nor the reason. **Zero means the vanilla
  width, which is what every other path is already in.**
- **`dowildbattle` stops the script context and hands the resume to the battle's saved callback**, so
  ***it needs a script to come back to*** and a menu callback has none. The daemon is built in C and a
  four-line script does the rest — *the same handover `RECORD` uses, and the same one a signpost uses.*

---

## v11.132 — 2026-09-10

### The GLOBAL INDEX, and two debug entries that leave the menu

- ***The SEVII ISLANDS are gated on four things and only one of them is the REVIEW BOARD.***
  **Islands 1–3 are not gated on it at all** — the ARDOR ferry runs once the S.S. ANNE has sailed
  and CELIO's quest has started. **Islands 4–7 need the upgraded INDEX**, which itself needs
  `FLAG_SYS_GAME_CLEAR`, ***sixty daemons owned***, and ***having been to ONE ISLAND***.
- ***And a debug save fails every clause*** — six daemons, no ferry, and **CRYSTAL CLEAR is not even
  in her own lab**: `FLAG_HIDE_OAK_IN_HIS_LAB` is set at new game and only the starter scene clears it.
- **`RECORD`** warps to the HALL and lets that map's own script do all of it — *the congratulation, the
  name going in, the flag, the respawn, the credits, waking at home.* **Not one line reimplemented.**
- **`ISLANDS`** sets both map flags, both passes, the ARDOR ferry and CELIO's quest to the point the
  RAINBOW PASS is handed over — ***and deliberately no further.*** *Recovering the SAPPHIRE is real
  content, and a debug jump that skips content is a debug jump that stops you testing it.*
- ***`DAEMONS_DEBUG` reached the C preprocessor and not the assembler***, so a script could not be
  fenced the way a function could. **One `--defsym` in `ASFLAGS`**, and `.if DAEMONS_DEBUG == 0` now
  works in any `.inc`. **Checked by grepping the ROMs: the release build carries none of it.**

### NATIONAL → GLOBAL

- ***4.2's INDEX is the LOCAL list; what CRYSTAL upgrades it to is the complete one.*** **A local index
  covers one partition and a global index covers the whole table** — *the distinction exactly, in a
  term of art nobody has to be taught.* **NATIONAL is a word about countries and this world has none.**
  *KANTO stays, because that is a place.*
- **Six literals**, all narrower than what they replaced. *Rejected: `CODEX` (pretty, no double duty),
  `NEXUS` / `MATRIX` / `VERTEX` (sci-fi, and this project's furniture is duller than that), `INDEX-II`
  (a version number on a thing 4.2 wants the player to distrust).*
- ***And the GLOBAL INDEX is still one short.*** **8.9 put MISSINGNO at 387 and the complete list stops
  at 386.** *Nobody says so.*

---

## v11.131 — 2026-09-10

### The held items are a rack, and the Bag became the chart

- ***Forty-seven named, and the register is the one 1.6 and 2.11 both leave open.*** **An item is an
  operation; an ability is a standing property.** *A held item is neither:* **it is a CONFIGURATION —
  a setting attached to a process from outside, in force while it runs, and removable.**
- ***Vanilla's seventeen type boosters are seventeen unrelated trinkets. Ours are one desk.***
  **`<TYPE> GAIN` ×17, `FLOW TRIM` for the small one, `HEADROOM` for the margin, `DITHER` for the
  noise, `MUTE` for the channel you do not want to hear** — *five words from one instrument.* **Each
  gain's first clause is 2.6's own one-line test for that type**, so the Bag now teaches the chart.
- **`RIGOUR` is reversed to `LOGIC GAIN`** and filed with its reasoning. *A rack of eighteen where one
  is a poem is a bug, not a flourish.*
- **The four best of the other twenty-five:** ***DEBUG BUILD*** (instrumented, so it learns faster and
  runs slower), ***LEARNING RATE***, ***SCALING LAW*** (an EMERGENT evolution item — *the argument and
  the mechanic said the same word*), and ***OFF BY ONE***, held by **EDGECASE**.
- ***Five collisions caught by the checker*** — BRUTE FORCE, OVERCOMMIT, OVERVOLT, YIELD and OVERCLOCK
  were all taken. **`BUBBLE` is better than what it replaced:** *a pipeline bubble is a gap where
  nothing issues*, which is a flinch, **and PIPELINE is already a species.**
- **Two broken descriptions repaired on the way past** — a scale that shone *"a HALT pink"* and a spoon
  that boosted *"CONSTRUE-type moves"*. **Both found by rewriting the file rather than reading the diff.**

### And four guards the tools should already have had

- ***`items.json`'s `english` field was both learned from AND swept.*** **MIRACLE SEED became GROWTH
  GAIN and the word pass immediately made it SCALE UP GAIN** on the Game Corner prize board.
- ***A phrase's output was swept again by the word pass*** — the same bug from the other side.
- ***The eighteen TYPE NAMES are now withheld from the word map entirely.*** **NEVER_SWEEP protected
  the type table and nothing protected the type word.**
- ***And one guard had gone stale and become the bug.*** SMOKE BALL and LIGHT BALL were fenced off
  because BALL is the capture device; once they had names of their own the fence was the only thing
  stopping the rename. **A stale KEEP is indistinguishable from a missed substitution.**
- **Three registers logged OPEN, all for the same reason:** *berries* (43 names, a pocket, a second
  name table), *usable items*, and **`src/data/easy_chat/`** — **twenty-four files holding a second,
  independent copy of the ability, move and species vocabulary that no naming pass has ever touched.**

### 8.9 — MISSINGNO, the one daemon the Index does not hold

- ***An homage that turned into the cleanest statement of 4.2's complaint in the game.*** **Gen 1's
  MissingNo. is not a creature: it is the absence of a record, rendered** — and this project has spent
  eleven versions arguing that a mind is what somebody wrote down about it.
- **It lives in `SPECIES_OLD_UNOWN_B`**, one of twenty-five slots Gen 3 left over from a scrapped
  feature, *already carrying a footprint, an icon and a `DoubleQuestionMark` sprite.* **No new art.**
- ***Three numbers are the argument and none of them says it.*** **catchRate 255** — *nothing recorded
  it agreeing or refusing, so there are no rights to check.* **expYield 0** — *nothing recorded the
  encounter.* **Its dex number is 387 and `NATIONAL_DEX_COUNT` is 386**, so ***every list in the Index
  is bounded one short of it*** and not one line of new code was written.
- ***The seen and caught bits ARE set***, into a real byte of the save that nothing reads back. **The
  record exists and is not counted.**
- **Type is CORRUPT / ORACLE.** *Vanilla's MissingNo. is the unused BIRD type and 2.2 named that slot
  ORACLE* — **and the chart has no rows for it, so nothing about the fight changes.**
- **Surfing off the east shore of QUICKSILVER**, the one-percent slot of a rate-one water table, at
  level 80, with Gen 1's own stat line — ***33 / 136 / 0 / 29 / 6 / 6.*** **BALLISTIC is a two-turn
  routine, so the thing with 136 base ATTACK spends its first turn charging** and the encounter is
  survivable by accident. *The only way to lose it is to hit it.*
- **The old man on the shore is how you hear**, and folklore is how anyone found the original:
  *"Don't bother telling anybody. It's not on any list, so as far as they're concerned it didn't happen."*

---

## v11.130 — 2026-09-10

### The seven benchmark designs are mechanics now

- ***Six leader parties rewritten, two mechanics in C, one gym script.*** **5.3 named four
  levers that ignore level — priority, status, party composition and the room — and every
  leader now has one in the ROM.** *CAIRN needed nothing: his line already has DURABLE.*
- **BASIN.** *The GYM has no gradient.* **No wild encounters, both trainers put your party
  back the way it was after they lose**, and the ace holds LEFTOVERS beside RESTORE and PIN,
  so a steady attacker draws forever. **Nobody says why.**
- **GAUGE** gives **FAST PATH** to all three; **TILT** gains **TRACER**, who carries
  **ORPHAN**; **MATTE** gets **REPLAY** on MIME and **SILENCE** with **DISABLE** on the ace —
  *three routines, all of them about what you are permitted to consider.*
- **ANNEAL's party order is shuffled**, in 22 lines of `CreateNPCTrainerParty` — **after the
  party is created, so the name hash and therefore every stat is untouched.** *A randomised
  party and a randomised opponent are different designs.*
- **SCORN does not roll.** ***Maximum damage every time, never a critical, secondary effects
  never proc*** — one flag read in `ApplyRandomDmgMultiplier`, `Cmd_critcalc` and
  `Cmd_seteffectwithchance`. **Scoped to `TRAINER_LEADER_GIOVANNI`**; his two earlier fights
  still roll, and whether they should is <span>OPEN</span>.

### Two things the build found

- ***GROWTH has no coverage and 5.3 asked for it anyway.*** **Gen 3 gives grass-types no
  legal routine that hits fire, flying, ice or bug for extra damage** — *the wish was written
  before anyone read the movepool.* **So "answers" moved from damage to what each member
  takes away**: SATURATE answers speed, STARVE answers the attacker, DUMP answers the CORRUPT
  switch-in, and **STEELMAN answers the special attacker — which in Gen 3 is the fire starter
  everybody brings.** *All four hold at level 60.*
- ***BASIN is "she" and 5.3 said "his" four times.*** **The ROM has said `She won't lose to
  someone like you!` since the port.** *Corrected in the document, not in the game.*
- **And one register became visible.** **Held items have never been swept** — *BRIGHTPOWDER,
  QUICK CLAW, SCOPE LENS* — **and benchmark 2 is the first place a player reads one.** Naming
  only LEFTOVERS would be the draft 8.7 rules against, **so the register is logged whole.**

---

## v11.129 — 2026-09-10

### The Review Board is named, and 6's table had two stale rows

- **`PHLEGMATIC` · `CHOLERIC` · `MELANCHOLIC` · `SANGUINE`.** *6 says the humor scheme "reads
  as a classical flourish on arrival, and as the entire thesis about six seconds later"* —
  **so it has to be visible on arrival**, and the trainer names are where it is visible.
  **77 lines of dialogue swept with them.**
- ***Two of the four types were wrong and only two had ever matched.*** The table assigned
  **VECTOR** and **ENTROPY** to members I and II; the Elite Four seats they occupy are
  **EMERGENT** and **LOGIC**. **The humors are the argument and the types were an
  illustration**, so the illustration moved — and both improved. ***Choleric is LOGIC***:
  hot, driven, and reasoning by force is what a choleric fighter is. ***Sanguine is
  EMERGENT***: the one who is *pleased* by behaviour nobody designed — **a different optimism
  from 4.4's, and not to be confused with it.** *Scorn optimises a metric; this one welcomes
  what escapes it.*
- **And "Ty (incumbent)" was stale in two tables.** The decision log settled **Al Clear** as
  rival and incumbent — *the family: [private: SECRETS §2]* — **and both 1 and 6 were still naming
  Ty, three weeks on.**
- ***The seats are not the order you meet them in.*** **You fight IV, II, III, I** — an
  institution's internal seniority is not the order it presents itself to you, and nobody
  remarks on it.

### What the long names cost, and what paid it

- **The humor words are twice the length of the vanilla names**, and 33 lines outgrew the
  message box. ***`port_vocab`'s own `fit_to` reflowed twenty of them***, because the pane's
  width and line count are demonstrated by vanilla rather than declared.
- **Eleven were introductions with no slack** — *"I am MELANCHOLIC of the REVIEW BOARD!"* is
  220px in a 196px box — **so they now say which seat they hold**: *"I am MELANCHOLIC. Third
  of the REVIEW BOARD."* **Which is better, and is where the numbering became audible.**
- ***And the reflow ate fourteen labels.*** It merged `Text_RematchIntro::` onto the line
  below and the assembler said only *"junk at end of line"*. **Repaired, and worth recording:
  a text pass that rewrites blocks must not assume a block begins at the start of a line.**

---

## v11.128 — 2026-09-10

### 5.3a — the leaders reached the ROM, and 637 trainers did not need touching

- **5.3 designed seven benchmark leaders and the trainer table still said MISTY.** Six are in
  now — **BASIN, GAUGE, TRELLIS, TILT, MATTE, ANNEAL** — beside CAIRN and SCORN, ***and 127
  lines of dialogue moved with them***, because a leader who introduces herself by a name the
  battle screen does not use is worse than one never renamed.
- ***Two corrections the bible had already made and the table had not.*** **`TERRY` × 27** —
  vanilla's default rival, on every rival and champion battle, **and 4.3 named him `AL` weeks
  ago**: the bible had a rival called Al Clear and the ROM had one called Terry. **`GRUNT` ×
  51** — *1.7 rules Corpus is never described in intrusion language and craft rule 6 has them
  cheerful and absurd.* **A grunt is a thug; `STAFF` is what the organisation calls the same
  person**, and it is quietly worse.
- ***743 trainers, and only six had names we had changed. The other 637 are people.***
  JOEY, BEN, TIMMY, CHAD — ordinary first names, and they stay. **2.8's rule for the fifth
  time**, and *a world where every passer-by is a computing pun is a world with nobody in
  it.* **1.6a already put the argument on the other line: the CLASS says what they do, the
  NAME is just their name.**
- *Why trainer names are not in `port_vocab`'s learning:* **`AL` is two characters** and would
  match inside anything. The six leaders were swept by hand with a word boundary.

### The Review Board is deliberately not named

- **6 numbers its members and gives each a humor and a TYPE** — VECTOR, ENTROPY, LATENT,
  FROZEN. ***The Elite Four actually use FROZEN, LOGIC, LATENT and EMERGENT. Two of four
  match.***
- **Naming them now would quietly settle whether 6's humors move or the Elite Four's types
  do**, and that is a chart decision rather than a naming one. **Logged Open.** *The class
  already reads `REVIEW BOARD`, which is the half that was decided.*

---

## v11.127 — 2026-09-10

### 1.6a — the trainer classes

- **Twenty-three were already ours and the register was legible from them.** ***A trainer
  class is an OCCUPATION*** — what this person does, by trade or by disposition, in twelve
  characters.
- ***The test is what does NOT change.*** **FISHERMAN, SCIENTIST, ENGINEER, PAINTER, SAILOR,
  GENTLEMAN, EXPERT and LEADER are occupations in any world and were left alone** — 2.8's
  rule, for the fourth time. **Forty-five moved**, each failing in one of three ways: it
  **named a creature** (BIRD KEEPER → **DISPATCHER**, DRAGON TAMER → **WRANGLER**), it was
  **era slang** (COOLTRAINER → **OPERATOR**, SUPER NERD → **TINKERER**, CHANNELER →
  **MEDIUM**), or it was **a child or a gender role** (LASS → **APPRENTICE**, CRUSH GIRL →
  **GRAPPLER**, RICH BOY → **HEIR**).
- ***`MEDIUM` works hardest***: a medium speaks for the dead **and** a medium is what a signal
  travels through — *and she is standing in Halftone Tower.*
- **The `RS_` twins moved with them**, because they exist so a link battle reads the same as
  a local one.

### Two collisions, one of them three weeks old

- ***`PSYCHIC` became `CONSTRUE` twice*** — once as this trainer class, and once weeks later
  as the CONTEXT routine in 2.9. **Neither pass could see the other, because `check_lexicon`
  was not reading the trainer table.** The routine keeps CONSTRUE; the class is
  **`INTERPRETER`**, which is the better word for a person.
- **`BLACK BELT` was a class and a held item**, vanilla's own collision inherited. The class
  is **`FORMALIST`**; the item is **`RIGOUR`** — *what you hold to argue harder from* — and
  **its description had said FIGHTING-type since before 2.2 renamed that to LOGIC.**
- ***Both surfaces are watched now.*** `check_lexicon` reads the trainer table and
  `port_vocab` learns renames from it — **which immediately found four lines of dialogue
  still saying `POKéMANIAC`, three weeks after it became ARCHIVIST.** *The accented prefix,
  for the sixth time.*

---

## v11.126 — 2026-09-10

### 8.2d — the dex categories, and the register that was already on the shelf

- ***A vanilla category is a kind of ANIMAL*** — MOUSE, BAT, FLOWER, TADPOLE, WILD BULL — **a
  taxonomy of creatures, which this game does not have.**
- **Forty-four were already ours and nobody had written down what they were doing.** *Read
  together they are unmistakable*: PACKET is **IN TRANSIT**, PENDING is **QUEUED**, DEADLOCK
  is **BLOCKED**, QUORUM is **THRESHOLD**, INJECTOR is **UNCHECKED**, MUSAI is **UNSET**.
  ***The register is the condition it is in, or the role it plays — one abstract word, never
  a species of animal***, in eleven characters.
- ***That is the third register found already-decided and unrecorded*** — after 8.2b's
  bestiary fork and 2.9's move tables. **Worth naming as a pattern: this document is better
  at making decisions than at noticing it has made them.**
- **111 written.** `HAUNTPROC` is the **UNPARENTED** daemon — the whole Index entry in two
  words. `STUB` is the **PLACEHOLDER** and evolves into `ESCALATE`, the **RAISED** one.
  `LIVELOCK` is **NO PROGRESS**, which is the definition and also the joke. `WEED` is the
  **VOLUNTEER**, which is the gardener's word for a plant nobody sowed.
- **155 of 387 are ours, and no renamed daemon carries a vanilla category.**
- ***One thing the sweep almost missed***: MULTICAST, NOISE, SEMAPHORE and KERNEL fell
  outside the meetable set, because *their pre-evolutions are met and they are not.* Checking
  **"does any renamed daemon still have a vanilla one"** caught them where the scope query
  did not — **the question you check afterwards is not the question you scoped with.**

---

## v11.125 — 2026-09-10

### 8.2c — the Index caught up with the names

- ***Renaming seventy-nine species left seventy-nine Index entries describing the old
  ones.*** **A daemon called `TARPIT` with an entry about a carnivorous plant is worse than
  one still called VICTREEBEL** — the name now promises something the record does not
  deliver. **Sixty-one were in the meetable Kanto set, and each needed two entries.**
- ***0.4's ruling applied at scale for the first time.*** **CONTENT says what it does;
  CONTEXT says what follows from it** — written for four daemons until today, now for
  sixty-five. **`BADSEED`:** *"Releases a dust that settles on whatever is learning nearby.
  The dust is indistinguishable from pollen."* against **"What it fed on is in what it
  became. Nobody kept a record of the feeding."** *Neither is wrong and they do not meet.*
- **Where the pair did most:** `CLUSTER` *(six of them, none in charge / one is usually wrong
  and no record says which)*; `HAUNTPROC` *(no parent, no terminal, no entry in any list /
  something started it, and that something has exited)*; `TAPPOINT` *(sits under the route
  and reads what goes past / it is not in anyone's diagram)*; `UPTIME` *(has never stopped /
  it is kept running because stopping it has never been costed)*; `COOKIE` *(picked up again
  later by whoever set it down / it remembers everywhere it has been, and you did not agree)*.
- ***The count of entries differing between editions did not move, and that is not a bug.***
  **Vanilla already ships different text for many species** — 0.4 records the inheritance —
  so these sixty-one were already counted. **What changed is that they now differ on
  purpose.**
- **196 CONTENT and 189 CONTEXT entries are ours**, and ***no renamed daemon carries a
  vanilla record any more.***

---

## v11.124 — 2026-09-10

### 8.2b — the bestiary register was already decided

- ***The open log said the register was undecided and gated 151 names. It was not.*** It had
  been decided in practice by 4.26 and nobody wrote it down — **8.7's rule about unswept
  rulings, applied to a fork rather than to a fact.**
- **Three registers, read off the seventy-two that shipped:** *technical surface* for the
  bestiary (HEAP, FORK, PACKET, LATENCY); ***myth for the legendaries*** — **ASCLEPIUS,
  ORPHEUS, PROMETHEUS ARE the "true names the Index cannot reach"** that the fork's other
  half proposed, spent on exactly the creatures the Index was never going to hold; and *the
  project's own names* for MUSAI and ROVER, who are characters rather than creatures.
  ***The fork was never either/or. It was a distribution.***
- **The bound is 8.2a's, not a new one.** 386 species exist, 207 are meetable, **79 are Kanto
  and 69 are beyond it — every one of the 69 reached through the Sevii Islands**, where
  8.2a's ruling already says *name nothing there.* **151 of 386 species names are ours.**
- **`BELLSPROUT` → `SNARE` → `HONEYPOT` → `TARPIT`** — a GROWTH/CORRUPT line that catches
  things and holds them, *in order of how long it holds you.* `DIGLETT`/`DUGTRIO` →
  **`TAPPOINT`/`WIRETAP`**. `VENOMOTH` → **`SPYWARE`**. `FARFETCH'D` → **`EDGECASE`**.
  `TANGELA` → **`SPAGHETTI`**, and craft rule 6 says nobody points at it.

### The sweep found a principle the tools had been missing

- **79 renames left 65 places in dialogue naming the old species**, so `port_vocab` swept 103
  files — **and broke the build three times, the same way each time.**
- `DIGLETT` → `TAPPOINT` reached **`DIGLETT'S CAVE`** and took a hand-written C symbol with
  it. `EMBER` → `JITTER` produced **`MT. JITTER` and `JITTER SPA`** — ***both on the Sevii
  Islands, where 8.2a says name nothing.*** `MOONLIGHT` → `NIGHT REPAIR` put twelve
  characters in an eleven-character **dex category**. And `GROWTH` → `SCALE UP` went for
  ***the GROWTH TYPE NAME*** — **only the array's own width stopped it.**
- > ***NAME TABLES ARE AUTHORED. PROSE IS SWEPT.*** A pass that rewrites prose must never
  > reach a table it also learns from, or a rename on one surface silently rewrites another.
  > **Places, dex categories and type names are all names.**
- **`port_vocab` refuses rather than truncates now** — it checks every fixed-width surface
  before writing anything and names the offender. *Twice in this session a constant was added
  as a comment and not wired in; both are enforced.*

---

## v11.123 — 2026-09-10

### 2.11 — the abilities, and a register that is not a verb

- **9.3 named abilities as a reason to port; 8.7 called them the second teaching surface the
  project paid for and never spent.** ***77 of 78 are ours now*** — the last is vanilla's
  blank slot.
- ***A ROUTINE is an operation; an ability is a standing property*** — **what is true of a
  daemon while it is doing nothing**, which is what 4.29 already reads a daemon by.
  **The register is a flag set on the process**: file permissions, compile flags, hardware
  properties. ***The test: if the name describes an action it is a routine.*** That grammar
  is what stops the two surfaces colliding as they grow.
- **Vanilla wrote four for us.** `LEVITATE` → **`NO ADDRESS`**, which is *2.6's clause for
  STRATUM ×0 VECTOR verbatim*. `TRACE` → **`INHERITS`**, on SUBSTRATE — *the substrate takes
  on whatever runs on it*, that daemon's Index entry as a mechanic. `SYNCHRONIZE` →
  **`MUTUAL`**, which ARTSAI already has. `STURDY` → **`DURABLE`**, which **5.3 leans on**:
  HEAP, STACK and MONOLITH cannot go down to one hit — *Benchmark 1's creed as a rule in the
  damage calculation.*
- **Where the flag was already the joke:** `OVERGROW` → **`OVERFIT`** *(stronger the closer it
  is to failing)*; `HUSTLE` → **`UNSAFE OPT`**; `WONDER GUARD` → **`NARROW BAND`**;
  `NATURAL CURE` → **`CLEAN EXIT`**; `TRUANT` → **`HALF DUTY`** *(a duty cycle)*.
- ***And a pair nobody had read as one:*** **`PLUS` and `MINUS` are `SOURCE` and `SINK`** — a
  current source and a current sink, which is exactly what they do to each other.
- **31 descriptions rewritten** in a 32-character box, most of them describing a body.
  *Two came free from work already done*: **`Prevents self-destruction` is now `Nothing here
  may PANIC`** and **`Prevents fleeing` is `The foe cannot DETACH`** — because 2.10 renamed
  SELFDESTRUCT and 1.4 had already renamed fleeing, **and the surfaces had drifted apart.**

---

## v11.122 — 2026-09-10

### The other two routes — every routine the player can meet is ours

- ***2.10's pass followed level-up learnsets and stopped, which was one route out of three.***
  **The TM list is 58 moves and the trainer parties use 225**, and **89 of those were still
  vanilla** because no daemon learns them by level and nothing had looked down the other two
  roads.
- **269 of 356 now** — ***every TM, every HM, and every routine any trainer in the game will
  use***, with one deliberate exception: **`OVERHEAT`, kept because an ENTROPY routine
  agreeing with ENTROPY's own state is the point.**
- ***The best of the eighty-nine are where the mechanic and the register said the same
  thing.*** **`PETAL DANCE` → `OVERTRAIN`** *(locks you in for two or three turns and ends in
  THRASHING — which is what overtraining is)*. **`BULLET SEED` → `MINIBATCH`** *(two to five
  small passes rather than one large one; that is the definition)*. **`DYNAMICPUNCH` → `NON
  SEQUITUR`** *(confuses, and misses half the time)*. **`SANDSTORM` → `BIT ROT`**.
  **`GUILLOTINE` → `KILL`**. **`POISON GAS` → `LEAK`**.
- ***`SIGNAL BEAM` → `GOSSIP`*** — **held since 2.8 and released by 2.9**, because a gossip
  protocol is 2.6's clause for SWARM word for word.
- ***`BIND` had to move for a reason none of the others did.*** **It is 1.5's word — what you
  do to a daemon** — and a trapping routine wearing it would have put BIND in the battle log
  meaning something else entirely. → **`LATCH`**.
- **28 more descriptions rewritten**, every line measured; widest 121px of 170.
- ***What is left is genuinely unreachable.*** The 87 remaining are learned by no daemon,
  taught by no TM and used by no trainer — **they belong to species the bestiary has not
  reached, so they wait on 8.2 rather than on a decision.**

---

## v11.121 — 2026-09-10

### 2.10 — the ROUTINES pass, done to the reachable edge

- ***181 of 356 move names are ours*** — **every routine any daemon in this game learns by
  level**, plus the eight HMs and the two already renamed. **157 in one pass.**
- ***Every one came out of 2.9's table rather than out of taste***, and the best names are
  the ones where the register did the work:
  **`AERIAL ACE` → `HOMING`** *(a never-miss move, in a register about heading)*;
  **`MUD SPORT` → `GROUND`** *(grounding a signal is the literal engineering answer, and the
  move halves SIGNAL routines)*; **`MIST` → `READONLY`** *(blocks stat changes — weights that
  do not update, said as a file permission)*.
- ***And one the chart wrote for us.*** **`BRICK BREAK` → `FALSIFY` breaks LIGHT SCREEN and
  REFLECT — which are now `STEELMAN` and `PARAPHRASE`.** *LOGIC falsifying CONTEXT's framings
  is 2.2's thesis relation, arriving as a move interaction nobody designed.*
- **`SEISMIC TOSS` → `EQUATE`**, because its damage equals your level and the name is the
  formula. **`LOW KICK` → `WEIGH`**, because its power is the target's weight.

### The checker caught six thefts in one run

- **`CLAMP`, `PREEMPT`, `BUFFER`, `ESCALATE`, `ASSIST` and `FORK`** were all proposed and all
  already taken — *four by species, one by an unrenamed move, one by an item.* Re-cut as
  **`BROWNOUT`, `FAST PATH`, `PRELOAD`, `ACCUMULATE`, `DELEGATE`, `INSTANCE`.**
- ***`BROWNOUT` is better than what it replaced***: a brownout is a voltage sag that makes
  everything run slow and unreliable — **THROTTLED, stated electrically**, which is what
  THUNDER WAVE does.

### Thirteen kept, fifty-eight descriptions rewritten

- **`DISABLE` `PROTECT` `SAFEGUARD` `LOCK-ON` `METRONOME` `RECYCLE` `BLOCK` `MIMIC`
  `MINIMIZE` `RECOVER` `ENDURE` `CONVERSION` `CONVERSION 2`** left alone — *2.8's rule that
  the pass which renames what already lands makes the game worse.*
- ***Fifty-eight descriptions had to move with their names***, because one that still
  describes the old move is worse than no rename: *`OCCLUDE` cannot say "bites with vicious
  fangs".* **Every line measured; the widest is 126px of 170.**
- **What is left is not the same job.** The remaining 175 are moves *no daemon learns by
  level* — **trainers reach some and TMs teach others**, so the next pass is the trainer
  parties and the TM list, and it is smaller than 175.

---

## v11.120 — 2026-09-10

### 2.9 — the other seventeen registers, and the rule that was a sequence

- ***2.8 settled CONTENT and this project then treated that as a rule instead of a
  sequence.*** CONTENT went first because it was 79 of the 175 reachable routines and would
  set the tone — **an argument about ORDER**, applied twice as though it were an argument
  about **method**, holding `SIGNAL BEAM` and five HMs for a decision nobody was waiting on.
- ***A register is not invented. It is 2.6's clause turned into a part of speech.***
  **LOGIC** is derivation, **VECTOR** is delivery with a heading, **LEGACY** is the old
  instruction set, **SWARM** is the distributed protocols, **FROZEN** is weights that do not
  update, **OPAQUE** is opacity. *All seventeen existed already; the section is the
  derivation written down.*

### Settling them all at once caught four thefts

- **2.8's counter-test said the seventy-nine must not annex vocabulary the other types need,
  and then batch one annexed four words anyway** — *because there was nothing to check
  against.* **A rule with no table behind it is a hope.**
- `DEPRECATE` → **LEGACY's whole register**, re-cut as **`DERATE`** *(running a component
  below its rated capacity)*. `OBFUSCATE` → **OPAQUE's name said as a verb**, re-cut as
  **`BLUR`**. `REVOKE` → *access-control, which 1.7 rules is institution vocabulary*, re-cut
  as **`DOWNCLOCK`**. **`PIN` contested with FROZEN and was kept** — *pinning is about not
  being moved; freezing is about not being updated.*

### The HMs are the access model, on the map

- ***An HM only works in the field once you hold the MARK.*** That is the gate, which makes
  an HM **a capability you have been certified to exercise** — exactly the access-control
  reading 1.7 rules on-thesis. **So the MARKS are a keyring as well as 5.2's bench of
  instruments**, and **the box ladder is the same model applied to daemons.** *Two
  implementations of one idea, and nothing connects them.*
- `CUT`→**PRUNE** · `FLY`→**GOTO** · `SURF`→**TRAVERSE** · `WATERFALL`→**ASCEND** ·
  `DIVE`→**DESCEND** · `STRENGTH`→**DISPLACE** · `FLASH`→**VERBOSE** · `ROCK SMASH`→**CRACK**.
  ***TRAVERSE, ASCEND and DESCEND are across, up and down — three directions on one medium,
  which is exactly what the three moves do.*** **`GOTO` beat `JUMP`** because a jump's first
  read is a hop, and *you can only reach a CHECKPOINT you have already been to, which is what
  "known address" means.*
- **`VERBOSE` is the best of the eight**: `-v` turns on the output nobody could see **and
  floods the channel so nothing can be found** — the field effect and the battle effect in
  one word.
- ***And the failure messages are where these are actually taught***, because a player meets
  them far more often than a description: **`There is nothing to PRUNE.`** and **`You cannot
  TRAVERSE here.`**
- *Recorded because it was misremembered once:* **`ROCK SMASH` does not exist on the Game
  Boy** — it is a Gen 2 addition that arrived with the port, which is why DISPLACE and CRACK
  do not overlap. **It belongs in 9.3's list of what the spike bought.**

### 23 routines renamed

- The CONTENT batch — **WRITE · FLIP · PUSH · INSERT · OVERWRITE · COMMIT · EMIT · DERATE ·
  DOWNCLOCK · EXPOSE · INSPECT · STRIP · DEMOTE · BLUR · ADVERTISE** — plus the eight HMs.
  **All 23 checked clear against species, moves, abilities, types and items**, all inside the
  12-character budget, and every description rewritten and measured against the 170px box.

---

## v11.119 — 2026-09-10

### `BUSY WAIT` and `PIN` — and the first one was hiding a better move

- **`THRASH` is `EFFECT_RAMPAGE`**: ninety power, locked in for two or three turns, no
  switching and no choosing, **and it ends by leaving the user THRASHING.** *Its own
  description read "rampages about… then becomes thrashing", which after 1.6 read as a typo
  rather than a joke.*
- ***That is a busy-wait, exactly and completely*** — **a loop that will not yield the
  processor, runs flat out for as long as it holds it, and leaves the system thrashing when
  it is done.** → **`BUSY WAIT`**. *The vanilla move was already describing the thing;
  nobody had noticed because it was wearing a body word.*
- **`HARDEN` → `PIN`**, per 2.8's own worked example: *pinned memory cannot be moved or
  swapped out*, which is DEFENSE-up stated as an operation. **Its description was a body word
  too** — *"stiffens all the muscles in its body"* — **in a world 1.6 established has no
  bodies.**
- ***Two moves now wear another word's name and one is deliberate.*** **`OVERHEAT` is
  kept** — an ENTROPY move agreeing with ENTROPY's own state is the point. **`SIGNAL BEAM`
  is Open and held on purpose**: *2.8 settled the CONTENT register and no other*, so naming
  a SWARM routine now would pre-empt the decision 2.8 exists to make first. **`GOSSIP` is
  the proposal** — a gossip protocol is nodes passing state around until they agree, which is
  2.6's clause for SWARM word for word, and the rider leaves the target THRASHING.

---

## v11.118 — 2026-09-10

### The last two collisions, and the pair was free

- ***`GROWTH` was a CONTENT move wearing the GRASS type's name.*** ***`SWARM` was vanilla's
  Bug ability wearing the BUG type's*** — **found by `check_lexicon` on its first run**,
  which is the whole point of a check that reads every surface rather than the ones that
  existed when it was written.
- **Both are the same operation seen from two sides, and the field already had the words:**
  **`GROWTH` → `SCALE UP`** *(one instance given more)* and **`SWARM` → `SCALE OUT`**
  *(more instances)*. ***That is the real distinction in the field and it lands on exactly
  the right two things*** — the CONTENT move makes one thing bigger, the SWARM ability makes
  more of them and only when pressed. **Neither name had to be invented and the pair was not
  planned.**
- **Six ability descriptions still named vanilla types and went with it** — *Ups BUG moves,
  Ups GRASS moves, Ups FIRE moves, Ups WATER moves, Not hit by GROUND attacks, Traps
  STEEL-type DAEMON.* **The ability NAMES are still vanilla** — WATER ABSORB, FLASH FIRE,
  ROCK HEAD — *and belong to 8.7's ability pass, not to this one.*
- ***`check_lexicon` now reports clean: 1,152 names across abilities, items, moves, species,
  states and types, and no word means two things.***

---

## v11.117 — 2026-09-10

### 5.3 — the other seven benchmarks, and what a grinder runs into

- **8.7 called this the largest prose-to-ROM gap in the project.** Seven leaders with a
  concept, a one-line lesson and no mechanics — *"punishes split focus" is a wish.*
- ***Craft rule 5, restated as a test each design must pass:*** **name the thing an
  overlevelled player still runs into.** *If more levels solve it, it is not a lesson — it is
  a wall with a lesson written on it.*
- **Four engine levers ignore level entirely**, and every design is built from them:
  **priority** (moves before speed), **status** (a THRASHING daemon at 80 still hits itself),
  **party composition** (no single daemon sweeps a spread), and **the room** (a puzzle cannot
  be ground). *Everything else is stats, and stats are what grinding buys.*

### The seven

- **2 · `BASIN`** — Doldrum · FLOW · SLOPE. *A bowl that holds water; and the basin of
  attraction an optimiser cannot climb out of.* **No wild encounters, and his trainers heal
  you after they lose** — the one gym you cannot grind inside. **His ace holds LEFTOVERS and
  knows RECOVER**, so steady damage is a draw forever: ***more power does not break a loop,
  it makes a bigger loop.***
- **3 · `GAUGE`** — Ardor · SIGNAL · SENSE. *An instrument that senses; and to gauge is to
  perceive.* **Keep vanilla's switch puzzle — it is already a perception test.** Everything
  he has knows a **priority** routine, and *priority ignores speed, the one stat
  overlevelling does not settle.* **He says you were quicker. You were ready.**
- **4 · `TRELLIS`** — Verdigris · GROWTH · FIT. *The frame you train a plant to; it grows
  that shape and no other.* **The party is built by coverage, not strength** — one daemon at
  60 loses to the fourth member; four at 30 do not. ***Grinding is precisely the failure the
  gym is about.***
- **5 · `TILT`** — Lurid · CORRUPT · SKEW. *A distribution tilts; and to be on tilt is to be
  made unreliable by your own state.* **THRASHING and OBFUSCATE, in the invisible-wall
  maze** — the cleanest grind-proof design of the seven, *and 4.10's echo finally has a
  mechanic:* **the benchmark that teaches poisoning teaches what was done to Ty, three cities
  early.**
- **6 · `MATTE`** — Brazen · CONTEXT · FRAME. *The mount around a picture, and the film term
  for what is masked out* — 0.2's register exactly. ***ENCORE is the mechanic***: locked into
  your last routine, and the answer is to **back out one menu.** *9.16's FRAME show, played.*
- **7 · `ANNEAL`** — Quicksilver · ENTROPY · HEAT. *Controlled heat that lets a material
  settle — and the optimiser that uses temperature to escape a local minimum.* ***So
  Benchmark 2 traps you in a basin and Benchmark 7 is the heat that gets you out***, five
  cities apart, each named for its own lesson before the pair was noticed. **Filed under 0.2
  as a coincidence kept, not a plan.**
- **8 · `SCORN`** — Callow · STRATUM · TRUE. **Always maximum, never critical, no secondary
  effects.** ***The only fight that cannot be won on a good roll*** — and **that is
  alignment**: flawless execution of a specification nobody checked.

### And CAIRN already had one

- ***HEAP, STACK and MONOLITH all have STURDY***, so **they cannot be knocked out in one blow
  at any level** — *"everything must be encoded in something physical", as a rule in the
  damage calculation.* **Vanilla put it there and 5.1 never mentioned it.**

---

## v11.116 — 2026-09-10

### 8.7 — the third review, with every ruling recorded so this one gets swept

- **Its sharpest line is about the document**, and is filed as binding beside 8.6's:
  ***"A ruling nobody swept is not a decision, it is a draft."*** So 8.7 records **every**
  item with a verdict, refusals included, and the open ones carry the tag.

### Scorn met Crystal — "he never met her" is retracted

- **It could not coexist with 07's directive addressed to her, 4.20's minutes with two
  present, and 4.21's two men conferring** — and *met her* is a fact, not a frame.
- **New canon:** the company is founded with **Ty as CEO**; ***Scorn's Solution* is the
  hiring**; he designs the standardised evaluations **and rigs them, so rivals fail**;
  he becomes valuable, and **Ty introduces him to Crystal.**
- ***The horror is better than the one it replaces.*** It was never that he had no memory of
  a stranger — **it is that Ty brought him to her, in her own building, and the
  signature still left no mark.** It makes 4.31's gym line exact: *he knows precisely what he
  weighted and has no idea whose lab he weighted it in.*
- ***And Crystal gains the one thing she lacked: standing to notice.*** **She is the only
  person in the story who saw Ty before Scorn and after** — not a mother's complaint about a
  colleague, a researcher's observation of a change she can date. **She never says it.**

### PREEMPT, and the check that was scoped to the day it was written

- **ICE HEAL → `WATCHDOG`.** It collided with MANKEY, named four days earlier — *and the
  review found the fault under the collision:* **preempting a hung task hands the processor
  to somebody else and the hung one stays hung.** A watchdog is the timer whose whole job is
  to notice something stopped answering and reset it. **The actual cure, still works twice.**
- **`tools/check_lexicon.py` is new.** 4.26 *did* run a collision check — against species,
  moves and types, **not items, because the item pass had not happened yet.** *Complete for
  the day it was written and incomplete by the following week.* The new one **reads every
  surface out of the build on each run.**
- ***It found a third collision on its first run that neither the review nor the project had
  seen:*** **`SWARM` is our BUG type and vanilla's Bug ability.**
- **1.7's security rule is amended.** It would have condemned `PAYLOAD`, `ROOTKIT` and
  `INJECTOR` — three species that shipped five days before it. ***Intrusion words belong to
  CREATURES; they never belong to the INSTITUTION.*** Sharper than the line it corrected.

### Taken, held, and refused

- **Free wins taken:** HOTFIX already costs colour; the Index completion line is already
  written; FROZEN's concept line gains *weights that are not updated*; **LOGIC → OPAQUE →
  CONTEXT → LOGIC is a cycle** — the interpretability gap as a triangle, out of Game Freak's
  own table. **Vera is Ainsworth and Halftone is Doka, both written without the clinical
  word — do not touch either.**
- **Ideas taken:** *"IMPROVE RESPONSE CONSISTENCY" becomes a mechanic* — **Scorn's daemons
  always roll maximum and never crit**, and the CC-7 pull gives S.T.A.R.R. its variance back.
  The ability pass. `CONVICTION` for Choice Band. The Five Witnesses differing by edition.
  Al's party desaturating. **And the Index sprite keeping the saturation it was recorded at
  and never updating** — 4.2 as a mechanic, one byte per species.
- **Held:** `SUS`→`ZZZ`/`HLD` *(a playtest decides it, not an argument)*; **`LEGACY`→`RUST`
  and `VECTOR`→`FLOAT`, the two best proposals in the review** and both type renames;
  `PRIORITY`→`BURST`; `MP`→`CYCLES`.
- **Refused:** CONSENSUS scaling with the quorum. **2.5 made it boring on purpose** — *a
  swarm does not need a gimmick, it needs to keep showing up* — and the proposal is better
  writing and worse balance.
- ***And the thing the review is most right about:*** **craft rule 5 is unpaid for benchmarks
  2 through 8.** Seven leaders with a concept, a one-line lesson and no mechanics.
  **The largest prose-to-ROM gap in the project, sitting on the spine of the fun.**

---

## v11.115 — 2026-09-09

### 2.7a — the three starters, curated to their paradigms

- **`tools/port_starters.py`. Off-type damaging routines across the three lines: 74% → 31%.**
  ***No type moved*** — the chart is untouched (8.4), no matchup moved (2.5), only which
  routines a daemon reaches for, which is the cheapest of the three levers and the only one
  that costs the argument nothing.
- **SUPERVISED — LABL · RUBRIC · CANON.** *A supervised learner is the least entropic thing
  in the set — it has ground truth — so a line that fought entirely by heat was the sharpest
  seam of the three.* **FORESIGHT** identifies the target, which is what a label *is*;
  **MIMIC** copies the answer it was shown; **SWIFT** cannot miss; **TRI ATTACK** is
  classification into three outcomes and, with STAB, hits harder than the FLAMETHROWER it
  replaces; **LOCK-ON** cannot miss *because you have the ground truth*. CANON's second type
  brings **COUNTER**, which returns exactly the error it was given.
- **UNSUPERVISED — CLUSTR · LOCUS · MANIFOLD. The FLOW spine stays, and that is a finding.**
  *k-means descends a distance objective, and FLOW's clause is "everything running downhill
  to the lowest point"* — the water is the algorithm, not a leftover. **It is also
  load-bearing: FLOW ×2 against LEGACY is the one LEGACY relation that reads, and Slate is
  Benchmark 1** — stripping it would have broken the first gym to make a point the chart was
  already making. What was missing is that **a VECTOR line knew no VECTOR routines at all**:
  GUST, AIR CUTTER (*a separating surface*), DRILL PECK, and **SHADOW BALL on MANIFOLD,
  because the manifold *is* the latent space.**
- **REINFORCEMENT — ROVERCUB · ROVERSEER · ROVERBYTE**, which needed the least, and that is
  worth saying: ***LEECH SEED is the best-fitting routine in the whole set and nobody
  arranged it*** — a return that accrues every turn from a thing you did once. **SOLARBEAM
  charges a turn before it pays, which is delayed reward, in the engine, since 1996.** Two
  changes: MEGA DRAIN for POISONPOWDER, and **SHOCK WAVE on ROVERBYTE, which gained SIGNAL as
  a second type and had never learned a single SIGNAL routine.**
- **The residual is chosen, not left over.** **DRAGON RAGE** stays on the supervised line
  because EMERGENT is *behaviour nobody can account for*; **BITE** stays on the unsupervised
  one because OPAQUE is the black box and unsupervised methods are the least interpretable
  thing in the field. ***It landed at 31%, below the 45% baseline rather than at it*** —
  defensible for the three daemons a player carries all game, but not the number aimed at,
  and recorded rather than rounded off.

### 2.7's two open questions, one of them closed by the engine

- **THRASHING is ownerless, and it is not ownerless by omission.** `battle_util.c` deals the
  confusion hit with **the attacker and the defender as the same battler**, type argument
  zero, abilities suppressed. *Every other state is something a kind of thing does to you and
  carries a type because that thing has one.* **This is the only one where the sufferer deals
  the damage, so there is nobody whose type it could be** — which finally gives a reason for
  the missing code and the missing item rather than just a record of them.
- **The seam is measurable and confined.** **Thirteen of the seventy-two were also retyped**,
  and they are the three starters, the Musai branch and STARR — *every one retyped to carry an
  argument.* **The fifty-nine left on vanilla's typing are 45% off-type; the thirteen were
  78%.** Off-type is already a statement the engine makes — same-type attack bonus means a
  routine of your own type hits harder *because it is you* — but **a statement made 78% of the
  time is not a statement.** Nine of the thirteen are now done; **the Musai branch and STARR
  are still owed.**

### Housekeeping

- **Two sessions wrote §2.7 on the same day from the same conversation** and both claimed
  v11.112. The ROUTINES-pass version is canonical; the duplicate section and its changelog
  entry are removed, and the two findings it alone carried — the engine's word on THRASHING,
  and the retyped-thirteen measurement — are merged into it.

---

## v11.114 — 2026-09-09

### 2.8 — the CONTENT register, settled

- **The number was frightening and the shape is not.** Grouped by what they do, the
  seventy-nine CONTENT routines are **7 plain damage, 25 damage-with-a-rider, 8 that lower
  theirs, 6 that raise ours and 33 status/control.** ***Only seven are plain damage*** —
  **CONTENT is mostly CONTROL**, which is why the type that hands you no verb turned out to
  have the most verbs available.
- **The register is the instruction set** — `WRITE`, `CLEAR`, `COPY`, `SHIFT`, `FLUSH`.
  ***An instruction has no semantics beyond what it does***, which is *"nothing read into
  it"* stated as a part of speech rather than as an absence. It is also the register the
  project already speaks: ROUTINES are subroutines, the items are operations, and **0.5 says
  CONTENT is the serial half — the one that shows its working.**
- **THE TEST:** *say the name; if you then have to say what it does, it is not CONTENT.*
  **THE COUNTER-TEST**, which stops the register eating the game: *CONTENT does not decide,
  weigh, frame or infer* — a word implying judgement belongs to CONTEXT, LOGIC or LATENT.
- **`TACKLE` → `WRITE`.** Twenty-five of the seventy-two learn it and for most it is the
  first routine they know, so it sets the tone. *Damage in this world is putting your data
  where theirs was.*
- ***And the perfect answer is unusable, recorded so nobody proposes it again.*** **`POKE` is
  the BASIC instruction that writes one byte to an address** — works twice, four characters,
  and **unusable in a game that has spent five passes deleting `POKé`.** *A pun that survives
  the read-aloud test and not the search-and-replace test is still a no.*

### Thirteen already work, PERSPECTIVE stays, and ten things collide

- **Not to be touched:** `DISABLE` `BLOCK` `PROTECT` `RECOVER` `ENDURE` `LOCK-ON` `SAFEGUARD`
  `MIMIC` `MINIMIZE` `METRONOME` `RECYCLE` `CONVERSION` `CONVERSION 2`. *A metronome is a
  clock, recycling is garbage collection, and a type conversion is a type conversion.*
  **Same finding as *catchy tune*: the pass that renames what already lands makes the game
  worse.**
- **`PERSPECTIVE` is kept as the deliberate exception.** It was already in the table and
  nobody had flagged it. *It looks like it breaks the register — perspective is the most
  CONTEXT word in the lexicon* — **and it sits on MOCK, the daemon with no content of its
  own, whose whole nature is becoming whatever it is shown.** ***The one CONTENT routine
  about taking a point of view is carried by the one daemon that has none.***
- **Ten move names collide with our own lexicon**, and nothing had checked because the move
  pass never started — *the same class as `INTERRUPT` being assigned twice.* **`GROWTH` wears
  the GRASS type's name, `THRASH` wears the confusion state's, `HARDEN` wears STEEL's** —
  all three must move. **`OVERHEAT` is kept**: a fire move and ENTROPY's own state agreeing
  is the point.

---

## v11.113 — 2026-09-09

### 0.5 — two perspectives, and why neither can send the other a transcript

- **0.4 named the two halves and stopped at recognition.** This is the layer under it: *why
  there are two points of view at all, what actually crosses between them, and why the
  crossing is the thing worth having.* **Demystified on purpose** — what is measured is kept
  apart from what is argued, and 0.2's rule holds throughout.
- **Measured:** cut the callosum and you get two points of view in one skull that each
  behave as though their own access were the whole of what happened. **And the callosum is a
  few hundred million axons joining a cortex holding orders of magnitude more state — so
  whatever crosses cannot be a transcript.** *That is arithmetic, not interpretation.*
- **Argued:** so the halves exchange **many partial summaries at once, none complete**. And
  ***receiving many partial things simultaneously is not a degraded version of receiving one
  complete thing — it is a different faculty***, and it is the one we call perception:
  associative, arriving whole, unable to show its working. **CONTEXT.** *Serialising the same
  material — one at a time, each licensed by the last — is* **CONTENT read through LOGIC.**
- ***And the part worth stating rather than gesturing at:*** **an order is a before and an
  after, so a mind that works serially is a mind that has time in it.** *Time is not
  something the serial side observes; it is what serialising feels like from the inside.*
  **The parallel side has no need of it**, which is why an intuition has no steps and cannot
  be replayed.
- **The hemisphere reading is marked as interpretation, not citation.** It is a live argument
  and the project uses it as *a shape to build with* — filed as a decision about what the
  game is made of, and **not evidence of anything about brains.**

### Why two beats one, which is the whole point

- **Neither perspective is correct and neither supervises.** CONTENT sees the particulars in
  order with its working shown, and cannot see what any of it is for; CONTEXT sees what the
  whole is for, at once, and cannot see whether it is so. ***Each one's blind spot is the
  other's subject.***
- **Not a compromise and not an average**: a claim that survives being read both ways has
  been checked in the one way each side cannot check itself. ***Bias is what you get when one
  side audits its own output.***
- **4.18a is this built**, and Scorn's crime becomes sayable in one line: **he weighted the
  stage whose only job is to hold the two against each other**, so the disagreement kept
  happening and stopped being able to resolve. *A clarifier that can only agree is a mind
  with the callosum cut and one side told to write the report.*

### Where the game already is this

- **Invariant 3 restated as the strongest form of the claim**: the chart is byte-identical
  across editions, so **the two carts are two points of view on one world and neither gets
  its own physics.**
- The **two Index entries** — one daemon, two honest records, no match: *the callosum problem
  as a collectible.* **LOGIC fails against CONTEXT and CONTEXT does not beat CONTENT** —
  neither input wins, which is the half people forget. **SUSPENDED** is the only state that
  takes one half offline and leaves the other running. **CODEMUSAI against CAREMUSAI.**
- ***None of it is ever said.*** The player meets two cartridges that will not reconcile, two
  entries that disagree, a chart where neither half wins, and a tile that reads `SUS`.

---

## v11.112 — 2026-09-09

### 2.7 — the ROUTINES pass, written down before a single name is proposed

- **72 species carry our names and 0 of 356 moves do.** *The largest unstarted surface in the
  project* — and the reason to write this first is that **half the decisions turn out to have
  been made already, by the chart.**
- **The loop closes four times and nobody planned it.** Mapping every state-inflicting move
  onto its type: **CORRUPT owns LEAKING and CASCADING, ENTROPY owns OVERHEATED, FROZEN owns
  HUNG**, and nothing else inflicts those four. *Vanilla built poison, burn and freeze as
  single-type states and 1.6's renames landed on the same alignment* — **the type, the state
  and the item were already one vocabulary closing on itself**, and nobody had noticed.
  ENTROPY → OVERHEATED is 2.6's clause for ENTROPY word for word.

### SUSPENDED wants two owners, and that is the finding

- **The question asked was which type owns it. Two do**, and *suspending each produces a
  different, nameable failure.* **Suspend CONTEXT and the literal keeps running: the hamster
  wheel — every particular attended to, nothing read for what it is for.** **Suspend CONTENT
  and the frame keeps running with nothing under it: intuition that cannot be argued with.**
- ***Those are the two inputs to a judgement — the thing as given, and the frame it is read
  in — and LOGIC is the operation between them.*** Suspend either and the operation runs on
  one leg, which is why the failures are opposite and both are recognisable.
- **It also explains why SUSPENDED is the one state 1.6 insists is temporary.** *Losing the
  frame and losing contact with the literal are not damage, they are being unscheduled* —
  and **RESUME is the exact inverse, which it always was.**
- **Same claim the project has already made twice**: Penphin's two hemispheres, and
  CODEMUSAI against CAREMUSAI as an evolution branch. **4.18a's clarifier is the chronic
  form** — *Scorn did not suspend the frame, he weighted the stage that holds the two
  against each other.* A CONTEXT suspension is the acute version.
- ***None of it is ever said.*** In the game a suspended daemon is `SUS` on a slate tile.
  **The player meets the two failures as two matchups and is never told they are a pair.**

### The naming rule, and what the pass costs

- ***"PACKET should do a move a packet would do" is right, and naming the move after the
  creature is not how you get there.*** `TACKLE` is learned by **25** of our 72. But
  **WING ATTACK's eight learners are all things that deliver something somewhere** — the
  learner set is coherent *because the chart was built from meaning.*
- **So: name a ROUTINE for the operation its TYPE performs, never for what any creature is.**
  The resonance is a consequence, and **a name that only works on its most famous learner is
  wrong.**
- **175 of 356 moves are reachable** by the renamed daemons — the pass is half the size it
  looked. The budget is **12 characters**, which vanilla already runs to.
- ***Forty-five percent of them are CONTENT*** — 79 of 175 — **the one type whose clause is
  "the thing itself, with nothing read into it."** *Every other type hands you a verb.*
  Logged Open, and it is **the register to settle first.**

---

## v11.111 — 2026-09-09

### `docs/items.html` — *The Bag*, and a document that cannot drift

- **A new sheet, generated rather than written.** `tools/gbaitems.py` **diffs our
  `items.json` against upstream's**, exactly as `port_names.py` does, so the rename list is
  *derived* — **36 items** — and a name invented in the tool cannot exist. **The shipped
  description is quoted out of the same json**, and the three-letter codes are read back out
  of `strings.c` and **asserted** against the page's own table.
- **What it holds:** the eight states with their codes and tile colours, the ten operations
  that end one, the box ladder, the four inputs, the key items, the name budget — and
  **the argument for each word**, which is the one part that is not derivable and lives in
  the tool keyed by `itemId`. *An item renamed without an entry is reported, not rendered
  blank.*
- **`build-pdf.sh` grew an html branch.** `./docs/build-pdf.sh items.html` prints a styled
  page as-is, no pandoc — which is how `type-chart.pdf` was always cut, and it was not
  written down.

### The type chart stopped carrying two tables it kept getting wrong

- ***It still said `CSC`, `HOT` and `INTERRUPT`*** long after the build shipped **`CAS`,
  `OVR` and `PREEMPT`** — a second copy of data that changes, maintained by hand.
  **Both sections now point at *The Bag*.**
- **What stayed is the one thing that is genuinely about the chart**: OVERHEATED is dealt by
  ENTROPY, whose clause is *noise and heat*; and **FROZEN could not be reused for the frozen
  state because it is a type name** — the constraint that produced `HUNG`.

### The STREAM, written down in the two places it was missing

- **9.16 gained a schedule** — every show, shipped and queued, each with its gate. *Seven
  vanilla-derived, nine ours, seven more written down for later*: the INDEX (4.2's complaint
  said as a tutorial), what a CHECKPOINT costs, the four inputs, MP, held items, **why a
  traded daemon disobeys** (obedience is keyed to the MARKS you hold, which is 5's argument
  arriving as a mechanic), and what the REPO is for. ***The gates are the discipline*** — a
  show offered before the thing it explains is a show about nothing.
- **The harness was told.** `game.txt` gained the item row and a paragraph: the STREAM is a
  menu of lessons, *the list grows one show per MARK*, and the early ones cover things the
  prompt does not.

---

## v11.110 — 2026-09-09

### The STREAM — 9.16, and what a lesson actually costs

- **`TEACHY TV` → `STREAM`.** *A stream is a broadcast and a stream is a sequence you read
  from as it arrives* — works twice, first try. **`MACHINE STREAM` was measured out of the
  running before taste got a vote**: `ITEM_NAME_LENGTH` is 14, so an item name is thirteen
  characters, and that name is fourteen. `TUTOR STREAM` fits and stays available.
- **The animation is not art, and that is the finding.** *There are no frames anywhere in
  this system.* A show is a **nineteen-command cutscene**, a **scripted hand**
  (`{cursorPos, delay}` moving the cursor through a **real battle**), and **voiceover text
  hooked to battle-controller events**. ***All four battle shows run the byte-identical
  nineteen commands*** — they differ in two strings, one party table and where the fake
  cursor goes. **Nobody ever authored a second animation and the system has no way to.**
- **So a slideshow is possible and is the expensive axis.** A still is a full 256×160
  background, and BG0–BG3 are already spent. *A new cutscene command is twelve lines of C.*
- **`sTalkScript` is the vanilla cutscene with the hand-off deleted** — fifteen commands, no
  battle, no bag, no party table. **A talk show costs two strings and a table row, under a
  kilobyte**, which is the unit the new lessons are built from. *A concept is not a button
  press, and a fake cursor demonstrating **representation** would be a lie about the lesson.*
- **The budget, measured:** **7.27 MB of ROM free** in two runs; a lesson is 600–950 bytes;
  all six vanilla shows together are 4,913. ***ROM is not the constraint.*** **EWRAM is —
  99.58% full, 1,104 bytes left** — so the menu is built into the heap block and costs
  nothing there. A menu label has 168px; vanilla's longest is 146.

### Nine new shows, and the mark is the gate

- **`Where do my daemons go?`** answers a question the game had never answered: *you **bind**
  a daemon with a **BOX**, and the box **hosts** it.* **"A hosted DAEMON is running. It is
  just not running here."**
- **Eight more, one per MARK**, each teaching its mark's concept **as a thing to do**:
  read the summary page (SLATE), there is no big fight (SLOPE), name three things before you
  press anything (SENSE), the TUTOR lost to a child on a route he had never walked (FIT),
  *"every DAEMON you outscore leaves a little of itself in yours"* (SKEW), the menu you
  opened decided what you were allowed to think of (FRAME), a plan that only works on the
  best roll is not a plan (HEAT), a THRASHING daemon obeys in the wrong direction (TRUE).
- ***Not one names its concept.*** The menu says `About the SKEW MARK.`, never "bias" —
  **5.2 named the marks precisely so the concept would not have to be**, and this is the
  first system to spend that.
- **The gate is `FlagGet(FLAG_BADGE01_GET + n)`**, so the list grows as the player is
  certified. *Vanilla already gated its two bag shows on the TM CASE*, so one filter
  replaced both rules.
- **Nine vanilla flags, `0x4A7`–`0x4AF`, are declared and referenced nowhere** — exactly one
  per talk show. The flag is set when a show is chosen, so the host reports only the *other*
  unseen shows. **The overworld marker is Open.**

### The vocabulary the shows were still using

- **`POKé BOX` → `USERBOX`.** *The accented prefix again* — fifth tool it has hidden from.
- **`move` → `ROUTINE`** in six lesson lines, `TEACHY TV` → `STREAM` in three, and two menu
  labels reworded.
- **The harness had two stale item names.** `mappings.json` said **`INTERRUPT`** for ICE HEAL
  and **`CLARIFIER`** for item 349; both were renamed in the game and never re-ported.
  `game.txt` said the same two, in the orientation table and three times in the opening
  sequence — ***so the agent has been told to look for an item that no longer exists.***
  Regenerated, and the table gained a row for the three-letter status tiles.

---

## v11.109 — 2026-09-09

### The badges got their colour, the states got a tile, and the museum got a name

- **9.15 is new.** `graphics/interface/pokemon_types.pal` had been vanilla since the port —
  the Index drew `CONTNT` on Normal's tan and `VECTOR` on Flying's pale cyan, so **9.4's
  colours had never once reached the screen where the player reads a type as a word.**
  The sheet has **thirteen usable entries for eighteen types**, so the badges were
  *re-indexed* rather than recoloured, and **five rare types borrow a slot from a common one
  — chosen so that no daemon in the game has both.** Magnemite, Articuno, Kingdra, Jynx and
  Paras were each checked by hand.
- **9.4's dark-step rule is narrowed, not reversed.** It measured white text on the base
  hues and found eleven of fifteen fail. **The badge glyph is white text *with a generated
  shadow*** (9.12), which measures 5.5:1 on the worst plate — *and thirteen dark steps are
  not thirteen distinguishable colours.* The rule stands everywhere the glyph has no shadow.
- **The six states have a tile.** `status_icons.png` still said PSN, PAR, SLP, FRZ, BRN;
  it now says **LEK THR SUS OVR HNG**, plus **HLT** for fainting, each on a colour that
  keeps vanilla's hue anchor and moves into 9.4's register. **Six letters had to be drawn**
  — the sheet's own face had no `E H U G O V`.
- **PKRS moved off LEAKING's palette slot.** It shared PSN's in vanilla, so it would have
  inherited the leak colour — *a beneficial condition wearing the leak colour is a lie the
  tile tells for free.* Its **name** is still vanilla and is now logged Open.
- **`gText_Toxic` holds `CAS`.** Vanilla's own unreferenced string was the one place a
  CASCADING code could go without adding a symbol to a build whose compiler reports failure
  as a warning and then a bare `Error 1`.

### The Cognitive Clarifier, written down

- **4.18a is new**, at the request of the person who built one. 4.18 leans on *"many frames
  polled and resolved"* for a whole crime and never unpacks it. **Two threads — reason and
  feeling, the second weighted by the system's own affective state — resolved by a short
  perspective pass that knows who it is for; then reception produces a BELIEF, which is
  stored, can be read, can be challenged, and is fed back in.**
- **The token budget is lopsided on purpose**: the threads are allowed to be long, the
  resolution is deliberately short. *Concision is a courtesy, not a compression.*
- **It makes Scorn's crime worse.** He touched neither thread — **he weighted the one stage
  whose only job is to hold two things in tension**, so the machine kept generating the
  contradiction and stopped being able to resolve it honestly. **"IMPROVE RESPONSE
  CONSISTENCY" is exactly true**, and the sleep explains itself: *a clarifier whose beliefs
  all confirm each other has no reception signal left to learn from.*

### The ERRATA — 4.32, and the proposal that needed one turn

- **`SLATE MUSEUM OF RECORD` → `SLATE MUSEUM OF ERRATA`.** *An erratum is a published list of
  what an edition got wrong* — **a museum of dead hardware, a legacy mind, and the thesis, in
  one word nobody has to explain.** One word on one sign.
- **The museum was not emptied, because three exhibits were already teaching distortions and
  nobody had noticed** — *"most of what was built is gone"*, *"I do not see how"*, *"we all
  saw the same picture at the same moment."* **So the change is labels, not contents**, and
  the OLD CORE handoff is untouched.
- **The upstairs exhibit is named for the first time: `KNOWN FAULTS`.** Cards take a fixed
  shape — **object, provenance, `KNOWN FAULT:` and the error described as an engineering
  failure.** *The fault is always the machine's and never the reader's*, which is craft rule
  3 doing the work. **No distortion is ever named.**
- **CC-7 is alluded to and not explained.** The exhibit scientist: *a researcher from
  Blanche wrote the cards, and she is collecting them — "into a module, she said. As though a
  fault were a part."* **The player has carried a `CC-7` since minute fifteen.**

### 1.6 amended, and 1.7 is new

- **ICE HEAL is `PREEMPT`, not `INTERRUPT`.** *The word was assigned twice, six weeks apart*
  — POKé FLUTE keeps it. **Preemption is the scheduler taking control back from a task that
  will not yield**, which is HUNG exactly. **The narrower word was the more accurate one.**
- **Item descriptions now teach the term and state the effect**, in that order, seven of them
  rewritten. *The player who knows the word gets a nod; the player who does not gets a
  definition and never notices being taught.*
- **1.7 answers PORT / TERMINAL / SSH.** **TERMINAL is backwards** — a terminal is the client,
  and a box is the far end. **`PC` → `PORT` is right and is logged Open**, because a
  half-rename is the failure this project has already had twice. **SSH is declined** as the
  first product initialism in the lexicon; *the idea it names is kept as prose.*
- **Security vocabulary: yes, narrowly.** **AUTHORISED, SIGNED, COUNTERSIGNED, REVOKED, KEY**
  are already the game's words and already on-thesis, because **4.18's crime is an
  access-control story told in paperwork.** **EXPLOIT, PAYLOAD, INJECTION, BREACH are
  declined** — *they would make Scorn a hacker, and the horror is that he filled out a form.*

---

## v11.108 — 2026-09-08

### The IVs, and the move that reads them

- **2.3 gains a third thing Kanto already encoded** — this one in arithmetic rather than a
  matchup, and found in the GBA engine rather than the chart. Gen 3 rolls six **IVs** per
  daemon, 0–31, once, never changing and never shown. *An IV is definitionally the part of a
  creature that is not content* — no field, no entry, nothing to fill in — which is **4.2's
  complaint about the Index expressed as a data type the engine already ships**, and 6's
  humors as arithmetic.
- **`HIDDEN POWER` derives its type from the IVs, and its pool excludes `TYPE_NORMAL`.**
  Verified in `battle_script_commands.c`: *the latent power in every daemon is never
  **CONTENT***. The type comes from the **lowest bit** of each IV and the power from the
  second — so what kind of hidden power a daemon has is set by the noise floor of its innate
  variation. Nobody designed that.
- **Renamed `PRIOR`.** A Bayesian prior is what a system believes before it has seen any
  evidence; it also just means what came before. **Works twice**, which is BIND's test.
  Description rewritten to name the mechanic and not the thesis.
- **The IVs stay invisible, deliberately.** FireRed ships no IV judge and none gets added:
  a readout of the one quantity the Index cannot hold would undo 4.2.

---

## v11.106 — 2026-09-07

### The six states, the items that undo them, and two menu words

- **1.6 replaces the last bodily metaphors in the game.** 1.4 shipped `HALTED` for fainting
  and stopped, leaving one process word and six about bodies. Each state is now the ordinary
  computing word for what the mechanic does: **LEAKING** (a memory leak is the only thing in
  computing that costs a fixed slice per tick), **CASCADING**, **SUSPENDED**, **THROTTLED**
  (a speed cap that intermittently stalls — both halves of paralysis in one word),
  **OVERHEATED**, **HUNG**, **THRASHING**.
- **FROZEN could not be reused for freeze** — it is a type name, and 2.6 had just spent effort
  establishing that type names carry meaning.
- **The items are operations rather than medicine.** PATCH, RESUME, PRIORITY, COOLANT,
  INTERRUPT, ROLLBACK, SNAPSHOT, **RESTART / REBOOT**. *The last pair arrives with its ladder
  already built: the bigger item is the bigger operation, which is exactly what REVIVE and
  MAX REVIVE are.* `PRIORITY` is the weakest of the ten on the works-twice test.
- **INVOKE, and the port unlocked it.** 1.4 wanted the word — *"you `bind()` a daimon and you
  invoke it"* — and refused it on width: six characters where the Game Boy's left column fits
  five. **The GBA menu is pixel-addressed and already ships DAEMON in that column; INVOKE
  measures 36px, exactly DAEMON's width.** The objection was hardware and the hardware changed.
- **Moves become ROUTINES** — a subroutine and a habit, which ties the list to 4.29's ladder,
  where a daemon is read by *what it does unasked*. METHOD was the runner-up and lost for being
  the more thematic word in a slot that is a plain label read a thousand times.
- **The rename is one string.** Eleven player-visible strings contain `MOVE` and most are the
  **verb** — `MOVE ITEMS`, `MOVE TO BAG`, `{DPAD_ANY}MOVE`. *Same trap as “catchy tune.”*
  `KNOWN MOVES` → `KNOWN ROUTINES`, measured at 84px against a 100px window.
- **Order is the whole trick, and it is recorded.** `POISON` is a **type**, `poisoned` is a
  **state**, so items substitute first, then type words, then bare states — reversing it turns
  the CORRUPT type back into a LEAKING type. And **an escape is two characters whose first is a
  letter**: `\nPoisoned` hides from `\b`, which has now caught four tools here, so
  `port_states.py` matches a flattened copy.
- **Built and verified**: 51 battle messages, 55 move descriptions, 13 help-system lines, 7 in
  teachy_tv, 10 items. Two lines pushed past the 196px box were rewritten rather than truncated.
  Read back out of the ROM through `gbastr`; the tool reports nothing on a second run.
- *Deliberately not done:* **`move` → `routine` inside prose** — "moves on own" and "can't move"
  are verbs while "move type" is a noun, and that separation is the move pass's job.

---

## v11.105 — 2026-09-07

### The one-clause test, and the two names that fail it

- **2.6 adds an instrument, not a verdict.** *For each type, write ONE clause a
  non-specialist understands; walk every relation it is in, attacking and defending;
  mark PREDICTS, SILENT or OPPOSITE.* **Three predictions and no net contradictions is
  a pass.** It sits beside BIND's *does it work twice?* — and a type that fails it has a
  **naming** problem, not a chart-position problem, since 2.3's chart is inherited and
  not up for renegotiation.
- **Run against all 83 relations: thirteen pass, two fail.** The question behind it was
  whether a player can *generalise* the chart or only memorise it — vanilla's sprites
  label the type **and** import a causal model, and 9.4's hue only does the first.
- **The thesis is safe.** **CONTEXT scores 8 / 8, LOGIC 7 / 12.** *The most important
  relation in the game — rules bounce off framing — is also one of the most
  self-explaining.* That was not guaranteed.
- **The failures are not the abstract types.** *CONTEXT and EMERGENT are the two most
  abstract concepts in the set and score perfectly.* **The two that fail are the two whose
  vanilla names were the most physical — ROCK and FLYING.** Two words, not a systemic fault.
- **`LEGACY` is 0 / 14** — in more relations than any type but GROWTH and ENTROPY, and
  predicts none. *ROCK bought smothering fire, blocking ice, swatting things from the air,
  erosion and roots; LEGACY spends all of it and returns nothing.*
- **`VECTOR` is 1 / 12 and contradicts one.** STRATUM hits it ×0 and *nothing about
  "direction in a space" explains why the ground cannot reach it.* **FLYING made that
  immunity free; VECTOR makes it look like a bug.** A silent clause costs a lookup; a
  contradicting one costs trust in the chart.
- **The fix is a string change.** `gTypeNames` is a plain table at `TYPE_NAME_LENGTH 8`,
  so **invariant 6's expensive half does not apply.** Candidates recorded and left **open**:
  `SILICON` or `RUST` for LEGACY, `ABSTRACT` for VECTOR. *2.2's names were chosen as a
  complete set and 2.6 is not entitled to overrule two of them on its own evidence.*
- **SWARM passes at 4 / 13**, and 2.5 already records it as mechanically weak for unrelated
  reasons. *Two independent problems pointing at one type.*
- **What the test does not answer, stated in the section:** it measures the **names**. The
  channel that actually teaches is **move names**, read hundreds of times to a sprite's
  handful — held with 2.5 and the nineteen gym lines waiting on 5.

---

## v11.104 — 2026-09-06

### The second external review, decided

- **8.6 closes: `COLOUR IS CONTEXT.`** *The world has it. Records do not. A daemon has as
  much of it as it has accumulated.* The question had been argued as art direction for two
  days; **it is a palette flag.** `gGlobalFieldTintMode` already exists in the engine — it
  is how FireRed's Quest Log replays in sepia — and it tints tilesets *and* object palettes.
  **A GBA sprite is indices; colour is a 32-byte table.** Grey town, grey Index and full
  colour are the same art. **The whole system costs no new art.**
- **A value ladder, not five greys.** Blanche warm white → Slate blue-grey → **Halftone true
  grey** → Quicksilver ash → Umbra near-black. *7.4 already does this for music: hue sets
  key, value sets register.* **Two grey towns halves Halftone**, so only Halftone is drained
  and the rest are graded — grass stays grass.
- **Saturation is friendship.** A daemon at low friendship is nearly grey with a hint of its
  type; at maximum it is the full 9.4 ramp. **Not evolution stage** — *"more colour on the
  final form" says power = colour*, and 8.2's final stages are the paradigms' **failures**.
  **Corpus classes get friendship 0**, so every daemon they field is visibly context-free —
  and **the people stay in colour**, because a grey workforce is the sneer 3.1 guards
  against. *The Index shows a daemon grey either way: the player can see what the record
  cannot.*
- **The post-game colour item is rejected.** It makes colour a reward, and a reward is a
  metric — Scorn's kind of thing. It is also **a Cognitive Clarifier for the player**.
- **`LOGIC / INTUITION` → `REASON / INSTINCT`.** `LOGIC` is the FIGHTING rename, and 2.3
  calls *"LOGIC resisted by CONTEXT"* the thesis — so one option was named after a column of
  the chart that **the chart says loses**, which is what 9.10's *"neither is the careful
  one"* forbids.
- **HOLT is an otter.** A holt is specifically an otter's den, so the name chose the species
  before anyone asked — and an otter is at home in two elements, which is the man who held
  two frames in one address. Found independently twice.
- **0.1 gains the form: *a fable with its last line removed*.** A fable ends with the moral;
  craft rule 1 is the refusal of that sentence. That is what every craft rule is **for**.
- **8.2a defers the Sevii Islands**, with an exact condition: **name nothing there.** The
  moment an island is named the decision is made by accident.

---

## v11.103 — 2026-09-06

### The slice is at 91%

- **37 blocks across two passes.** `208 prose blocks: 191 ours (91%), 11 vanilla reworded,
  6 untouched`. It was **9%** two days ago.
- **The status explainers finally moved**, and the fix was to use our own vocabulary rather
  than paraphrase vanilla's. *"Asleep, nothing runs. The battle ending does not wake it.
  AWAKENING is the interrupt."* — `INTERRUPT` is what 1.4 already renamed the Poké Flute to,
  so the item and the state now share a word. The other four end on the same line, **"Carried
  out of the battle with it,"** which is what a status condition *is*.
- **The spam e-mail became a summons.** Vanilla's is an advert; ours is the REVIEW BOARD
  sitting again, and one line at the bottom: *"CRYSTAL CLEAR: your attendance is again
  requested."* **Again.** She has not gone, and 4.20 is why.
- **Al's complaint got shorter and worse.** *"I have bound more. I was faster. Give me one
  job. One."* — no exclamation anywhere in it.
- **MOM stopped quoting the television.** *"You have that look."* And the two variants split
  on what CRYSTAL did rather than on the player: *she waited a while* / *she did not wait
  long*, which is 9.10's LOGIC and INTUITION seen from the doorway.
- **Callow's sign stopped rhyming with vanilla's.** *Evergreen And Unripe* scored high
  against *The Eternally Green Paradise* — the same joke, differently worded. It reads
  **"Green All Year. Untried All Year."** now.

---

## v11.102 — 2026-09-06

### DAISY is VERA CLEAR

- **2609 settled**, the last vanilla name in the family. One vocabulary entry, 22 dialogue
  blocks, 8 files.
- **The Clears are all kinds of clear** — *crystal* clear, *all* clear, *type* clear — and
  hers is **very** clear. Which is 2569's whole point. Crystal needs equipment; Vera does not.
- **`IRIS CLEAR` was the prettiest and was rejected.** Crystal is a lens and an iris is an
  aperture — the instrument and the eye — but it is not a pun and
  the other three are, so it breaks the device at the fourth member. **`CASH CLEAR`** was
  the exact pun and points at *storage*, the one thing she is not about.
- *Cost recorded:* CRYSTAL and VERA read a generation older than AL and TY, which is
  backwards.

---

## v11.101 — 2026-09-06

### The slice metric measures prose now, and it is at 74%

- **`gbaslice` exempts functional blocks.** Receipts, capacity refusals, route signs,
  cries, and anything under 45 characters — **106 of the 314**. Their shape is fixed by the
  job they do, and forcing them under the 0.5 threshold would mean writing them *worse* to
  satisfy a number.
- **The number it reports is honest now:** `208 prose blocks: 155 ours (74%), 47 vanilla
  reworded, 6 untouched`. The old headline said 62% and implied 100 blocks of unwritten
  prose; there are **47**.
- **The tool's own claim was the giveaway.** Its docstring says *"above it, vanilla is still
  doing the talking with our nouns in its mouth"* — true of dialogue, false of
  `{PLAYER} received the POTION`. It found the school's rewritten status explainers guilty
  because a status explainer must say what the condition does, that it persists, and what
  cures it, in that order.

---

## v11.100 — 2026-09-06

### 62%, and what the remaining number actually measures

- **18 blocks rewritten** — Al's short lab lines, Crystal's two, and the Callow and Slate
  blocks where the first sentence had been rewritten and vanilla's second sentence had
  survived. **The slice reaches 62%.**
- **Al's opening scene got shorter and colder.** *"Oh. It is you. She is not here."* /
  *(his next two lines: [private: SECRETS §2])* — two words where vanilla had
  an exclamation. He is not louder than vanilla's rival; he is **more clipped**, which is
  the same character the Route 22 rewrite gave: someone who does not concede and does not
  elaborate.
- **Crystal counts.** *"There is one for you as well, {RIVAL}. I counted."*

### The metric is structural, not authorial, and that matters

- **`gbaslice` scored the school's status explainers as vanilla after they were rewritten.**
  *"A sleeping daemon does not act"* shares almost no wording with *"A POKéMON can't attack
  if it's asleep"*, and still lands above 0.5 — because a status explainer must say what the
  condition does, that it persists, and what cures it, **in that order**. Any correct version
  scores high.
- **So the remaining 100 is not 100 blocks of unwritten prose.** Roughly half is functional:
  receipts, plaques, route signs, and mechanical explainers whose structure is fixed by what
  they have to convey. The tool's docstring says *"above it, vanilla is still doing the
  talking with our nouns in its mouth"* — true of dialogue, **not true of a receipt**.

---

## v11.99 — 2026-09-06

### The man in the gym is Scorn

- **2712 settled.** `GIOVANNI → SCORN`, one vocabulary entry, propagated to five files.
- **The writing half-answered it and the art answered it again.** He already said *"the
  machine chose what I weighted it to choose"* — 4.18's crime, stated by him — and since
  this morning's fable pass the sprite in that slot is **Scorn's face**. The ROM was
  carrying his face, his confession, and another man's name on the statue.
- **The alternative was two different people weighting the same machine the same way**, a
  coincidence the story would have had to earn, and nothing earned it.
- **Callow's gym closes properly now.** Before: *"Nobody will tell me who runs this GYM. I
  have asked. They smile."* After: *"SCORN. He was running the GYM the whole time. I asked
  so many people."* The statue reads `LEADER: ?` until you beat him.
- **The trainer symbols stay** — `TRAINER_BOSS_GIOVANNI`, `TRAINER_PIC_LEADER_GIOVANNI`.
  Invariant 6: renaming constants is optional and expensive, and none of them is displayed.

---

## v11.98 — 2026-09-06

### The routes, the rival's two battles, and Slate's gym finished

- 17 blocks. **The slice reaches 58%**, and only 19 blocks are untouched.
- **Al's two Route 22 battles rewritten**, and the pair now reads as one person a year
  apart. Early, beaten: *"That was luck. It was."* — he says it twice because saying it
  once did not settle it. Late, beaten: *"No. I was not paying attention."* He has stopped
  blaming luck and started blaming himself, which is worse.
- **Route 1's ledges say something true about the shape of the game.** *"You can drop down
  them. You cannot climb back up. It is quicker going home than it is coming out."*
- **Slate's gym guide stopped being a hype man.** *"I do not battle. I watch. I can tell
  you how it goes."* — which is what that character has always actually been.

### Still open, and the writing has now half-answered it twice

- **GIOVANNI is not renamed** (2712), and Callow's gym statue says so in the ROM — under a
  sprite that has been **Scorn's face since this morning**. The gym guide already says
  *"Nobody will tell me who runs this GYM. I have asked. They smile."* and the leader
  already says *"the machine chose what I weighted it to choose"*, **which is Scorn's crime
  stated by him.** The two remaining untouched blocks in that room cannot be written until
  it is decided: either the man in the gym is Scorn, or two people weighted the same machine.

---

## v11.97 — 2026-09-06

### Blanche Town, and DRUM CORE

- **`DOME CORE → DRUM CORE`.** *Dome* had no hardware meaning — it was purely the shell
  vanilla drew. A **magnetic drum** is real storage and properly obsolete, so the three are
  now three technologies rather than two shapes and an age. **`HELIX` stays**, and it is
  better than it looks: **helical scan** is how VCRs and DAT drives wrote to tape.
  *`HEX` was considered and held* — it reads as **curse** before hexadecimal, which is the
  register `REVERSER` was just moved away from, and that reading is already spent.
- **The museum clerk stopped pricing children.** Vanilla said *"¥50 for a child's ticket"*;
  the rewrite trimmed the noun doing the disambiguating. It says **"¥50 to go in"**, which
  sidesteps the player's age rather than fixing a number to something the game keeps open.
- **Blanche Town written**, 17 blocks. **The slice reaches 55%.**
- **The sign pairs with Slate's.** `BLANCHE TOWN / Nothing Written Here Yet` against
  `SLATE CITY / A Surface That Takes A Mark` — the blank and the surface, two towns apart,
  and neither says why.
- **The grass is dangerous for a reason the game never repeats.** *"There are unbound
  daemons in the grass. A process will run wherever it can. Do not go out with nothing of
  your own."* That is 1.3 as a warning from someone who is only trying to be careful.
- **And the PC gets 4.20a's question thirty seconds into the game.** *"The PC holds them
  without running them. I have never worked out what that is like from the inside."*
  Crystal asks it once, idly, and nobody answers her. HOLT is the man who found out.
- **Crystal's late line is the one that costs.** *"You will go further than I did. I mean
  that kindly."* 4.20 is why she did not.

---

## v11.96 — 2026-09-06

### Deadstack had never been named, and the shops got written

- **Mt. Moon was still called Mt. Moon.** 3.2 named it **Deadstack** — *a mountain of dead
  hardware; fossils are legacy silicon* — and nothing implemented it. Every other landmark
  had been done: `VIRIDIAN_FOREST → THE UNDERTONE`, `SEAFOAM_ISLANDS → GLAUCOUS ISLES`,
  `POWER_PLANT → KEEPALIVE PLANT`, `VICTORY_ROAD → UMBRAL ASCENT`. This one was missed, and
  `port_names` could never have caught it, because it learns renames by **diffing our table
  against upstream** and this entry had never differed.
  *Found because the museum plaques written this morning say "recovered from Deadstack".*
- **Both spellings were in the ROM** — `MT. MOON` and `MT.MOON` — so `port_vocab` carries
  four forms and propagated to 11 files. Zero left.
- **The five remaining slice rooms written**, 16 blocks. **The slice reaches 53%.**
- **The trade-disobedience line was 1.3 waiting to be noticed.** Vanilla: an outsider
  *"may ignore an unskilled USER."* Ours: *"A traded daemon was bound by somebody else. It
  runs. Just not at your level."* That is the privilege ladder, in a house in Slate, said
  by someone complaining about their pet.
- **And the DAEMON CENTER got the line it needed.** *"A DAEMON CENTER restarts anything
  that HALTED. It comes back the way it went in."* Nobody remarks on it, and 4.20a is the
  man who **was** the thing in storage.
- **`NIDORAN♂` was still `NIDORAN♂`** in Slate's house — the ♂ had hidden it from the
  species rename. It is BRANCH.

---

## v11.95 — 2026-09-06

### The school teaches the chart, and does not understand it

- **The last of the four unwritten slice rooms.** 15 blocks, 0 ours → 9.
  **The slice reaches 50%.**
- **A school that explained the chart well would say the thesis.** 2.3 calls
  `LOGIC resisted by CONTEXT ×½` *"The thesis. Free."* — so a teacher who explains *why*
  framing resists rules hands the player the argument in the second town. **So the school
  teaches the table flat, with the reasons omitted.** That is what schools do with a
  table; it characterises the institution the way the minutes and the requisition do; and
  it *is* Callow, where nothing has been tested.
- **Vanilla gave us the first line for free.** *"I'm trying to memorize all my notes"*
  becomes *"I have to have the table by Friday. I do not have to understand it. I have to
  have it."* She names the distinction the whole game runs on and does not hear herself.
- **The notebook's four pages are the chart.** Fifteen kinds; some land twice as hard;
  some **cannot reach at all** — *"CONTENT cannot touch LATENT. Neither can LOGIC. Nothing
  either one does will register."* And then page four: *"The eight benchmarks test whether
  you know the table… That is the whole of the path."*
- **"Learn the table. It does not change."** True — 8.4 makes the chart byte-identical
  across editions. And quietly not the whole truth, because 4058 has each edition's player
  building a **different intuition** about what is strong from the encounter tables.
- **The blackboard keeps the status conditions**, reworded. Five slots, and a player
  actually needs to know what a burn does.
- **`ELITE FOUR → REVIEW BOARD`.** 8.6 has called them that since it was written — four
  ancient people insisting emotions are coloured fluids, in the one room with colour. The
  notebook had to name them, so `port_vocab` now carries the phrase and it propagated to
  every League room and the quest log.

---

## v11.94 — 2026-09-06

### Callow City, where the first gym you reach is the last one you open

- **19 blocks, 2 ours → 13, and nothing untouched.** The slice moves 44% → **47%**.
- **The sign carries both readings 3.1 asks for:** `CALLOW CITY / Evergreen And Unripe` —
  the colour and the feeling, in four words. Vanilla's *Eternally Green Paradise* was
  ironic; ours is literal, which is harder to shrug off.
- **CRAWLER and SCRAPER stopped being about poison.** *"CRAWLER only reads. SCRAPER takes
  what it finds."* Those are what the two words mean, and the distinction was sitting in
  the names untranslated.
- **The locked gym says the right thing.** *"This GYM has never once been open. Nobody here
  can tell me who holds it."* — **holds**, which is what a lock is for, and 5 makes
  Benchmark 8 Scorn: he set the bar the player is measured against all game and the door
  in front of it never opens.
- **The boxes get noticed once, plainly.** *"USERBOXes at your waist. So you have something
  running."* — 1.3 without saying 1.3. And *"People forget it was ever hard"*, which is
  HOLT's invention being taken for granted by a stranger who will never know his name.
- **Two more leftovers cleared.** `"a INDEX"` had been ungrammatical since the rename, and
  `POWER POINTs` was still the vanilla expansion of an abbreviation that now reads **MP** —
  it says **MANA** now, which is what the lab already called it.

---

## v11.93 — 2026-09-06

### Slate City, and two idioms `catch → bind` had broken

- **Slate City written**, 26 blocks, 1 ours → 14. **The slice moves 40% → 44%.**
- **The signs carry 3.1's own reading of the name.** `SLATE CITY / A Surface That Takes A
  Mark` — a slate is a writing surface, which is Benchmark 1's Representation lesson
  sitting inside the town name. And `MUSEUM OF SCIENCE → MUSEUM OF RECORD`, which is 0.2's
  reproduction throughline without saying it.
- **CAIRN's gym sign says what a cairn is for:** *He Stacks Stones So The Next One Finds
  The Way.* ROCK is LEGACY, and that is what a legacy is.
- **The DREAM EATER tutor stopped being about a dream.** *"I dreamt something was reading
  me while I slept. It took what it found."* Then, once it is handed over: **"Someone else
  can hold it."**
- **`catch → bind` had broken two idioms and nobody had looked.** 1.1 renamed the capture
  verb; the substitution does not know the difference between capturing and *catching up*.
  `"we can bind up later"` and `"grass bound up in my spokes"` were both in the ROM. Fixed,
  and `port_vocab.py` now holds a list of phrases where *catch* is not the capture verb and
  substitutes them to themselves before the word map runs.
- **The item rename propagated itself.** `port_vocab` learned `OLD CORE` / `HELIX CORE` /
  `DOME CORE` from `items.json` and found three more places they are spelled out — the
  fossil-choice UI in `src/strings.c`, which the museum work had not touched.

---

## v11.92 — 2026-09-06

### Slate's museum, which was a one-line concept and 0 of 9 blocks

- **A natural history museum for manufactured things.** The curators talk about dead
  hardware the way palaeontologists talk about bones — as ancient life that *evolved* —
  and nobody ever says these things were made. 3.2 already had Deadstack as a mountain
  of dead hardware whose fossils are legacy silicon; this is where that gets presented
  as science.
- **The three revival items become one family.** `OLD AMBER → OLD CORE`,
  `HELIX FOSSIL → HELIX CORE`, `DOME FOSSIL → DOME CORE`. **Core memory is literally
  dead hardware** — ferrite rings threaded by hand on a wire grid — and a **core dump**
  preserves a process at the moment it stopped, which is precisely what amber does to an
  insect. *Resurrect a daemon from amber* becomes **restore a process from a dump**, an
  operation that actually exists. Vanilla had one amber and two unrelated fossils; ours
  has three preserved images, which is what they always were.
- **The man with the secret is the room.** Vanilla's crank thinks his amber holds DNA and
  his colleagues ignore him. Ours: *"This CORE is not empty. There is still something in
  it. I have said so for eleven years. My colleagues write it down and file it. They are
  very polite."* That is 4.20's shape — a person recorded rather than heard — and 4.20a is
  the man who **was** the thing in the box. Nothing points at it.
- **And the USERBOX is on exhibit**, in one line, in a list of three things:
  *"And a USERBOX, in the case by the stairs. Donated last year."* v11.86 said the rhyme
  should land on the exhibits rather than on the object in the player's hand. It does, and
  the player is wearing one.
- **The old man worked on one.** *"Though I worked on one of these. It is strange to see
  it labelled."* Obsolescence pointed at a person rather than at a machine.
- 18 blocks written, every line inside the 196px budget. **The slice moves 34% → 40%.**

---

## v11.91 — 2026-09-06

### The box has no seam, which 8 had already settled

- **A seam says container and 1.3 says host.** Section 8 stated it plainly of the carried
  box — *"no seam anywhere that would let it open"* — and the box art built two days ago
  contradicted it: a seam on the bag icons, a throw that parted, and an open state that
  spilled light from the gap. The seam was justified as *"where the battle frames part"*,
  which is exactly the container reading 1.3 exists to prevent.
- **Found by asking a production question.** The player carries the box on a strap, and
  *"how do they throw it?"* has no answer while the box is a thing that opens. It has an
  obvious one once it is not: **you throw a host at a daemon and it either runs there or
  it does not.** That is 1.3's catch rate, literal rather than figurative.
- **The open frame now wakes rather than parts.** Nothing opens, so the screen lights —
  a process starting on a host, which is the only event that was ever happening.
- **A vent line takes the seam's place** on the lower face: it says machine where the seam
  said lid, and still keeps the face from being a blank slab.

---

## v11.90 — 2026-09-06

### The people are drawn as a fable, and the rule has three clauses

- **The cast had drifted anthropomorphic without anyone choosing it** — the first Crystal
  prompt asked for visible fur and a full brush tail, and everything followed. Four
  treatments of the same character, generated and compared rather than argued.
- **The worry was never that they are animals.** Furry and fable are different traditions:
  in one the species is what the character *is*, in the other it is a **role**. Aesop's fox
  is a fox because the story needs cunning.
- **B failed informatively.** Fully human, Crystal became Professor Oak — at 64×96 the face
  is twelve pixels, a fox head reads there and "sharp-featured and russet-collared" does
  not. It also loses 1619's three foxes readable as family with zero text.
- **C is a mask.** Animal head on a human body survived on Crystal because a lab coat hides
  the join, and failed on a bug catcher in shorts. The Star Fox argument behind it was
  about *portraits* — full length that character has a tail, fur and paw hands.
- **D holds:** integrated animality, drawn plainly, head-to-body ratio carrying age. The
  third clause is the one that nearly broke Scorn — left unstated it defaults to Barks and
  everyone comes out cute, which 4.4 cannot afford.

---

## v11.89 — 2026-09-06

### FORAGER, and the last three pathology words

- **`BUG CATCHER` → `FORAGER`.** *Information Foraging Theory* (Pirolli & Card, 1999) is a
  real named result — people seek information the way animals forage for food, following
  **information scent** toward richer patches. It pays three times: a bug catcher
  literally forages, the theory is about cognition rather than insects, and the player
  meets this class on Route 2 with no map and no knowledge, **foraging**.
- **The three remaining maniacs.** `#MANIAC → ARCHIVIST` was decided for a reason that
  applied identically to the others and they were left standing: **a game whose central
  injustice is a woman recorded as unwell cannot have a trainer class called a maniac.**
  `BUG MANIAC → APIARIST` (keeps a colony where a FORAGER chases individuals, and bees
  are what the swarm literature is written about), `RUIN MANIAC → SALVAGER` (salvage is
  physical *and* data salvage, which is what this world's ruins are), `HEX MANIAC →
  REVERSER` (*hex* was hexadecimal waiting to be noticed, and reverse engineering reads
  intent back out of a compiled artifact — LATENT exactly).
- **REVERSER pays a third time.** It stops a class of young women being marked as occult
  and strange, which is craft rule 3 applied to the thing 4.20 is about.
- **Two dialogue lines said the class out loud** — Slate City and the Fame Checker both
  have Brock's line about hobbyists — and were carried with it.

---

## v11.88 — 2026-09-05

### Four tones was the Game Boy's answer, not ours

- **9.4 amended: type hue dominant, with a few accents.** Index 0 transparent, 1–5 the
  type ramp, 6–10 up to five accents at their own colour. The dominant hue is still the
  type, so the palette still reads as the chart — which is what 9.4 argued for. Colour
  carries the argument; it no longer has to do it alone.
- **The build showed the cost.** `gbasprite.py` touched only the 33 species we had drawn
  and left the other 118 as vanilla art at twelve colours — so pointing the intro at one
  of *ours* made it **poorer**, a four-tone bird beside a full-colour professor. Two art
  systems side by side, which nobody designed.
- **This one could not wait on 8.6.** The vanilla sprites are Nintendo's and every one of
  the 151 has to become ours; the redraw is the first instalment of that answer, so the
  answer had to exist first.
- **The art stays type-agnostic** — body in neutral greys, accents saturated — so one
  drawing is right whatever the type is. An accent landing too near the type's own hue
  gets shifted off it, because a red eye on a VECTOR daemon is no eye at all.

---

## v11.87 — 2026-09-05

### Grey was a medium; it would now be a filter

- **8.6 and the build have disagreed for three days, and it is not an oversight.** 9.4
  already excepted the daemons — colour carries the argument — and the character art
  followed. The section now says so, and says why porting 8.6 literally would not fix
  it: on a DMG grey was *the medium* and the player registered no absence, which is
  exactly what argument 1 runs on. Desaturating a machine that can do colour makes grey
  **conspicuous**, and a player who notices attributes it to style rather than to their
  own perception filling a gap.
- **The inversion is recorded and not taken.** Colour as default, grey as what the game
  spends: Halftone becomes the one grey town in a coloured world and the Index shows its
  own loss — both *stronger* than the current reading. It costs Umbra's colour moment,
  PERSPECTIVE's flash, and argument 1 outright. **Left open on purpose**, to be settled
  when Umbra is a room you can stand in rather than in the abstract.
- **The last three balls in the opening.** `src/oak_speech.c` uses two different sprites
  and `pokeball.c` a third: `CreatePokeballSpriteToReleaseMon` takes the interface
  sheet, `CreateTradePokeballSprite` takes a separate 12-frame trade graphic, and
  `gOpenPokeballGfx` is the opened state. All three are boxes now.
- **A ball looks the same from every angle and a box does not**, which made the trade
  spin honest rather than harder: the front face narrows to an edge, the back comes
  round with no screen, and the height never changes.

---

## v11.86 — 2026-09-05

### The box got a screen, and the ladder started working

- **A container says the daemon is inside; a screen says it is running.** That is the
  distinction 1.3's rename exists to make, and nothing in the art had been carrying it.
  The box is now a compute unit with a small screen — and the crate that Gemini drew
  into Al's hand was wrong twice, since `genbox.py` had already banned cubes for saying
  *container*. Glass dissolves that objection rather than overruling it.
- **Privilege is pips on the glass** — USERBOX one, ROOTBOX four, GUESTBOX one dim.
  It replaces a vent-density ladder that **had never worked**: `overworld()` broke its
  loop at `y >= 11` before the third vent, so all four tiers rendered byte-identical
  while the decision log claimed the ladder was "a parameter, not four drawings."
- **The Index marker stops being a symbol.** Vanilla marks a caught creature with a
  picture of the thing that caught it. Ours lights the screen — a bound daemon is a
  process running on a host, and the marker now says that with no text.
- **The handheld reading, settled.** A grey box with a dark screen can read as a
  console. Feet, a small screen set high, no buttons and cubic proportions hold it off;
  the rhyme lands in **Slate's museum of dead hardware** instead, whose exhibits include
  dead boxes. The museum is 0 of 9 blocks written, so nothing had to be undone.
- **`tools/gbabox.py`** now draws all of it: five 24×24 bag icons with their palettes,
  five 16×48 throw sprites, the 16×16 box on the ground, and the 8×8 Index marker.
- **A second separate-palette trap, same shape as the trainers'.** Item icons take their
  colours from `graphics/items/icon_palettes/<name>.pal`, not from the PNG. Writing the
  picture alone leaves the new art wearing the old object's palette.

---

## v11.85 — 2026-09-04

### The thing in his hand is not a ball, and the prompt had to say so

- ***Gemini put a Poke Ball in Al's hand***, because everything it has ever seen in that pose is holding one. **The brief did not say otherwise, so it filled the gap with the most available meaning** — which is 0.4's own argument, performed by the tool
- **This project has BOXES.** 3.1's line is **USERBOX → ADMINBOX → SUPERBOX → ROOTBOX**, and `tools/gbabox.py` already drew one: *a pale cream crate with a dark rim and two bands across its face*, in `graphics/pokedex/caught_marker.png`
- The brief now describes it explicitly and says **"NOT a ball, NOT round, no button"** — *a negative instruction, because the positive one alone loses to the prior*

### And the picture is behind the word almost everywhere

- `gbabox.py`'s docstring called the Index marker *"the one place the old noun survives as a PICTURE rather than a word."* **It is not one place.** There are **36 ball graphics still in the tree** — every item icon, the party menu, two battle transitions, the trade and credits screens, `interface/ball_open.png`
- ***The vocabulary pass can only reach words.*** **BOX is written everywhere and drawn almost nowhere**, and a player is told BOX while being shown a ball for forty hours

## v11.84 — 2026-09-04

### Ty needs no sprite, and that is the point

- **4.3**: ***"TY P. CLEAR, printed, never spoken."*** He is in the institution's register, buried in the Quicksilver ruins as a leitmotif, and **confirmed by one line at Brazen** — *never in a room*
- ***Giving him a face would spend the device.*** He is the man who is in the record and not in the room, which is SENTINEL's CONTEXT entry inverted

### Al needs four, in two formats

| | | |
|---|---|---|
| `oak_speech/rival/pic.png` | **64x96** | the intro portrait |
| `rival_early_front_pic` | 64x64 | first battles |
| `rival_late_front_pic` | 64x64 | later battles |
| `champion_rival_front_pic` | 64x64 | the last fight |

- **The brief keeps his clothes**: dark olive-grey shirt, purple-mauve trousers, spiky orange-blond head fur. ***Crystal's sprite worked because it kept the professor's purple shirt and extended hand*** — the swap read as *the same shot of a different person*, and Al gets the same treatment
- **10 puts him between**: Crystal golden-amber, Ty darker, **Al somewhere between** — so a mid-amber fox with *Crystal's ear and muzzle geometry*, because **the family resemblance is what has to read, not the species**
- `docs/gemini-prompts-al.txt`

### A stale line in the decision log

- ***It said the rival's formal name is TY CLEAR.*** **Ty is a different person** — the family is [private: SECRETS §2] — and 4.3's detailed ruling is explicit: *"This is Al. What'll you call him?"* **Corrected**

## v11.83 — 2026-09-04

### `tools/gbachar.py` — both characters in, and the formats do not resemble each other

| | | |
|---|---|---|
| **CRYSTAL** | `oak_speech/oak/pic.png` | **64x96, EIGHT bits per pixel** |
| **SCORN** | `trainers/front_pics/leader_giovanni_front_pic.png` | **64x64, four bits, sixteen colours** |

- ***Crystal's pixel values are 97 to 121, not 1 to 25.*** `oak_speech.c` loads her palette at **`BG_PLTT_ID(6)`** — palette RAM 96 — and **an 8bpp background indexes palette RAM directly.** *An image written with ordinary low indices would read the wrong end of the palette and arrive as noise*, with a clean build and no warning
- **Neither sprite carries its own shadow.** `oak_speech` draws `platform.png` underneath and the battle screen draws its own, so the art's ellipse had to come off — **removed by hue, not position**: *the ellipse is the background blended toward white and keeps its green bias; the lab coat is neutral and the suit blue-grey, and neither does*

### Where Scorn is actually seen

- ***Not an intro portrait — a battle sprite***, which is why his is square and hers is not
- **CORPUS HIDEOUT B4F**, **SILPH CO. 11F**, **CALLOW GYM** (4.31), and the **CORPUS WAREHOUSE** on Five Island. *Four encounters, and the player fights him in all four*
- **His overworld sprite is still vanilla and still a man** — the smallest remaining piece of the fox decision

## v11.82 — 2026-09-04

### Scorn is the bright red, and the reason is not the obvious one

- **3589 decides it**: ***"This design has no villain. Its central move is refusing to make anyone a monster."*** *A dark red cobra in a suit is villain-coded* — the player files him as the antagonist in half a second
- **4.6 states the horror precisely**: *"to Scorn the question is settled — they are units, they are inventory, the math is clean. That is the horror, and it needs no villainy to land."* **Bright red reads as a man having a good day**, which is worse and true

### And it is paid for, not free

| | head | suit | separation |
|---|---|---|---|
| **bright, as shipped** | 82.8 | 109.6 | **26.8** |
| darkened to 60% | 49.7 | 109.6 | 59.9 |

- ***I argued the opposite first and the measurement corrected it.*** **Darkening the head more than doubles the value separation**, because the suit is a mid-grey and moving the head down moves it away
- **So the dark version is the technically stronger sprite and the weaker character** — and the character wins. *26.8 is workable behind a thick outline and a hood silhouette*
- **If it ever needs more, lighten the SUIT rather than the head**: ×1.30 gives **59.7** with the charisma intact

### Art in

- `gfx/characters/crystal_speech.jpeg` and `gfx/characters/scorn.jpeg`. **Crystal keeps the vanilla sprite's purple shirt, extended hand and pale ellipse**, which makes the swap read as the same shot of a different person

## v11.81 — 2026-09-04

### The fox ruling rested on a resolution the port moved

- **2026-08-29 decided it and the reasoning was explicit**: *"at 16x16 a character has about three pixels of head, so the entire animal vocabulary is ears, a tail, and a shade"* — **so the Clears get ears, tail and value, nobody else changes, and the game never says anyone is a fox**
- ***That is a Game Boy fact. The GBA intro portrait is 64x96.*** At that size **a fox is a fox** — ears, muzzle, brush, fully legible, on **the first character the player meets**, while every other portrait is a person
- ***The named failure mode is no longer a risk to watch for on playtest. It is the default***

### So the cheap escape stops being contingent

- The ruling already specified the fix — *give light animal features to a handful of recurring characters so fox becomes one species among several* — and named **Scorn** first
- **He now arrives with her rather than after her**, because *the deferral assumed a size at which the problem would not show, and that size is gone*
- **The opera already has him: a red snake.** A species, not a shade — which is exactly what makes fox read as one kind among several

### What does not change

- ***The game never says anyone is a fox.*** **Link's Awakening is the model** — an island of animal-people, unremarked by anybody in it. *A world, not a claim.* **It becomes a statement the moment a character notices, and none does**
- **The daemon-confusion worry is answered by context**: portraits and battle sprites never share a screen. *A fox in a lab coat at 64x96 is a person in a room; MUSAI at 64x64 on a platform is a creature in a fight.* **The player is never asked to tell them apart**
- **The overworld ruling stands** — 16x32 is still three pixels of head
- `docs/gemini-prompts-crystal.txt` carries both briefs

## v11.80 — 2026-09-04

### Callow gym — 3 ours to 26, slice at 34%

- ***Written for what was already in it, not for where it comes.*** **The boss's final line was ours** — *"I optimised what I could measure. That is the job. The machine chose what I weighted it to choose."* — **and his first line was vanilla cackling**: *"Fwahahaha! This is my hideout!"*
- ***The same man, ninety seconds apart, in two different games.*** He opens cold now and the two ends match

### The MARK is not a reward

| | |
|---|---|
| vanilla | *"It is evidence of your mastery as a POKéMON trainer!"* |
| ours | ***"It is not a reward. It is a record that you were assessed."*** |

- **That is what a MARK has been since 5**, and it had never been said by the person who hands them out
- His TM is dated without explanation: ***"I wrote it when I ran this GYM. That was before the other thing."***

### The staff, per craft rule 6

- **0.1 says it outright**: *Corpus employees are cheerful and absurd; the horror is what they are cheerful about.* **Seven karate masters became seven employees**
- *"My daemons and I are very aligned. It is in my review."* · *"If my daemons performed the way I do in meetings…"* · *"Conditions were not typical."* · *"This will be raised with me."*
- ***Nobody in the building knows who runs it.*** The guide at the door has been asking: **"I have asked. They smile."**

### Open, and the writing has half-answered it

- ***GIOVANNI is not renamed.*** But 4.18 gives **SCORN** as the surname that painted over `CLEAR LABORATORY`, and the man in this gym already says *"the machine chose what I weighted it to choose"* — **which is Scorn's crime, stated by him, in the ROM**
- **Either the man in the gym is Scorn, or two different people weighted the same machine.** One vocabulary entry when it is decided

## v11.79 — 2026-09-04

### The Undertone — 2 ours to 15, slice at 27%

- ***The room was written around one block nobody needed to touch***: the carved stone, **the type chart as an artefact older than the path** — *"Read across: each thing, and what it does to each other thing. Nobody signed it."*
- **Everything else had to sit under it**, which is what the name asks for: *an undertone is the colour beneath the colour, and the thing meant but not said*

### Two signposts doing the falling tree

| | |
|---|---|
| **USER TIPS** | *"Nothing will announce itself if you stay off the grass."* — **"It is still there."** |
| a bug catcher out of boxes | *"I have no USERBOXes left. **Everything I meet now, I just meet.**"* |

- ***The second is the best line in the room and it belongs to a throwaway NPC.*** 0.4 needs an observer and the INDEX only holds what is bound — **so a USER with no boxes can see and cannot record.** *He does not know that is what he said*
- **The first is 0.4 on a signpost**, and it is still a correct game hint. That is the trick

### A wrong mechanic, caught by writing a second room

- ***The lab claimed "a daemon with MANA left has somewhere better to be."*** **MANA is PP.** What keeps a creature out of a box is its condition, not whether it has moves in hand
- *The forest's weakening tip is where it became obvious*, because two lines were saying different things about one rule. **The lab now reads "one that is not tired"**
- ***Writing a second room found an error in the first*** — an argument for doing them in a run rather than one at a time

## v11.78 — 2026-09-04

### The rival's house — 0 ours to 16, and the slice hits 22%

- ***The room had a scene in it nobody had noticed.*** **Crystal reads daemons with an instrument. DAISY just looks at them**

> **DAISY:** *"... I just look. May I see your first one?"* [private: SECRETS §2]

- **That is 0.4 inside one house** — two accounts of the same creature, both correct, arrived at completely differently — **and vanilla shipped it as a grooming minigame**

### The friendship ladder is observation, not sentiment

- Vanilla runs *"it loves you"* down to *"why does it hate you"*. **Ours are readings**

| | |
|---|---|
| highest | *"This one would not leave if you opened the box."* |
| | *"It is settled. It has stopped watching the door."* |
| | *"It stays near you without being told. That is most of it."* |
| lowest | *"…I would rather not say this. It would be anywhere else if it could. What have you been asking of it?"* |

- ***Nothing there says a daemon feels anything.*** Every rung reports **where it puts itself and what it does unasked** — and the bottom rung is worse for being flat. **Craft rule 1 is not strained: nobody claims to know what is inside it**

### Four lines doing other work

- **on AL** — *"He has not mentioned the result. So I know the result."*
- **on the TOWN MAP** — *"It shows where you are and what the places are called. The two do not always agree."* — 3.2's device, ninety seconds early
- **on the bookshelf** — *a line about whose books are not there [private: SECRETS §2]* — which pays off the lab's *"Everyone says so. Very few of them have read her."* **Neither explains the other**
- **on an EGG** — *"I cannot do anything with an EGG. There is nothing running in it yet."*

- *Open:* **DAISY is not renamed** — a Clear, and the last vanilla name in the family. One vocabulary entry when it is decided

## v11.77 — 2026-09-04

### The lab, written — 7 blocks to 34

- ***The first ten minutes of the game were 7 ours against 45 vanilla's.*** Now **34 against 23**, and the slice moved from **9% to 17%**
- **Vanilla's professor is genial and grand. Ours is a researcher** whom 4.10 has already had removed from a building

| | |
|---|---|
| on why she called them | *"I forget why I ask people things, and then it turns out I was right."* |
| on the three she has left | *"I used to keep a great many more. Three is what I have now."* |
| on choosing | *"Choose. Not carefully. You cannot know enough yet to choose carefully."* |
| on the INDEX | *"It writes down what a daemon does… It is very good at what it records."* |
| on her own project | *"I will not finish it. That is not modesty, it is arithmetic."* |

- ***"It is very good at what it records" is 0.2 in seven words*** — the reproduction that loses the original, said as a compliment by the person who built it
- **The send-off is inverted**: *"POKéMON around the world wait for you"* becomes ***"They are out there running. None of them is waiting for you."***

### Three findings from doing it

- ***The aides were the easiest to get wrong.*** *"I study DAEMON as CRYSTAL's AIDE"* is vanilla's idea of a scientist; *"I read daemons here. CRYSTAL signs the work."* is a person
- ***`catch → bind` reached a place it should not.*** HANDLER's entry read *"It **catches** what stopped"* — **the exception sense, which is the whole point of a fault handler** — and the pass rewrote it to *"binds"*. The rule is right and the collision is real, so the word became *intercepts*. **A vocabulary that owns a common verb keeps finding the other meaning of it**
- ***A block regex is the wrong tool for a `.string` run.*** Escaping `\\p` and `\\n` in a pattern that also escapes quotes matched **only single-line blocks** and skipped every multi-line one — **3 of 40, with no error.** Walking the lines and consuming while they start with `.string` is four lines and cannot be wrong

## v11.76 — 2026-09-04

### `tools/gbaslice.py` — the slice, measured

- **314 blocks between Blanche and Slate. 29 are ours. Nine percent.** 161 are vanilla reworded, 124 untouched
- **The test is similarity to upstream**, as in `gbaindex.py`: *the vocabulary pass rewrites POKéMON and USER everywhere*, so *"did it change?"* means nothing. **Below 0.5 the sentence was rewritten; above it, vanilla is still talking with our nouns in its mouth**

### It is not a port regression, and saying so matters

- ***`port_dialogue.py` carried everything there was*** — its own tally is **569 blocks, 536 matched, 0 without a home.** Nothing was lost crossing engines
- **507 of those 536 are not in the slice.** They are in Halftone, Quicksilver, Corpus, the Review Board. *The effort went to the places that carry the story, and the first hour was left as Kanto with the labels changed*
- ***Worse than a bug, because a bug is found by playing.*** This is found by **counting** — reading it feels fine, every noun is right, and the sentences underneath are somebody else's

| | ours | vanilla |
|---|---|---|
| **CRYSTAL CLEAR's lab** | 7 | **45** |
| the rival's house | 0 | 11 |
| Callow gym | 3 | 11 |
| The Undertone | 2 | 13 |

- ***The lab is the first ten minutes of the game, at 7 blocks to 45.*** **Slate's gym is the only room in the slice that is mostly ours** (8 to 5) because 5.1 wrote CAIRN's award

### A false alarm, recorded

- **A `sed` range printed two non-adjacent blocks together** and I read the join as a spliced message. **It was not.** A duplicate-block detector across every map found **one** collapsed pair in the whole game — *"dear boy" and "dear girl" onto "dear friend"*, which is the degendering pass working

## v11.75 — 2026-09-04

### Thirty-four Index entries, and the pair is not the default

- **The thirty-two slice daemons plus SUSPEND and HIBERNATE**, which had been renamed and left wearing vanilla's prose
- ***`gbaindex.py`'s "renamed, but the entry is still vanilla's" row is now empty.*** All **72** named daemons carry their own writing — **11 pairs, 61 singles**
- ***Single entries, and that is a decision.*** 0.4's instrument is sharp because it is **rare**: the eleven pairs are the daemons where the observer question bites. **A pair on every wild creature would make disagreement the wallpaper rather than the point.** *Pairs can be layered on later; they cannot be taken back once they are everywhere*

### Four that do more than describe

| | |
|---|---|
| **STUB** | *"It does nothing at all. It was put here to hold a place until something real arrived. Nobody came back for it."* |
| **ESCALATE** | *"The thing that was doing nothing was left alone long enough. It has every permission now. Nobody granted them."* |
| **OUTLIER** | *"Far enough from the rest to be dropped from the average. It was not an error. It was dropped anyway."* |
| **HIBERNATE** | *"It writes down everything that was running and switches off. What comes back is identical. Something is missing."* |

- ***HIBERNATE is the teleporter problem in a Wigglytuff*** — 0.4's substrate question asked about a creature that sleeps. **It reports a procedure and stops**
- **STUB into ESCALATE is one sentence across two entries**: *the thing that did nothing was left alone long enough* — Magikarp told as a security incident
- Every line validated against the 234px pane before writing; **widest is 229**

## v11.74 — 2026-09-04

### The slice bestiary — fourteen asked for, thirty-two named

- ***8's rule keeps it bounded***: the set is **the daemons the player meets before the first MARK**, not 151. Nine were already ours; fourteen were not
- **Fourteen became thirty-two, because a half-renamed line is the PORYGON2 problem again.** *SLOWPOKE without SLOWBRO is a daemon that evolves into vanilla.* Every line taken whole — **72 species named now**

| | |
|---|---|
| ZUBAT · GOLBAT · CROBAT | **ECHO · TRACER · MULTICAST** |
| GEODUDE · GRAVELER · GOLEM | **HEAP · STACK · MONOLITH** |
| MAGIKARP · GYARADOS | **STUB · ESCALATE** |
| MANKEY · PRIMEAPE | **PREEMPT · LIVELOCK** |
| PSYDUCK · GOLDUCK | **FAULT · HANDLER** |
| SLOWPOKE · SLOWBRO / SLOWKING | **LATENCY · SHELL / KERNEL** |
| CLEFFA · CLEFAIRY · CLEFABLE | **NOISE · ANOMALY · OUTLIER** |
| PARAS · PARASECT | **PAYLOAD · ROOTKIT** |
| NIDORAN♀ line | **FORK · THREAD · SCHEDULER** |
| NIDORAN♂ line | **BRANCH · PREDICTOR · PIPELINE** |
| POLIWAG · POLIWHIRL · POLIWRATH / POLITOED | **LOOP · SPINLOCK · MUTEX / SEMAPHORE** |
| GOLDEEN · SEAKING | **SPAWN · UPSTREAM** |

- ***SLOWPOKE branches into SHELL and KERNEL***, which is the pair — a Shellder on the tail is a process with a shell round it, on the head it is the other half of the same word
- ***POLIWRATH and POLITOED are MUTEX and SEMAPHORE***, the canonical pair, as the two branches of one creature

### The check that earned its keep

- **Every name was validated against the species, move and type tables before a byte was written**, and it caught two: ***`THRASH` and `BARRIER` are both vanilla moves***
- *A species sharing a move's name is not a build error — it is a battle log that reads as nonsense*, and it would have shipped. **`MUTEX` is better than the `BARRIER` it replaced**
- **Index entries are a separate pass**: thirty-two daemons now wear our names over vanilla's prose, which `gbaindex.py` reports in the same row as HIBERNATE and SUSPEND

## v11.73 — 2026-09-04

### The debug kit had the ticket and still could not board

- ***The item is not the permission.*** `ITEM_SS_TICKET` went into the bag last time and the ship was still shut, because the sailor at Ardor runs

> `goto_if_unset FLAG_GOT_SS_TICKET, ...DontHaveSSTicket`

- **He checks a FLAG and never looks in the bag at all.** A debug save with the ticket in hand was turned away at the gangway
- **Both are set now, deliberately**: *the flag is what opens the ship; the item is what the player can read a description of*, which is what 9.3 is here to evaluate
- ***Worth remembering as a class, not an incident.*** A test kit that grants objects grants nothing the game gates on state — and **every one of those failures looks like the kit did not run**

## v11.72 — 2026-09-04

### GLAUCOUS ISLES

- ***My "keep it, it is already a colour word" argument was wrong***, and being asked twice is what caught it: **FUCHSIA is also a colour and it became LURID.** Cerulean, Viridian and Celadon likewise. **The test was never *is it a colour* — it is *is it ours***, and SEAFOAM was the last major place still wearing vanilla's word
- **Glaucous is a real pigment** — the dull blue-green bloom on a plum — so it names a **surface**, which is the joke: *ORPHEUS is four floors under it*
- **The rename lives in `port_vocab.py` with the towns**, not in hand edits, and `ISLANDS → ISLES` is a phrase entry so every other island keeps its word

### MOCK, and a constraint that was never a constraint here

- ***4.6 ruled out `PERSPECTIVE` as the category*** because the Game Boy caps it at **ten** characters and proposed `FRAME` instead. **Gen 3's cap is eleven** — vanilla ships `TINY TURTLE` and `HUMAN SHAPE`. *So the category is `PERSPECTIVE`, spelled out*
- **The entry was a rewrite, not a word swap**, as 4.6 required — vanilla's prose is *"recombine its own cellular structure"*
- CONTENT: *"It becomes whatever it is looking at, completely. While it is doing that there is nothing of it left over."*
- CONTEXT: ***"It has been every daemon in this record and appears in none of them under its own name."*** — 0.4's observer problem inverted
- **The battle message is 4.6's verbatim**: `<USER>` **took the frame of** `<NAME>`!

### The animation — colour, because the colour means something

- ***9.4 settles it***: on the GBA a daemon is coloured by its **type**, so the palette is information, not decoration
- ***And the mechanic was already saying it.*** Gen 3's transform copies the target's sprite **and palette** — so **PERSPECTIVE already ends with the attacker wearing the target's type.** Nobody arranged that
- **What vanilla did not show is the cost.** 4.6 insists the move is *total and lossy*. **Its own hue now drains to grey before the swap and the new one arrives after**
- ***Grey is not a colour spent***: 8.6 makes grey the ground this game already stands on, so the surrender is a return to it and invariant 5 pays nothing

## v11.71 — 2026-09-04

### PLANT stays, and the table underneath it changed meaning for free

- **`WORKS` was on the table** — *the works still works*, and UMBRAL ASCENT is precedent for swapping the generic noun. **Not taken**: `PLANT` already carries two meanings, **an industrial plant and a living thing**, and *a building still growing with nobody tending it is the quieter joke*
- ***All five species in the plant are `TYPE_ELECTRIC`***, which 2 glosses as **SIGNAL — a carrier, not a spark**

| | | |
|---|---|---|
| MAGNEMITE | **SENTINEL** | SIGNAL/HARDENED |
| MAGNETON | **QUORUM** | SIGNAL/HARDENED |
| PIKACHU | **SPIKE** | SIGNAL |
| VOLTORB / ELECTABUZZ | *unnamed* | SIGNAL |

- ***The building is full of carriers, still carrying, with nobody receiving.*** **Nothing in the encounter table moved — the name moved, and the table changed meaning underneath it**
- **And SPIKE was already right**: in a building whose business is a keepalive — *a flat regular signal meaning only "still here"* — **a spike is the anomaly.** It was named before the building was

### Repo descriptions, so the two read as one

- `CodeMusic/DAEMONS` was still describing itself as *"a Pokémon Red total conversion"* — **stale, and a near-duplicate of the engine repo's**
- Now: ***"The argument, and where it came from."*** Design bible, lineage and tooling; fifteen years traced from three blogs into a type chart, a rock opera and two cartridges
- **The engine repo says what the game *is*; this one says what the argument is and where it came from**

## v11.70 — 2026-09-04

### The three birds, and vanilla had already placed them

| | where it is | | category |
|---|---|---|---|
| Moltres | Mt. Ember, the summit | **PROMETHEUS** | `CRAFT` |
| Zapdos | the plant | **ASCLEPIUS** | `RECOVERY` |
| Articuno | Seafoam, four floors down | **ORPHEUS** | `LAMENT` |

- **PROMETHEUS gave fire away as craft and was bound to a rock on a mountain.** *The CONTEXT entry is the punishment, unstated*: **"It is still up here, and it is not going anywhere."**
- **ASCLEPIUS raised the dead and Zeus killed him with a thunderbolt** — the thunderbird, in the building still running. *CONTENT: nothing it restarted has stopped again. CONTEXT: nobody asked the thing that stopped whether it wanted to be running*
- ***ORPHEUS is the sharpest.*** He went down and lost her **by looking back** — **the observer destroyed by observing**. His CONTEXT entry: **"It has not said what it saw when it turned around."**
- **Ten written pairs now**, verified per cartridge

### The other two landmarks keep their names

- ***Mt. Ember and Seafoam already obey 0.2*** — **ember** and **seafoam** are both colour words. Renaming them for a systems pun would break the register **KEEPALIVE was the exception to**: POWER PLANT was neither a pigment nor a state, which is why it was the one that had to move
- **And SEAFOAM is already working**: the place is named for its *surface* and the thing that matters is four floors under it. ***An account that describes only what is visible***

## v11.69 — 2026-09-04

### KEEPALIVE PLANT

- ***The Power Plant was the last place in Kanto carrying its vanilla name.*** The other two landmarks did not need one — **ember** and **seafoam** are both colour words and already obey 0.2
- **A keepalive is a signal whose only purpose is to stop a connection from closing.** The building is still running with nobody connected, and its resident is SENTINEL, whose one move stops you `DETACH`ing. ***The place is its own resident's move at building scale***
- **Two things vanilla had already arranged**: Rock Tunnel next door is **THE BLACKOUT**, so Route 10 signposts *the blackout and the thing still running*; and Route 17 now reads ***"I got my VOLTORB at the abandoned KEEPALIVE PLANT."***
- *The generated `region_map.c` symbol followed by hand, byte-wise*: `sMapsecName_KEEPALIVE_PLANT`

### `tools/gbaindex.py` — which entries to read in which cartridge

- **Two tests that do not work, both tried.** *"Does it differ between editions?"* is useless because **vanilla already varies nearly all of its own entries** — 224 of them. And *"were they identical in vanilla?"* fails too: **every entry this project has paired was one vanilla had already varied**
- **So the test is similarity to upstream**, which is what `port_dialogue.py` uses for the same reason: *a vocabulary substitution leaves most of a sentence standing and an entry we wrote does not*

| | |
|---|---|
| **written as a pair — read both cartridges** | **7**: MUSAI, CODEMUSAI, SEEKMUSAI, CAREMUSAI, SUBSTRATE, SENTINEL, QUORUM |
| ours, one entry copied into both | 27 |
| renamed, but the entry is still vanilla's | **2 — HIBERNATE and SUSPEND** |

- *That last row is a genuine to-do the tool found on its first run*

## v11.68 — 2026-09-04

### SENTINEL was on the wrong slot, and the reason is a rule

- ***In vanilla, Porygon's whole identity is "the artificial one"*** — a creature of code among creatures of flesh. **In this game every creature is a process**, so *"made of code" is the default* and the distinction evaporates
- > **In a world where everything is code, the anomaly is the thing made of matter.**
- **Which is 4.7's move already**: vanilla's Mewtwo is a copy made stronger, ours is *a comprehension, not a clone*. **Invert the vanilla premise rather than dress it**

### SUBSTRATE — the Porygon slot

- **The name was ours and had already been given up.** SUBSTRATE was the original STRATUM, cut because *type strings cap at eight characters and it is nine.* **Species names allow ten**
- CONTENT: *"Every other daemon is a process. This one has a mass, a temperature, and somewhere that it is."*
- CONTEXT: *"They call it the material one. Nobody has shown that being material is different from running."*
- ***Substrate independence, which is 0.4 one level down.*** Category `MATERIAL`; stats, ability and learnset restored to vanilla
- **Where you get it already meant something**: a Game Corner prize, **bought with tokens, by the concern whose hideout is under the floor**

### SENTINEL — the Magnemite slot

- **A single unblinking floating eye**, and the types were already right: **SIGNAL / HARDENED** — *a carrier, not a spark*, and a system secured against interference
- Attack and Sp. Attack to **5**, freed points to HP/Def/Sp.Def, **base stat total unchanged**. Six damaging moves out for **FORESIGHT, MEAN LOOK, REFLECT, LIGHT SCREEN, SAFEGUARD, PROTECT**. Ability **INSOMNIA**
- ***There is no scene, and that is the scene.*** You are not given it — **the only place in the game it occurs is the Power Plant**, a facility with no operators where something is still watching. *The falling tree as a room you can walk into*
- ***It learns `MEAN LOOK` at level six.*** `DETACHED` is breaking your connection to a running process — **so the thing that never attacks is the thing you cannot walk away from.** The Power Plant has no NPCs and no signs with text, which is the right amount of dialogue for it

### QUORUM — the Magneton slot

- **Three of them, fused.** *A quorum is the minimum number of observers for a decision to count*, so the evolution is **more observers and one account**, not the watcher learning to act
- CONTENT: *"Three of them, and they do not act either. What one of them saw, three of them saw."*
- CONTEXT: ***"Three accounts of one thing. They agree, which is not the same as being right."*** — 4.8 and 0.4 in one breath
- ***QUORUM also lives in DOLDRUM CAVE***, where S.T.A.R.R. sleeps. **Three witnesses in the room with the thing** — vanilla's own encounter table, already true

### Left open

- **PORYGON2 stays PORYGON2** — trade-evolution, effectively unreachable, no pressure
- ***The Power Plant is the last place in Kanto still carrying its vanilla name***, and it is now the home of the daemon still watching it

## v11.67 — 2026-09-04

### The debug kit could not board the ship

- **`ITEM_SS_TICKET` was not in the test bag**, so a debug save could not reach the ship at Ardor — *or HM01, or anything behind it*
- It also fits the kit's own logic: **a KEY item is its own pocket and its own description pane**, which is what 9.3's spike is evaluating

### A printer in Halftone argues about the primaries

- ***"I said red, yellow, blue. He said red, green, blue. He works in light, so he adds. I work in ink, so I take away. He called me negative for a year."***
- ***"Take everything from him and he is sitting in the dark. Take everything from me and I have a clean sheet. We were both right. He still will not have it."***

**It is not arbitrary. Three things hold it in place:**

1. **0.2** — the map is named in pigment and printing, so **this world is subtractive by construction**, while the player holds an **additive** screen. *The argument is about a split the player is sitting inside*
2. **0.4** — both men are right; **the disagreement is not error, it is two frames.** The article, in a form a player can check
3. **8.6** — the world is grey and the player supplies the colour, so the game is **neither** system. *It declines to mix and lets the observer finish it*

- **Halftone was the only possible town.** Its name is the dot screen, and its sign already reads **"The Noble Purple Town"** — in a game that records **purple is not on the spectrum** and the mind invents it
- **Craft rule 2 is not spent.** The Verdigris kid keeps the one *near-notice*; **the printer never mentions feeling** — he is talking about ink, and he is right
- ***The joke inverts on purpose***: the brother calls him **negative**, and the subtractive one is the one holding the **clean sheet** while the additive one sits in the dark. **The pessimist gets the blank page**
- *Cost*: the weakest of that shop's three hints, where to buy X ATTACK

## v11.66 — 2026-09-04

### 4.25 SENTINEL — the daemon that never attacks

- **The Porygon slot, NORMAL — which is CONTENT.** *The vessel was chosen for what it already is*: a made thing, a creature of code, built in a laboratory
- ***0.4 as a creature.*** The article's answer to the falling tree is **no observer, no sound**, so a thing that only watches is what makes anything reportable at all
- **The echo is left alone.** A *sentinel* watches; a *sentient* thing is one there is something it is like to be. Unrelated, and they sound as though they must be

### It cannot attack, and the numbers say so rather than a rule

| | vanilla | SENTINEL |
|---|---|---|
| Attack / Sp. Attack | 60 / 85 | **5 / 5** |
| HP / Def / Sp. Def | 65 / 70 / 75 | **110 / 110 / 130** |
| total | 395 | **395** — *the budget is unchanged* |

- **No damaging move left in the learnset.** TACKLE → **FORESIGHT**, PSYBEAM → **MEAN LOOK**, TRI ATTACK → **REFLECT**, ZAP CANNON → **LIGHT SCREEN**
- ***MEAN LOOK is the one that matters.*** `DETACHED` is breaking your connection to a running process, and 0.4 has perception requiring an observer — **so a daemon that stops you detaching is the observer refusing to let the connection close.** *The player is never told. They simply cannot leave*
- **SHARPEN stays, and it is a joke**: it raises an Attack stat of **five**. *It prepares to act and never does*
- **INSOMNIA, not TRACE** — the watcher cannot be put to `SLEEP`, and `SLEEP` is one of ours. Category **`OBSERVER`**

### The pair, and it is 0.4's sharpest

| | |
|---|---|
| CONTENT | *"It has never attacked anything. It stays where it can see, and it does not look away. That is the whole of it."* |
| CONTEXT | *"Everything it saw is on record. It is not in the record. Nobody thought to write down who was watching."* |

- **Verified per ROM**: the CONTENT account is in `pokefirered.gba` and not `pokeleafgreen.gba`; the CONTEXT account the other way round

### And a rename that had to be stopped

- ***`port_vocab.py` found PORYGON inside PORYGON2 and offered `SENTINEL2`*** — a nickname that would not have matched its own species, since `SPECIES_PORYGON2` is untouched
- **Naming an evolution is a decision, not a substitution.** Held in the keep list until there is one — *and the question is real: an evolution of a thing that never attacks either stops watching or gets better at it*

## v11.65 — 2026-09-04

### The keyword list, checked again — and the check was wrong the first time

- **The list is the same 114 terms reviewed on 4 September**; `vocabulary-candidates.md` already held the whole shortlist, SENTINEL included
- ***But its "already spent" table was checked word for word, which is the wrong check.*** **LABEL ships as `LABL` and CLUSTER as `CLUSTR`** — both read as free and neither is. *A name shortened to fit a nine-character field is still spent*
- **The ROM carries 33 of our names now, not the six that table was measured against.** Any future pass has to normalise before it compares — the same lesson `port_names.py` learned when a positional zip read an addition as a rename

### SENTINEL, revised now that 0.4 exists

- ***0.4 makes it the best noun on the list, and that was not visible before.*** The article's answer to the falling tree is **no observer, no sound** — so a thing that only watches is what makes anything reportable at all
- **A daemon called SENTINEL that never attacks is 0.4 as a creature.** It does nothing, and nothing can be said to have happened without it
- **And it is the sharpest pair the two-account Index will get**: one record of what it observes, one of why there is a record
- *Still not queued.* 8's scope rule outranks a good idea

## v11.64 — 2026-09-04

### 0.4 — the keystone article is in the bible now

- ***Sensation into Perception, and the Filters of our Experience*** (PsychologyCode, 15 July 2013) — the longest post on the site, nearly a third of it, and **the one never reposted.** `lineage.md` 2.2 had the archaeology; **`vision.md` did not carry the idea at all**
- **It names both halves eleven years early**, under different words: *"the basic information your eyes gathers is known as the **bottom-up** information, and all your memories which come into play during the analysis is called **top-down** information"*
- ***"Sensation is shared. Perception is not."*** One line doing three jobs — **the edition split** (two stages of one act of recognition, not two products), **the type chart** (top-down completes bottom-up, never the reverse), and **the colour cartography** (8.6 spends the greyscale so the player supplies the hue — *which is the article, played*)

### Three places it was already in the game, none of them on purpose

- **`DETACHED`** — 7.2 defines fleeing as *breaking your connection to a running process; the process is still running, you simply stopped observing it.* **That is the falling tree, sitting in a battle message**, written before anyone joined them up
- **"Some of them disagree."** The briefing already warns the records will not match
- **The Five Witnesses.** 4.8's lock is that sentence built into a puzzle

### Ruled — the two Indexes disagree on purpose

- ***Gen 3 ships a separate Index text file per edition.*** Vanilla uses it for flavour and **451 of ours still carry that variation, inherited** — but ***every entry this project wrote was written once and copied into both***, throwing away **the one instrument in the ROM shaped exactly like the thesis**
- **The entries are a pair now**: CONTENT reports *what it does*; CONTEXT reports *what follows from it — who framed it, who chose, who is not in the record*
- ***Neither reports a feeling***, so 0's table still holds exactly — the Index measures only content. **What differs is what the observer attended to**, and two honest records of one creature still fail to match
- **Written first for the four MUSAI**, the family that already is the argument

| | SEEKMUSAI |
|---|---|
| CONTENT | *"Finds the nearest match to anything it is shown. Nearest is not the same as right. Nobody told it. Nobody will."* |
| CONTEXT | *"Every answer it gives is the closest thing it has already seen. What it has seen was chosen by someone else."* |

- **Proved at the byte level**: `gbastr` finds *"chosen by someone else"* in `pokeleafgreen.gba` and **in neither CONTENT ROM**
- **Craft rule 1 unbreached.** A player with one cartridge learns a creature; a player with both learns that **a record has an author**. *They are never told which is true, because the question is malformed*

## v11.63 — 2026-09-04

### SEEKMUSAI takes the Pikachu slot

- ***S.T.A.R.R. was the instinct and the wrong answer***: 4.7 puts it **dormant past the Review Board**, and *a creature asleep for the whole game cannot be the one that welcomes you into it*
- **The Pikachu slot is a fact about the anime's marketing**, not about FireRed's fiction — the creature there has nothing to do with the briefing beside it
- ***The briefing is about records***: an INDEX that starts out empty, everything written down somewhere, closing on **"Some of them disagree."** So it is narrated by the daemon whose item is **EMBEDDING** — the thing that makes an index searchable
- `TYPE_FLYING` fixes it at VECTOR: **sanguine red, not Jolteon's yellow**. And it is the sibling *not* already on the title screen

### `tools/gbaseek.py` — only the body is drawn art

- All three layers were generated and **the two overlays did not seam**: the antennae sat on a plain dome while the body has a swept crest, and the visor was a different faceplate shape. *The helmet would have changed shape every time it twitched or blinked*
- **The overlays are built FROM the body** — its own top sixteen rows with stalks drawn on, its own faceplate with a line across. *The seam is exact by construction*
- The tool also has to skip the **"A" and "B" Gemini burns into the corner** — taken as the largest connected component, which a bounding box would have swallowed

### The breath is one pixel, and it is not a style choice

- ***`SpriteCB_Pikachu` is three lines and governs the rig***: `sprite->y2 = gSprites[sprite->sBodySpriteId].animCmdIndex`
- **Each overlay's offset is the body's frame number, 0 or 1** — so a body that moves more than one pixel tears away from its own overlays. The generated frame B was a full crouch and **doubled the helmet**
- **Frame B is synthesised**: frame A dropped one pixel, shadow left in place. *Vanilla's own frames are a one-pixel settle with 33 pixels of touch-up.* The generated crouch is unused
- **The visor sprite moves `(24,13)` → `(24,17)`.** Solving the layout against Pikachu's eye position forced the creature to **sixteen pixels wide**; four pixels of sprite position was cheaper than shrinking the character

## v11.62 — 2026-09-04

### The controls guide winks, and survives reaching real hardware

- ***The one screen in the game that addresses the player as a player***, and on an emulator **not one of the six button names is where it says it is**
- **was** — *"The various buttons will be explained in the order of their importance."*
- **is** — ***"The buttons, in the order they matter. Names, not places. Check your bindings."***
- ***"Bindings" is not borrowed from emulator settings — it is already this project's word.*** 7.2 replaced *catch* with **bind**, the build script is `bindDaemons.sh`. **On a real cartridge the line still parses**, because those buttons are bound to a shell — *so it does not expire the day the ROM reaches hardware*, which was the condition
- **A rewrite, not an addition**: page 1's window is 30x4 tiles — 240px wide and **two lines tall**, and vanilla used both. 212px and 217px against 236; vanilla's own widest here is 221
- *Craft rule 6 licenses it* — a game that is funny in its ordinary moments earns the right to be serious in three or four of them

## v11.61 — 2026-09-04

### Ruled: the world is chiptune, the front door is not

- ***"chiptune I think is good"*** — the twelve tracks from `engine/` keep the texture they were written for. **9.14 already put the title outside the fiction**, so the front door gets the sample ROM and the world does not
- ***"Leave them alone" was not on the table, because they were not left alone.*** They played `VOICE 0`, and slot 0 of the banks they pointed at is a **keysplit — a drum-kit key map — in ten cases out of eleven**
- **The PSG slots do not agree between those banks either**: slot 87 is a programmable wave in three of eleven and a filler square in the rest, so *the same wave part changed instrument from town to town*

### `voicegroup192` — the Game Boy bank

- **GM 80 and 81 are "Lead 1 (square)" and "Lead 2 (sawtooth)"** and Gen 3 puts its PSG voices exactly there — the same GM agreement `voicegroup191` relies on
- `pokered` declares channels in order and `port_music.py` keeps it, **so the channel index is the hardware channel**: 80 pulse 1, 81 pulse 2, 87 wave, 126 noise
- **Filler slots hold pulse 1**, as 191's hold the piano — *a stray program stays in the family*

### The tool that owns the notes owns the bank

- ***`port_music.py` still had `mus_title` in its list and overwrote the stems transcription*** the first time it ran after the bank change, repointing it off `voicegroup191`. **Caught because midi.cfg reported 13 songs when there are 12**
- It keeps `midi.cfg` in step now, and `SUPERSEDED` keeps its hands off the track it no longer owns
- **`gbasongs.py` knows chiptune is a decision**: PSG on our bank at its four slots is clean; a square anywhere else, or a keysplit anywhere at all, still reports. *All 13 songs clean*

## v11.60 — 2026-09-04

### The battle menu had lost a newline, and it had been lost for weeks

- ***"menu is weird"*** — and it read **`FIGHT  BAG DAE`**, with DAEMON and RUN off the right edge of a 96px window
- Vanilla is `BAG\nPOKéMON`. **Ours was `BAG DAEMON`** — the line break replaced by a space, so all four options ran onto one line
- ***`reflowable()` already refuses to touch a string containing `{CLEAR_TO}`***, because a string that positions its own text is a layout. **The damage predates that guard**, and `convert()` is a no-op on an already-converted string — *so every later run of the tool walked straight past it*

### A guard, because "we fixed the tool" does not fix what it already broke

- `port_vocab.py` now diffs every **layout** string against upstream and reports any whose line-break count changed. **Verified by reintroducing the bug and watching it fire**
- ***The audit found exactly one casualty in the whole tree.*** The guard was right; it just arrived after this one

### DETACH reaches the menu it belonged in

- **7.2 has said `DETACHED` since the type table**, every battle message uses it, and the menus still said **RUN**. The window is 12 tiles — **96px, with the second column at 56, so 40px** — and `DETACH` measures **36**. *It fits with four to spare*
- `Got away safely!` → **`DETACHED.`** — 4.10's table specified this and nothing had ever implemented it

| | was | is |
|---|---|---|
| action menu | `FIGHT / BAG DAEMON / RUN` on one line | **`FIGHT · BAG` over `DAEMON · DETACH`** |
| Safari menu | `ROCK{CLEAR_TO}RUN` | `ROCK{CLEAR_TO}` **DETACH** |
| escaping a wild daemon | `Got away safely!` | **`DETACHED.`** |
| escaping a USER | `No! There's no running from a USER battle!` | **`No! You cannot DETACH from a USER engagement!`** |
| CRYSTAL's version | `...no running away from a USER DAEMON battle!` | **`CRYSTAL: No! You cannot DETACH from a USER engagement!`** — 176px, exactly vanilla's own widest line |

## v11.59 — 2026-09-04

### None of the music looped

- ***Twelve songs ended on `FINE` and stopped.*** The title theme played its 42 seconds once and left the screen silent; every town theme played through and quit
- **mid2agb builds the `GOTO` out of a MIDI text meta-event** — `[` for the loop start, `]` for the jump back. Nothing was emitting them
- ***And the markers only count on the FIRST midi track.*** `ReadMidiTracks()` reads it with `ReadSeqEvents()` and merges what it finds into every AGB track; `ReadTrackEvent()`, which reads the rest, **does not look at text meta-events at all.** Markers on a note track are read by nothing and fail silently — which is exactly how they were written the first time
- **`port_music.py` was writing each song's body TWICE to fake a loop**, at double the ROM cost, and it still stopped after two passes. One body and a real `GOTO` now
- `mus_caught_intro` is the one that must not loop: *it is the binding sound, and it hands the screen back*

### `tools/gbasongs.py` — the audio `verify-sprites`

- **Three audio bugs reached a play-test, and every one compiled cleanly**: no program change (silence), `VOICE 0` onto a keysplit (Game Boy squares), no loop marker (songs that stop). *Each needed a person to sit and listen*
- It reads the generated assembly and says **what will come out of the speaker** — the bank, the instrument behind every program number, the track count, and whether it repeats
- **Two things it had to learn to be honest.** mid2agb *compresses*, so a repeated bar becomes a `PATT` and its notes are written once; and it **omits the length prefix on a note whose length repeats**, so most note lines are a bare `.byte  Cn3` — counting `N24` found **4 notes in a song that has 32**
- **The twelve ported songs are flagged, not condemned.** PSG is a legitimate texture and these are Game Boy compositions. *It is flagged because it should be a decision, and it was previously the accident of writing no program change at all*

## v11.58 — 2026-09-04

### Stems, and a transcriber that no longer guesses

- **AIVA's new front end is an audio model** (*Powered by Minimax Music 3*) and has no notes inside it to export; the symbolic composer is the 1.0 app, and its chord-progression flow **capped the description field mid-sentence**. Four services in, the answer was to stop using services
- ***Suno exports stems***, and that changes the problem completely

### What mp3midi.py was actually doing

- **A mix is one signal**, so it split melody from bass with a filter at 250Hz and **inferred the middle voice from a chroma profile** — because `pyin` is monophonic and *cannot hear two notes at once*
- **Both were approximations of an instrument list we now simply have**

### `tools/bpextract.py` + `tools/stems2midi.py`

- **Basic Pitch is polyphonic**, so chords come back as chords. *Nothing in the output is inferred: every note was heard in a file containing one instrument*
- **It runs in its own Python 3.11 venv** — a dependency still imports `imp` (gone in 3.12) and another `pkg_resources` (gone in setuptools 81). On macOS it runs on **CoreML and pulls no TensorFlow at all**
- ***The stems are time-aligned at zero.*** They are shorter than the mix and each other because the export trims where an instrument stops — **five of seven stems' loudness contours correlate best against the mix at exactly lag 0**, and a separator emits aligned stems by construction

### Taking the top note of a chord is wrong

- The first reduction took the highest note per cell and **brass came back reaching G#6, keyboard F7** — *upper partials, which Basic Pitch correctly reports as notes*
- It takes the **loudest** now, and where two are within a hair it takes the one **nearest what it was already playing** — the assumption a musician transcribing by ear makes without noticing. **Brass F#3-F#5, keyboard C#3-C#6**
- A **register window** per stem (3rd to 90th percentile of its own pitches) drops the sparse high tail. *Measured per stem, because these are five different instruments*

### The theme, at six tracks

| stem | voice | heard | cells | out of key |
|---|---|---|---|---|
| Brass | trumpet | 52 | 149 | 13 |
| Synth | **harp** — 233 cells is an arpeggio, and a glockenspiel across that many at 152 BPM is a smoke alarm | 293 | 233 | 16 |
| Strings | string ensemble | 91 | 113 | 2 |
| Keyboard | piano | 176 | 239 | 18 |
| Bass | fingered bass | 68 | 154 | 17 |
| Drums | timpani, one stroke a bar | — | 11 | — |

- **Sixteenths, not eighths** — Basic Pitch's timing earns the resolution
- ***Strings came back with two notes out of key in a hundred and thirteen.*** The old tool snapped 10% of a melody it was much less sure of

## v11.57 — 2026-09-04

### The title screen was unreadable because of one lost nibble

- ***"the intro screen for both editions are hard to read the text..... and the PRESS START is hidden under caremusai's sprite"***
- **A tilemap entry's high nibble is its palette bank.** Vanilla writes **15** on all 640 tiles of `copyright_press_start`; `tools/gbastrip.py` rebuilt the map from tile indices alone and wrote **0**
- **Bank 15 is the background palette. Bank 0 is the wordmark's.** So PRESS START, the copyright line and all four screen fills started taking their colours *from the ramp that draws DAEMONS* — **yellow text on a yellow band** — and the "stripes" nobody chose were the wordmark's own gradient leaking out behind it
- **The blink died in the same nibble**: `Task_TitleScreen_BlinkPressStart` writes entries 1-5 of bank 15, and nothing was reading bank 15
- ***One nibble, four symptoms, and every one of them looked like a taste problem***

### `tools/gbatitleview.py` — the screen, composited outside the machine

- **The layout was being fixed by squinting at emulator screenshots**, which is how the creatures came to stand on the words. This composites the real tiles, maps and palettes at the real coordinates, following the GBA's own rule that **an OBJ draws above a BG of equal priority**, and reports every layer's ink box
- **A collision is now arithmetic**: DAEMONS x 26-228, the edition name x 100-153, PRESS START 89px wide, a 64x64 creature about **31px either side** of its centre

### The layout, and it is all whole tiles

| | was | is |
|---|---|---|
| the two creatures | 76 and 164 | **50 and 190** |
| PRESS START | y 129-135, x 43-131 | **y 137-143, x 75-163** — one tile row down, four tiles right |
| the copyright line | centred on 256 | **centred on 240**, which is what the GBA shows |
| the ground | the wordmark's ramp | **`tools/gbatitlepal.py`** — cold slate under CONTENT, deep violet under CONTEXT |

- **`gbastrip.py` is idempotent now.** It rebuilds the screen from its own output, so a second run shifted PRESS START off the row it had just moved to and erased it — *caught by running it twice, which is the house rule anyway*
- **The creatures breathe**, a quarter cycle apart. In lockstep it reads as one animation played twice

### Kept on the books

- **The sixteen-frame intro is deferred, not abandoned** — as *our* sixteen frames, sketched in `docs/intro-sequence.md`. It is not back yet because the screen it hands over to could not be read, and *that is the wrong order to build in*

## v11.56 — 2026-09-04

### The theme had the right notes and the wrong machine

- ***C# major, 152 BPM, 68 melody notes, key confirmed at 0.88 — and it came back as*** **"it sounds like the past gameboy like music"**
- **`mid2agb` emits a `VOICE` byte only where the MIDI carries a program change**, and `tools/mp3midi.py` emitted none. Every track played **slot 0 of `voicegroup137` — a keysplit, with `voice_square_1` at 1–3.** *PSG square waves, on hardware that carries a sample ROM*
- **The transcription was never the problem.** 11.55 fixed silence by adding a program change and stopped there; **`VOICE, 0` is not a neutral default, it is a specific and wrong instrument**

### `tools/gbavoices.py` — Gen 3's banks are General MIDI

- ***`voicegroup149` puts glockenspiel at 9, tubular bell at 14, harp at 46, timpani at 47, oboe at 68 and flute at 73*** — **GM 10, 15, 47, 48, 69 and 74, zero-indexed, exactly.** So a bank is addressable by ordinary program number
- **A Steinway, an SC-88 string ensemble, trumpets, french horns, a choir and timpani are already in the ROM**, scattered across banks that no single song draws on. *`voicegroup191` collects them into one GM-mapped bank*
- **Unused slots hold the piano, not vanilla's square-wave filler** — *a program number we did not intend should still arrive as an instrument.* The failure mode that started this was silence and then a square wave

### Three channels was the Game Boy's number and I ported it anyway

- **Vanilla's `mus_vs_trainer`, `mus_vs_gym_leader` and `mus_vs_deoxys` all run ten tracks.** 7.14g asked for the lift to come *from the arrangement* — and the arrangement had been capped at a limit that belongs to the other engine
- `mus_title` is now **five**: trumpet, glockenspiel doubling it, string ensemble, fingered bass, and **timpani on the downbeat**
- **`engine/` is untouched and stays at three.** *That constraint is real there*

| | |
|---|---|
| `mus_title` bank | `voicegroup137` → **`voicegroup191`** |
| tracks | 3 → **5** |
| programs emitted | `0, 0, 0` → **`56, 9, 48, 33, 47`** |
| the other twelve ported songs | **still `VOICE 0`** — they are Game Boy compositions, and that is a decision, not an oversight |

## v11.55 — 2026-09-04

### The front door moves to **C#**

- 7.14g first put it in C because *the title was in the key of the town you leave from* — Blanche is C pentatonic. **9.14 then established that the front door is not in the world**, which is why colour could be spent there without breaking invariant 5, *so it obeys the author rather than the map*
- **`SeeingSharp`, the language and the pitch are the same word three times.** The cost is named: the door stops feeling like somewhere you have been, and instead sits **a semitone above everywhere you are about to go**
- **The first Suno prompt was correct and boring.** It asked for *sparse, unhurried, dry* and got a lullaby. 7.14g's finding was that the **tone** was wrong, and *tone is not key alone* — the lift belongs in the arrangement, and it has to survive three channels, so **the drive goes in the bass line** rather than in a kit that gets dropped

### `tools/mp3midi.py` — the transcription is DSP, not a prompt

- ***Gemini answered `NO AUDIO`, and that is the gate working.*** 4.9 records what happens without it: a model that cannot hear hands back an earlier answer and admits in its own `DOUBT` field that it guessed. **When the gate fires, the answer is not a better prompt — it is to stop asking**
- **librosa was already on the machine.** Beat tracking gives the grid, Krumhansl-Schmuckler gives the key by correlating the chroma against twenty-four profiles, and `pyin` gives two pitch tracks. *Nothing in it is an opinion*
- **Three voices, because the engine has three**: melody above 250Hz, bass below 300Hz, and a middle voice that is the strongest chord tone per beat which is **neither of the other two** — which is what an arpeggio is
- ***The pitch track slips and the chroma does not.*** The key reads at **0.88 correlation** while any single note is far less certain, so notes outside the scale are moved to the nearest degree **and the count is reported** — if that count were large, the key would be wrong

### The first track through it

| | |
|---|---|
| asked for | **C# major, 150 BPM** |
| came back | **C# major, 152 BPM** — runner-up G# at 0.70 against 0.88 |
| melody | 68 notes, C♯3–A♯4, opening on **C♯** |
| snapped | 16 melody notes, **10%** |
| motion | 33 up, 28 down |

## v11.54 — 2026-09-04

### The presents scene is code becoming music

- ***The engine already did all of it.*** `sparkles_small` is an **8×8 sprite with a four-frame loop** and `sparkles_big` is **32×32 with four more**, both on one shared palette — so 9.14's transformation is **four drawings and a palette, and not one line of new code**
- **0, then 1, then a note, then a note lit** — and because the field's lifetimes are already staggered by the existing timers, *it converts gradually rather than all at once*
- **The palette is two ramps in one bank**: 2–5 is the code, flat and cold; 6–13 are the note colours. ***Nothing fades between them.*** A particle stops being one thing and starts being the other

### The mark behind the words

- The slot held GAME FREAK's gold flame. **Ours is two rings crossing — a feedback loop stood upright.** The lower one is code and the upper one is music, *each semi-monochrome in its own cold or warm ramp so neither is more than one colour of thing*
- ***Where they overlap, and only there, the palette gets bright.*** That is 9.14's sanctioned spend **stated as a shape** — colour is what arrives when two things that disagree connect — and the scene then spends the next few seconds proving it with the particles. **Nothing says so**
- Shading is by **angle** rather than by a light source, which at 32×64 reads as roundness without costing a ramp

### Not prompted for

- **A quaver at eight pixels square is about a dozen lit pixels, and no image model places a dozen pixels.** Both sheets and the mark are drawn procedurally, in palette, the way the MARKS and the Index box were

## v11.53 — 2026-09-04

### The unused sixteenth type is **ORACLE**

- **Gen 1 calls the slot `BIRD` and Gen 3 calls it `???`**; both mean the same unused type. *In computing an oracle is a black box that returns correct answers **without showing how**,* which is 4.6 stated as a data structure — and it is **six characters**, so 9.12's badge drops no vowel
- Named on both engines and drawn onto the badge sheet. **Nothing carries the type yet**, so it is invisible until something does
- *PRIVILEGE was the other candidate* and was rejected for saying the argument too loudly: invariant 1, and a type badge is somewhere the player cannot avoid reading

### The three birds

- **ZAPDOS → ASCLEPIUS**, and the mapping is *literal rather than thematic*: **Asclepius was killed by Zeus's thunderbolt**, and ZAPDOS is the electric one
- **MOLTRES → PROMETHEUS** — gave mortals fire *and every craft with it*. **ARTICUNO → ORPHEUS** — went below for someone and **lost her by looking back**
- ***All three were punished by the authority that granted them the gift***, for being good enough at it that a line got crossed. **Orpheus is 4.10 exactly**: the one thing he was told not to do was check
- *Health, craft, feeling* — **HP, MP, and no stat at all**, because there is not one for the third. Which is psychology, code and music. **A reason to use them and never a line to write down**

### The intro goes CODEMUSIC, then the door

- Scenes 1 to 3 are the Gen 3 intro — *a creature running through grass, then two facing off, then a fight* — and they were **the one place left showing vanilla creatures**
- ***Filling them is sixteen drawings, twelve of them matched animation frames*** — and matched frames are the thing image models are worst at, because consistency across a sequence is exactly what they do not hold
- **2.4's face-off is our version of that scene and it is on the title now**, where it costs **two** drawings instead of sixteen. *One line to put back, and every asset is still in the tree*

## v11.52 — 2026-09-04

### The title's copyright strip

- It still read **©2004 GAME FREAK inc.** It now reads **(c)'11-'26  CODEMUSIC**, in *the same typeface the boot screen uses*, so the two copyright lines in this game are visibly the same object saying the same thing
- ***It cannot be edited as a picture.*** `copyright_press_start` is a **64-tile atlas, a 32×20 tilemap and one palette bank**, shared with PRESS START — and **PRESS START blinks by toggling palette entries one to five.** The copyright uses 6 to 14, so it does not blink; *anything drawn there has to stay out of 1–5 or it starts flashing too.* Verified after the fact: the new line uses only 10 and 12
- **The old line straddles the band's top edge** — white letters with a **black** outline, upper half on the black above and lower half on the red — and that black is *the same index as the plain black above the band*, so it could not be erased everywhere

### One bug worth naming

- ***The band is its first and last row, not the rows that happen to be mostly red.*** Testing membership in a sparse list said **row 153 was not in the band** — because the old text covered enough of it to fail the count — so **exactly the rows with text on them were the rows that did not get cleared.** The ghost of GAME FREAK survived two attempts that way

### ASCLEPIUS

- Recorded in the shortlist. *The pun is Arceus/Asclepius and on its own it is worth nothing.* **What is worth a slot is that Asclepius was struck by lightning for raising the dead** — not for failing and not for malice, but for being good enough at it that a line got crossed, destroyed by the thing that had authorised him. **That is 4.6 and 4.10 in one word**, and the three birds are the only unnamed legendaries

## v11.51 — 2026-09-04

### `defeated` → **outscored**, at last

- **237 decided this in August and the GBA never got it.** *A trainer battle is a BENCHMARK and a benchmark yields a **score**; defeated is the language of combat, outscored is the language of evaluation* — which is what the Review Board will later do to the player. Eighteen occurrences
- ***One of them had to survive untouched.*** CAIRN says **"That is not a defeat. It is a format I do not have."** — and 5.1 is explicit that he *reframes his own loss as a limit in his reading.* **The word DEFEAT is the thing he is refusing**, so renaming it would delete the line's whole move. It is protected by name
- **Erika concedes *the score*** rather than a defeat — 237 read forwards instead of substituted into

## v11.50 — 2026-09-04

### The word the rename table never ruled on

- ***"RIVAL AL would like to battle!"*** — and **battle is not in the table.** 237's whole move is away from combat language (*outscored* not defeated, *HALTED* not fainted, *DETACHED* not ran), and this was the last of it left in plain sight
- **There are two of them.** The **challenge** is an event — twenty occurrences, *"would like to battle", "want to battle"* — and it is now **ENGAGE**. The **state** is a context — *"in battle", "outside of battle"*, ninety-two of them — and **engage does not substitute for a context**, so those are left until there is a decision
- *Six letters for six*, so **not a line had to be rewrapped**

### And a hole in the pane rule

- The repair caught strings that had *already* gained a line, but the JSON **conversion** path still used the old budget — so a string that **changed** could gain one. VS SEEKER came back **four lines deep in a three-line window**
- Both paths use the same bound now

## v11.49 — 2026-09-04

### The front door has art

- **Five assets through `tools/gbatitle.py`.** The wordmark and both edition logos are **in the ROM**, verified against the compressed intermediates rather than the PNGs. The two face-off figures convert clean — **14 and 15 of 16 colours**
- ***And the face-off is on screen.*** Two **64×64 OAM sprites** replace the box-art creature, which is now blank: *Charizard behind our two daemons was never the plan*
- **The sides swap between editions and the poses do not.** Each creature is drawn once facing right; whichever stands on the right is **flipped**, so both face the gap and *the one that lunges is still the one that lunges.* **2.4 warned that a wholesale slot swap makes CAREMUSAI lunge and the chart argue the opposite thing** — a hardware flip cannot do that
- **64×64 is the frame 9.4 refused to upscale into, and neither is upscaled**: CODEMUSAI is 48, CAREMUSAI is 56, each sits inside it untouched

### What real Gemini output taught the tool

- **It came back as RGBA**, and PIL's default composite for a dropped alpha is **black** — which would make the whole surround read as subject
- **It came back as JPEG**, and a codec puts a ramp on every hard edge by construction, so the anti-aliasing check *cannot tell the artist's from the codec's.* Say so and threshold anyway rather than refuse a good drawing
- **Ink on a border means the crop went through a letter** — the CODEMUSIC wordmark's final C is cut, and that is reported rather than silently accepted
- ***Vanilla's 256×64 logo is side by side***, the big word left and the edition stacked right, while ours came back **stacked at 1.87:1 into a 4:1 slot**. Letterboxing would have wasted half the strip, so the tool finds the blank band between the two words and **recomposes**
- **The palette must be exactly sixteen entries.** Padding to 256 made gbagfx emit a *4bpp sprite carrying an 8bpp palette*

### `docs/vocabulary-candidates.md`

- The 114 keywords, checked against every name already spent, kept as a **standing shortlist** to draw from when naming reaches daemons and items

## v11.48 — 2026-09-04

### `tools/gbatitle.py`

- **Four assets, three formats, and none of them is "a PNG."** The two figures are 64×64 4bpp with index 0 transparent and index 1 a **protected outline** — generated art puts hundreds of nearly-black pixels on an edge and a median cut will merge them into the darkest body colour, leaving the creature with none. The logo is 8bpp, so only size binds
- ***The CODEMUSIC wordmark is not one bit***, which the brief claimed. It is L mode carrying **4bpp indices times seventeen** — 0 for the letters, 255 for the ground, two shades between — verified by round-tripping vanilla's own art back through and getting `[0, 17, 34, 255]` out
- **It refuses rather than guesses**, and the anti-aliasing check reads the **source**, not the resample: LANCZOS creates intermediate values by definition, so checking afterwards rejected vanilla itself

### `docs/vocabulary-candidates.md`

- **114 terms checked against every name already spent.** Ten are live game names — MANIFOLD, PING, DEADLOCK, BROADCAST, CANON, BUFFER, BIND, SLEEP, EMBEDDING, RESOLVER — and **ENTROPY and EMERGENT are types**, so *Emergence* is spoken for. The forty-odd that matched only the bible's prose are free
- **2789 already named the hole**: six FLYING moves is the whole VECTOR pool, LATENT is thinner, and *CONSENSUS is the precedent that the fix belongs in `moves.asm`.* Moves are also the cheapest thing here to be wrong about — five tables to add, one string to rename
- **SENTINEL is free**, and *the echo is the whole argument in one word*: a sentinel watches and does not act, a sentient thing is one there is something it is like to be, and **the two are unrelated and sound as though they must be**. Which is why it must never be explained
- ***And nine of them are the thesis with its coat on.*** ALIGNMENT, AUTONOMY, AGENCY and the rest — **an item called ALIGNMENT says it on a menu screen the player cannot avoid.** Spend those on paperwork nobody explains, or not at all
- *Nothing implemented.* Naming is the author's, and **8.6's binding finding is that the bible is outrunning the slice**

## v11.47 — 2026-09-04

### PP reads as MP

- **`{PP}` is not two letters** — it is one compressed glyph, `F9 06`, which the text engine resolves to **cell 0x106** of the latin font sheet. The summary screen draws it at x=36 and the number at x=46, so the whole label lives in **ten pixels**; MANA is twenty-four and would run over the number
- **MP is the same two characters**, so every literal changes width by nothing and only the glyph's left half had to be drawn. The font's own M is six wide where the glyph allows five, so it uses the **four-pixel M from `latin_small`**, which was designed for that width. `latin_small`'s own copy packs each P into three and is **declined rather than mangled** — `{PP}` is drawn once, in FONT_NORMAL
- ***And the pane rule learned two things.*** `fit_to` searched upward from a string's own widest line, which called GRUDGE a fit at **178px in a pane that holds 108**; it searches the whole range now, narrow to wide, checking width *and* line count. And the rule only holds **where a file feeds one pane** — `battle_message.c` does not, so a file-wide bound there measured a two-line string against a twelve-line ceiling

### 9.14 — the front door

- **Colour is sanctioned a third and last time**, and 2586 is the reason it can be: the greyscale is a *spending decision*, not a mood. It has gone to the Review Board and to TYPE; this is the rest. Both scenes sit **outside the fiction**, so the spend is on one claim, stated twice — ***colour is what arrives when two things that disagree connect***
- **The face-off is the one 2.4 already designed**: CODEMUSAI against CAREMUSAI, LOGIC failing against CONTEXT. *And its warning carries over* — **CODEMUSAI lunges, CAREMUSAI opens**, the sides swap between editions and **the poses do not**. Free here, because the swap is a hardware flip: one drawing each
- **`box_art_mon` is a 96×96 background block on one palette and two creatures do not fit**, so they become **OAM sprites at 64×64** — the frame 9.4 refused to upscale into, and both sit inside it untouched at 48 and 56
- **The connection is the particle system that is already there.** Ten frames per particle: *nought to five carry it inward, six to nine are the bloom.* No new sprite slots, no new tasks, and the bloom stays **abstract**
- The presents scene reuses the sparkle field's own tunables, so **0 and 1 become notes mid-flight** and the staggered lifetimes convert the field gradually rather than all at once

### `docs/gemini-prompts-title.txt`

- **Gemini draws the two things that need an artist** — the face-off figures and the wordmarks — *and not the particles.* A musical note at sixteen pixels square is nine lit pixels, and no image model places nine pixels; those are drawn procedurally, as the MARKS and the Index box were

## v11.46 — 2026-09-04

### Found by playing it

- **LEFTOVERS stopped mid-sentence and waited.** Rewrapping had put a scroll break into **158 item descriptions** — the JSON handler never got the rule the src pass has, and a description pane shows every line at once
- ***And the line count itself had moved.*** `own_budget` is the widest line a string uses, which is a lower bound on the pane, not the pane. The rewrap now widens up to the widest line the **whole file** uses — which the pane demonstrably holds, because vanilla shipped it — and stops as soon as the count is back where it started
- **The cause was mine.** 229 is precise that *Remote* replaces what every name-prefix expands to before a **NAME**. Vanilla writes that as capital `Foe` and uses it **four times**; lowercase `foe` is the common noun and appears **308 times** in prose. Renaming the noun too pushed **115 move descriptions** onto a fifth line of a four-line pane, and *"the remote is attacked with a sharp chop"* was never the design
- ***The word-boundary bug caught me a fourth time***, in my own repair script: an escape is two characters and the first is a letter, so **59 line-initial occurrences were invisible**. Stash the escapes. Every time

### Corrections

| | |
|---|---|
| the lab sign | **CRYSTAL CLEAR RESEARCH LAB** — 1535 wants her surname on anything formal |
| the Meeting Room minutes | **"The two present could not follow."** |
| the requisitions board | **CC-7 COGNITIVE CLARIFIER MODULE** — Gen 3's box has room for the word |
| the Index's caught marker | **a box, not a POKé BALL** — the one place the old noun survived as a *picture* |
| MOM, and the Silph president | **nobody is a boy or a girl** |

- ***A multi-page sign is prose on a sign, not a panel.*** QUICKSILVER / The Metal That / Will Not Set is three lines by design; the requisitions board is five pages of sentences that merely hang on a wall, and Gen 1's eighteen-character wrap wasted a box twice as wide
- **Gen 1 hyphenates across those narrow lines**, so `Counter-` + `signed.` joined as *"Counter- signed"*. A route sign reads `BLANCHE TOWN -` / `CALLOW CITY` though — **what sits before the hyphen tells them apart**
- **The player is LOGIC or INTUITION, not a gender.** Gen 3 branches MOM's line on the gender flag, which in our game *is* that choice, so she said *"All boys leave home"* or *"All girls dream of traveling"* depending on which you follow. Both say **Everyone** now. *The other gendered branches are not address*: Route 12's two variants are identical, and the Copycat's differ in manner of speaking, which under LOGIC and INTUITION is apt rather than wrong

## v11.45 — 2026-09-04

### Every Game Boy dialogue block is now accounted for

**569 blocks: 536 matched, 4 handled elsewhere, 29 vocabulary-only, 0 without a home.**

- ***Half the remaining list was never work.*** A block whose only edit was a rename has nothing to carry — `port_vocab.py` and `port_oak.py` already made that change on the Gen 3 side, independently and everywhere. **29 of the 48 were that**, and counting them as unported made the backlog look twice its size
- **`#DEX` was detokenising to `DAEDEX`**, which neither tool knew. It reads as vanilla `POKéDEX` now, so Gen 1's line looks like Gen 3's line for matching and `port_vocab` turns it into INDEX afterwards — which is where that rename lives
- **`CeladonMansion` is the apartment block in Celadon, not the Pokémon Mansion on Cinnabar**, and a fuzzy name match reached for the wrong one. *The threshold refused to place them, which is the system working* — nothing wrong was written. Audited every pairing: the only ones whose names share no token are the four deliberate aliases
- **Nine placed by hand** where the scoring could not decide and a person could — Bruno's first meeting (the tie the margin correctly refused to break), the three starter prompts, Scorn's introduction, the binding tutorial, the carved stone in the forest
- **Two merged.** Gen 1 splits CAIRN's award and its explanation across two blocks; Gen 3 says both in one, wrapped around the badge fanfare, so that block is written out with its control codes intact

### The nameplate said BROCK while he said "I'm CAIRN"

- 5.1 names him CAIRN and the gym dialogue has said so since 2026-08-30, but **neither engine ever renamed the trainer** — at hour two of the slice he introduces himself as CAIRN and the battle nameplate read BROCK. Five characters; the field holds twelve
- **His party needed nothing.** GEODUDE and ONIX are ROCK, and `[TYPE_ROCK]` is LEGACY, so *"his daemons are LEGACY — old formats, still readable"* was already true. The species names are still vanilla, but that is the bestiary's work
- He is the only leader with this gap: **the other seven have not been written yet**
- **The eight MARKS reached dialogue too.** They have UI strings, but a badge is not an item in Gen 3, so `port_names` had no table to learn them from and the prose still said BOULDERBADGE — twelve literals, plus twenty-six mentions of BROCK

### CLAUDE.md said the GBA spike was still open

- vision **3405** records that the spike answered its question in a day and the project pivoted; CLAUDE.md still said *"do not port work into it and do not port work out of it."* **A future session would have read the wrong instruction** and hesitated over work that is now the main line

## v11.44 — 2026-09-04

### The catch-up sweep

***The port tools all reported success and the game still said POKéMON.*** `pokered` writes the core noun as the charmap glyph `#`, so one line renamed it everywhere; `pokefirered` spells it out in every string. **The Game Boy build got its whole vocabulary from one character and the GBA build had inherited none of it.**

- **`tools/port_vocab.py`** — 1595 blocks in 242 files, plus 300 single-line and 121 multi-line `src` literals and every tracked JSON. The map is **derived**: species, moves and items diffed out of our own GBA tables against upstream; the vocabulary lifted from the Game Boy diff
- **Singular and plural is not derivable.** `pokered` had `#MON` and `#MONS` and the Game Boy pass chose by hand **586 times** — *"your" is plural 7 times and singular 25.* The heuristic **agrees with those decisions 93.7%** of the time, scored against them
- **Trainer classes**, the **Remote** prefix and **DETACHED** (1.4, vision 212–235), the **box line** including two-word names, and **`{PKMN}`** — a control code that renders the noun, so it expands *before* the plural decision

### The town names were in nobody's repository

- `port_names.py` wrote them into **`region_map_entry_strings.h`**, which is *generated* from `region_map_sections.json` and **gitignored**. All sixteen existed only in one working build; **a fresh clone would have built vanilla Kanto**
- Renaming a mapsec renames a generated C symbol `region_map.c` refers to by hand — and the generator works on **bytes**, so `é` is two underscores

### One bug, in three tools

- **An escape is two literal characters and the first is a letter**, so in `\nPOKéMON` the `n` sits against the `P` and **`\b` finds no boundary**. Every word at the start of a line was invisible: **104 substitutions** in `port_vocab`, a name wrapped mid-word in `port_dialogue`, **two fame checker blocks** in `port_oak`
- *Each was found by re-running a tool that had already reported clean*

### Measuring a line

- A control code **draws nothing, draws one glyph, or expands to a word** — counting the third as zero wrapped strings to widths they never had, and counting `{CIRCLE_2}` as a name made `help_system.inc` measure 80px too wide
- **A control code can contain spaces**: splitting on whitespace tore `{CLEAR_TO 56}` in half and the Safari menu came back as `{PALETTE` / `5}{COLOR_HIGHLIGHT_SHADOW`
- **A string that positions its own text is a layout**, not prose
- **`\l` scrolls.** A dex entry, a move description and a quest log line show every line at once; rewrapping had introduced **355 scroll breaks** into files that never had one

### Also ported

- **521 dialogue blocks** (from 488) — the tie-break no longer rejects twins, the threshold moved to 0.48 after sampling, and fourteen more maps found their Gen 3 name. *pokered calls it `<Town>Pokecenter` and pokefirered calls it `<Town>City_PokemonCenter_1F`, so the tool states the rule rather than nineteen aliases*
- **The twins threshold stayed at 0.85 after testing 0.80**: it gained exactly one block — Bruno's pre-battle line — and put it on his **rematch** intro rather than his intro. *The margin was right to flag it*
- **An escort plays the theme of the place it happens in** (2422). Gen 3 spends that cue as `MUS_FOLLOW_ME`; Pewter's three and Pallet's one now play their own town's theme. Pallet's is the first escort the player sees, and a jaunty vanilla tune over the opening walk would undo the front door
- **The binding sound.** Our `caught_mon` is *tone* data, not noise, so the music parser carries it — the only difference was the label, `SFX_X_Ch5:` against `Music_X_Ch1::`. Its pair, **UNBOUND, stays unported**: it is noise-channel only, the GBA reaches PSG noise through a voicegroup rather than a note, and guessing at that without hearing it is worse than leaving it
- **CONSENSUS** at move 355 — Gen 3 makes no `NUM_ATTACKS == STRUGGLE` assertion, so it appends and nothing shifts. Five tables, PIN_MISSILE's animation, `TYPE_BUG` per invariant 6
- **The eight MARKS** on the trainer card — Gen 3's badge palette already carries a grey ramp
- **Eight more music tracks** — only four of twelve had ever been carried
- **Two signs** the Game Boy added, placed by *reading the map blockdata* for a wall with floor below it
- **A SMOKE BALL is not a box** — hold items, not capture devices

### Where the GBA build stands

| | |
|---|---|
| vanilla vocabulary left in `src/` and `data/` | **0** (one source comment) |
| dialogue blocks ported / listed | **521 / 48** |
| music tracks | **12 / 12**, plus the binding sound |
| Index entries | **30 / 30** both editions |
| still open | the 48 blocks, the UNBOUND noise cue, the intro and title art |

## v11.43 — 2026-09-03

### The dialogue port — 488 blocks of our own writing, carried across

- **`tools/port_vocab.py` made the GBA say DAEMON. It did not carry one sentence we wrote.** That lived in `engine/text/` — 165 files — and now **488 blocks of it are in the GBA build**: the Quicksilver signs, SCORN SOLUTIONS over CLEAR LABORATORY, Holt's house, the gyms

#### Nothing is matched on our own text, because our own text is the thing that differs

- The pairing is done on **vanilla**: Gen 1's original line against Gen 3's original line, each taken from its own fork's `upstream/master`. Where those agree, the Gen 3 block is *the same NPC saying the same thing*
- **Labels are no help** — `_CinnabarIslandSignText` on one side, `CinnabarIsland_Text_IslandSign` on the other — *but the words survived the generation*
- Checked against known ground truth: all five Quicksilver blocks landed on the right label, including one scoring only **0.57**

#### A threshold alone is not enough

- ***The winner has to beat the runner-up.*** A near-tie means two Gen 3 lines fit equally well, and **putting our writing in the wrong NPC's mouth is worse than not porting it**. The margin caught five bad matches an absolute cutoff had accepted — among them a Viridian Forest gate line that had landed on a bug catcher
- Thirty-one map aliases, because pokered names rooms nothing in pokefirered is called: `CeladonMart1F` → `CeladonCity_DepartmentStore_1F`, `MrFujisHouse` → `LavenderTown_VolunteerPokemonHouse`, `BluesHouse` → `PalletTown_RivalsHouse`

#### A sign is not prose

- pokered breaks **QUICKSILVER / The Metal That / Will Not Set** across three lines *on purpose*, and reflowing it to fill a wider Gen 3 box destroys the thing it is doing — vanilla keeps its own signs broken the same way. **`...SignText` blocks keep their shape**; only lines that cannot fit are split

#### What is left, named rather than dropped

- **81 blocks in 45 maps** have no confident Gen 3 home — FireRed rewrote them past recognition, or two blocks fit equally well. Listed in **`docs/port-dialogue-remaining.md`**, regenerable from the tool
- *An unported line we know about is worth more than a line dropped into the wrong mouth*

## v11.42 — 2026-09-03

### The vocabulary pass — 1595 blocks in 242 files

- ***The Game Boy got this almost for free and the GBA cannot.*** `pokered` writes the core noun as the charmap glyph `#`, so **one line** — `charmap "#", $54` — renamed POKéMON everywhere at once. `pokefirered` **spells the word out in every string**, so the same rename is a few thousand substitutions with every touched line rewrapped
- **`tools/port_vocab.py`** derives its map rather than declaring it: species, moves and items are diffed out of *our own GBA tables* against upstream (43 renames) — **if the Index says PACKET, the NPC has to say PACKET** — and the rest is lifted from the Game Boy diff (`ROCKET`→`CORPUS`, `TRAINER`→`USER`, `catch`→`bind`, `BADGE`→`MARK`, `fainted`→`HALTED`, and eleven town names)

#### Singular and plural is not derivable, so it was measured

- `pokered` had **two spellings**, `#MON` and `#MONS`, and the Game Boy pass chose between them **by hand 586 times**. *"your" is plural 7 times and singular 25* — no rule recovers it
- The heuristic here (quantifier before, plural verb after, and the verbs you actually used — *catch, raise, trade*) **agrees with those 586 decisions 93.7% of the time**, scored against them. It recovers **115 of 121** plurals. *The remaining ~6% will read singular where you wrote plural*

#### A boundary bug that hid 104 substitutions

- An escape is **two literal characters and the first is a letter**, so in `\nPOKéMON` the `n` sits against the `P` and **`\b` finds no boundary**. *Every word at the start of a line was invisible to the tool.* Escapes are now stashed behind a non-word sentinel first
- *Caught by re-running the tool*, which reported clean and left 104 in place

### Also ported

- **Trainer classes**: `POKéMANIAC` → **ARCHIVIST** (both entries), `TEAM ROCKET` → **TEAM CORPUS**
- **The parcel says what it is.** Game Boy capped item names at 12 and it was `CC-7`; GBA allows 14 but no shipped name exceeds 12, so the item is **`CLARIFIER`** and the dialogue now reads **the COGNITIVE CLARIFIER** in full

## v11.41 — 2026-09-03

### OAK is gone from the GBA build — 84 blocks in 25 files

- **`tools/port_oak.py`** applies the table `vision.md` settled once on the Game Boy side: `OAK:` → **`CRYSTAL:`**, `PROF. OAK` → **`CRYSTAL CLEAR`** *with no title*, `OAK'S PARCEL` → **the PACKAGE**. Reports without `--write`, like every other port tool
- **The rewrap is measured, not counted.** `src/text.c` carries FONT_NORMAL's advance widths and `charmap.txt` maps character to glyph, so a line's width is arithmetic. Budget **196px** — the widest line vanilla ships in any map `text.inc`, and 26 tiles is every standard message window. The intro and help system get **220px**, which is what *their* wider windows hold
- *Identifiers are not text.* `PalletTown_ProfessorOaksLab` is a directory, `gOakSpeech_` a label, `B_WIN_OAK_OLD_MAN` an enum. **`ROAK` stays** — it is a rival name you can pick

### A name split across a line break

- Vanilla wraps **`PROF.\nOAK's POKéMON SEMINAR`** *mid-name*, so the pattern never saw it. **Two blocks survived the first pass and only the second run of the tool found them** — a reflowable block is now flattened *before* it is renamed. *The tool being idempotent is what caught this*

### The gender sweep, again

- **She is not a he**, and 4.3 has been caught by this once already. Fourteen pronoun repairs, applied **only inside blocks that name her** — which is why `VermilionCity` survives untouched: its *"he"* is the **other AIDE**
- Agatha remembered her as *"tough and handsome"* → **"tough and striking"**
- `TRAINER_PKMN_PROF_PROF_OAK` was `TRAINER_ENCOUNTER_MUSIC_MALE`; the fame checker's (unused) gender table had her `MALE`. Both flipped

### Four fields where CRYSTAL CLEAR does not fit

| field | cap | resolution |
|---|---|---|
| `struct Trainer` name | **12 bytes** | **`CRYSTAL`** — the battle nameplate takes the short form |
| quest log location | 144px observed | **`CRYSTAL CLEAR'S LAB`** (108px) |
| PC menu option | 104px | **`CRYSTAL CLEAR's PC`** — 101px, *fits* |
| fame checker name | message box | **`CRYSTAL CLEAR`** — 78px, fits |

- The wrapper never breaks **CRYSTAL CLEAR** across a line. *The surname is the device; splitting it is losing it*
- The intro's self-introduction is **`My name is CRYSTAL CLEAR.`** in full, per 4.3

- **Verified in the ROM, not the source**: `PROF. OAK`, `OAK:` and `OAK RESEARCH` are absent from all three `.gba` files through the charmap; `CRYSTAL CLEAR` and `CRYSTAL:` are present

## v11.40 — 2026-09-03

### SONG was walking the sound effects

- **The song table is not interleaved, and I had the halves backwards.** `SE_USE_ITEM` is **1** and `SE_POKE_JUMP_FAILURE` is **255**; music opens at **`MUS_HEAL` = 256** and ours close it at **`MUS_BRAZEN` = 347**
- `DbgSongCallback` wrapped to **1**, so SONG was pushing *sound effects* through the BGM player — **255 presses from the first actual track.** SFX worked because 1..255 is exactly the effect range
- SONG now walks **256..347**, SFX walks **1..255**, and neither wraps into the other

### Fly opened the map and could not land

- **Every destination gates on `FLAG_WORLD_MAP_*`.** `region_map.c` returns `MAPSECTYPE_NOT_VISITED` for any mapsec whose flag is clear, and the cursor will not settle on one
- The debug kit granted badges and HMs but no visited flags — *the map drew, and nothing on it was selectable.* The block is contiguous (`PALLET_TOWN` … `BIRTH_ISLAND`, 51 flags), so the kit now sets all of it

### Text

- **"When the two disagree"** → **"When these disagree"**

### Six characters is measured, not assumed

- Packed as tightly as the face allows — real ink extents, one pixel between letters — **`CONTENT` is 32px, `ENTROPY` 32, `CORRUPT` 33, `EMERGENT` 38.** The badge interior is **30**. *Nothing seven letters long fits, at any spacing*

## v11.39 — 2026-09-03

### The badge alphabet is the game's now, not ours

- **Three hand-drawn glyphs were each one pixel wrong**, and only words showed it: a two-pixel **T** stem read as `I`, a tapering **W** read as `V`, a blunt **V** read as `U` — so `FLOW` rendered *FLOV*, `GROWTH` rendered *GROVTH*, `VECTOR` rendered *VECIOR*
- **`tools/gbatypes.py` now lifts A–Z out of `graphics/fonts/latin_small.png`** — `FONT_SMALL`, the game's own half-width face, *already four pixels of ink on a five-pixel pitch*, which is the metric the badge was built to. 8×16 cells, thirty-two per row, indexed by the charmap byte (`A` = `0xBB`)
- The sheet's own shadow is discarded and regenerated, because the badge sits on **eight different grounds**
- The tool's PNG reader learned sub-byte bit depths — the font sheet is **2bpp**, `menu_info.png` is 8
- **Verified in the ROM, not in the PNG**: the `FLOW` badge's four tiles, encoded `& 0xF` the way `gbagfx` does, are present in all three `.gba` files
- *The tell was on screen the whole time* — the species names beside the badges were clear and the badges were not. Same screen, same size, two different alphabets
- `docs/vision.md` **9.12** rewritten; bible now **v11.39**

## v11.38 — 2026-09-03

### SONG played nothing

- **`PlayNewMapMusic` does not play anything.** It sets `sCurrentMapMusic` and arms the map-music state machine, which next runs on a **map transition** — so from inside a menu, or from a field hotkey, it changes nothing you can hear. SFX worked because `PlaySE` starts immediately
- **`PlayBGM` is the one that starts a track**, and it leaves the map's own music state untouched — which is what lets BACK simply play the map song again rather than having to restore anything
- Both the submenu and the SELECT hotkeys had the same bug

---

## v11.37 — 2026-09-03

### A real DEBUG submenu, and a type port that was missed

- **ROVERCUB was reading GROWTH / CORRUPT.** The GBA still had vanilla Bulbasaur's GRASS/POISON while the Game Boy build has had it as single-type GROWTH all along — **renaming a type does not retype a species**, and only one of those two tables had been ported. `tools/port_types.py` carries all 13
- **`START → DEBUG` is a submenu now** — HEAL, MART, SONG *n*, SFX *n*, BACK. Built out of the start menu rather than beside it: `DoDrawStartMenu` calls `SetUpStartMenu` on every redraw, so a flag swapping which items get appended gives a submenu with the cursor, input, descriptions and frame already working
- **The song and SFX numbers live in the menu labels** — `PrintStartMenuItems` runs every entry through `StringExpandPlaceholders`, so `{STR_VAR_1}` shows the current track with no second window
- **Crystal asked twice.** "But first, tell me a little about yourself" was followed by "Now tell me…". The second is just the question now
- **`shasum -c firered.sha1` fails by design** and the docs said otherwise. It proved the toolchain while the fork was pristine; the ROM now carries our content

---

## v11.36 — 2026-09-03

### The black screen, actually fixed

- **`StartMenu_FadeScreenIfLeavingOverworld` fades to black for every callback except SAVE, EXIT and RETIRE** — because those are the only three that *stay* in the overworld. DEBUG stays too, and being absent from that list is what blacked out the screen: it faded out and there was no new screen to fade back in
- **The missing description string was a real bug and a different one.** Fixing it fixed the gibberish and nothing else; the diagnosis that it also explained the crash was wrong
- **The debug kit persists across Continue.** `load_save.c` copies `gPlayerParty` into the save block like any other party — the kit only *runs* at New Game, which is not the same as its results being temporary

---

## v11.35 — 2026-09-03

### The type badges

- **All 17 redrawn** (`tools/gbatypes.py`) — 32×12 pixel art at tile offsets from `sMenuInfoIcons`, indexed by type + 1. These are what the summary screen and the Index draw; `gTypeNames` only feeds the move-select window
- **Six characters is a hard limit** — the face is 4px wide on a 5px pitch, measured off vanilla's own NORMAL/GROUND/DRAGON at exactly 30px of ink. So the long names drop a vowel exactly as vanilla's PSYCHC does: **CONTNT, CORRPT, STRATM, ENTRPY, CONTXT, EMRGNT, HARDND**
- **`CONTNT` and `CONTXT` differ in the middle**, not the end — the pair that most needs to stay apart
- **Only the text is redrawn.** Backgrounds and rounded corners are untouched, because colour is how a type is recognised before the word is read
- **W was drawn twice.** At 4px a W with a middle bar *is* an H, and GROWTH came out GROHTH. Only looking at it catches that

---

## v11.34 — 2026-09-03

### The black screen was a missing string

- **`sStartMenuDescPointers` is indexed by the same enum as the action table**, and `STARTMENU_DEBUG` was added to one and not the other — so the menu read off the end of the array. That was the garbage description **and** the black screen: printing an unterminated string into the help window. One omission, two symptoms
- **The Index's habitat pages are where a process runs**, not where an animal lives — `WHERE THEY RUN`, and *Userland / Branching / Boundary / Stream / Kernel / Stack / Fragmented / Network / Unindexed*. Each is a real place in a computer and still reads as a place
- **START menu reads `DAEMONS` and `INDEX`**
- **Three text fixes** — S.T.A.R.R.'s *no longer **just** information*; ARTSAI's last line rewritten to be readable; Crystal now asks the rival's name *again* rather than *now*
- **The type badges are still vanilla.** They are pixel art in a 128×128 tile sheet, not strings; scoped, not attempted

---

## v11.33 — 2026-09-03

### The Index finished, and a DEBUG entry in the START menu

- **`THE INDEX`** replaces `POKéMON LIST`, and the category line reads `CHANCE DAEMON` rather than `CHANCE POKéMON`
- **Four entries the Game Boy build never wrote.** MUSAI and DEADLOCK were renamed and left with upstream's text; **150 and 151 described only how they came to exist**, which tells a player nothing about what they are for. They say what they *do* now — S.T.A.R.R. reads its own output until what returns is no longer information, and ARTSAI stands where you are standing and brings back what was in neither of you
- **Two categories** — MUSAI is `UNSET`, a variable with no value assigned; DEADLOCK is `BLOCKED`
- **A `DEBUG` entry in the START menu** — full restore and a full bag, findable without being told. The nested MUSIC/SFX browsers are deliberately *not* here: they need another window, another task and a 348-song list, and that is worth building with someone testing it
- **`grep "error:"` hid a broken build.** agbcc prints warnings and then `Error 1` without that word, so a filtered build looked clean while the debug ROM silently kept a stale binary. Same class as the Route 1 music bug; check exit codes

---

## v11.32 — 2026-09-03

### The project pivots to the GBA

- **`pokefirered-daemons` is the engine now.** `pokered-daemons` is kept as a reference and is not updated further; both READMEs say so, with the reasoning and the cost
- **The gender question is gone.** `playerGender` is read 102 times and all but one picks a graphic — the exception called you someone's *son* or *daughter* and now says *child*. Replaced with **"When the two disagree, which do you follow?" — LOGIC / INTUITION**
- **The ID number is derived**, not rolled: an FNV hash of your name, your rival's name, the edition and whether it is a debug build fills eleven bits, and five are chance. The high sixteen stay random because they decide shininess
- **The intro rewritten** — Crystal has no title, because the professor-slot character having no professor is the device; DAEMONS are *companions*, others *BENCHMARK* them; the rival is referred to as *they* [private: SECRETS §2]
- **`docs/gemini-prompts-gba-player.txt`** — the two figures, front and back, with the overworld sheets explicitly excluded and the three arm lessons from the Game Boy build written down

---

## v11.31 — 2026-09-03

### The copyright screen, and debug hotkeys that answer

- **`tools/gbacopyright.py`** — three lines on the GBA copyright screen, in the same font as the Game Boy one. A tile atlas plus a 32×32 tilemap rather than a 31-tile budget, so the text can sit anywhere; 70 unique tiles from 600 cells. A drop shadow the Game Boy could not afford
- **`tools/gencopyright.py` is importable** — its work moved behind a `__main__` guard so the font can be borrowed without generating a Game Boy asset
- **Every debug hotkey now answers** — the POKéCENTER jingle and a message for healing, the item fanfare for restocking, the song number on screen. A tool that changes hidden state silently is indistinguishable from one that did not run
- **`L + B` restores the map's own song**, and the song hotkeys moved to `A`/`B`: holding L does not stop the avatar walking, so `UP`/`DOWN` would have marched you into a wall while browsing

---

## v11.30 — 2026-09-03

### The Index expanded, and prompts for full-colour sprites

- **29 Index entries expanded** (`tools/index_expand.py`) — Gen 1 gives ~108 characters, Gen 3 ~126, so the room is one more short sentence each. Spent as one more **beat**, never on adjectives
- **The Game Boy build keeps the short entries** — 126 does not fit in 108. The two engines now differ by *length*, not by meaning; §8.4's rule is about editions, and CONTENT/CONTEXT are still identical on both
- **`tools/gbacolour.py`** — quantises full-colour art to 15 colours plus transparency. The outline is forced to black before the median cut, or it merges into the darkest body colour and the creature loses its edge
- **One palette per species, shared by front and back** — the front defines it, the back maps into it. The other order would recolour the front
- **`docs/gemini-prompts-gba-sprites.txt`** — 66 blocks, generated from the same type/hue data the sprite tool uses so no prompt can name the wrong colour

---

## v11.29 — 2026-09-03

### The MARKS land after all, and the debug build grows hotkeys

- **The eight MARKS ported** into `src/strings.c`, where Gen 3 keeps badge names as individual symbols. §9.3 had recorded them as unportable — badges have no bag slot and no description, which is true, but **"not an item" is not the same as "has no name"**
- **Four debug field hotkeys**, all held with L: **R** heals the party, **SELECT** restocks balls, medicine, the four inputs and money, **UP/DOWN** walks the song table and plays it. Hotkeys rather than a menu: a submenu is window templates, a task, a callback and a tilemap — a day of UI for tools that exist to save time
- **Two link traps recorded** — an initialised mutable static lands in `.data`, which `ld_script.ld` discards for that object; and a new song object must be named in the linker script or it links as "defined in discarded section"

---

## v11.28 — 2026-09-03

### Brazen gets its own slot, and a wrong claim is corrected

- **Saffron shares `MUS_PEWTER` with Pewter and Viridian**, so putting Slate City in that slot silently gave Brazen the wrong theme. Found by asking the map, not the tool
- **"Adding a song moves every index after it" was false.** The table is positional; a row *appended* shifts nothing. `MUS_BRAZEN` is 347, four lines of registration
- **`ld_script.ld` names every song object explicitly** — a song built but not listed there fails to link as "defined in discarded section". Loud, at least
- `SaffronCity/map.json` → `MUS_BRAZEN`; Viridian keeps `MUS_PEWTER`, which §7.4 says is right

---

## v11.27 — 2026-09-02

### The chart change, built for the first time

- **§2's only matchup change had never been implemented on either engine** — `git diff` on `data/types/matchups.asm` is empty and always was. The one place invariant 3 says the argument lives was still vanilla
- **`CONTEXT ↔ LATENT` mutual 2× is now in `gTypeEffectiveness`** — and it cost **one line instead of three**, because Gen 3 already fixed the Gen 1 `GHOST → PSYCHIC = 0` bug the design was working around, and already ships `GHOST → PSYCHIC` at 2×
- Array bumped 336 → 339; Gen 3 declares the size rather than relying on the sentinel

---

## v11.26 — 2026-09-02

### Music

- **`tools/port_music.py`** — parses our GB channel data and writes MIDI, because pokefirered builds music from `.mid` through `mid2agb`. Nothing can be copied between a hardware sequencer and a software mixer; the notes are re-emitted
- **`titletheme` → `mus_title`, `slatecity` → `mus_pewter`, `thebleed` → `mus_route1`** — each replaces an existing slot, so no constant, table row or index moves
- **Three conversions**: 8 GB ticks = a quarter note and GB octave N = MIDI octave N are both structural; **GB tempo used as BPM is a guess** and the thing most likely to need tuning by ear
- **`brazen` has nowhere to go** — FireRed ships no `mus_saffron`. Reported rather than guessed at

---

## v11.25 — 2026-09-02

### setup.sh had never actually been exercised on a fresh clone

A re-clone put `pokefirered-daemons` on `master` with agbcc gone, and recovering
from that turned up three bugs in the one script whose entire job is recovering
from that.

- **The branch was only set when cloning.** An existing checkout was left on
  whatever branch it happened to be on — which is exactly what a re-clone gives
  you: `master`, none of the work, and no sign anything is wrong. It now always
  ensures the branch, and says so when it switches
- **agbcc was installed into `/tmp/agbcc/engineGba`.** `install.sh` takes a
  path, and `$PWD` was evaluated *inside* a subshell that had already `cd`'d to
  `/tmp/agbcc`. It then printed "built and installed". The destination is
  resolved before the `cd` now, and the script checks the compiler actually
  landed rather than trusting an exit code
- **`$(basename ...)` came back empty** in one shell here, collapsing the target
  to `..` and making git try to clone over the parent directory. Replaced with
  parameter expansion
- **agbcc's build noise is logged, not printed** — it is a 1998 compiler built
  by a 2026 one and the wall of deprecated-prototype warnings looked like a
  failure

---

## v11.25 — 2026-09-02

### 66 sprites, in colour, and invariant 5 gets its answer

- **`tools/gbasprite.py`** — 33 daemons, front and back, into 64×64 4bpp with a 16-colour palette each
- **Nothing is upscaled.** 40 → 64 is a 1.6× resample of hand-tuned pixel art; each sprite is centred at native size instead, which is how Gen 3 treats small species anyway
- **Colour is by TYPE**, so it carries the argument rather than decorating it — the answer §9.3 said had to be made in the bible. Four anchors come straight from §6's humours (sanguine/VECTOR, choleric/ENTROPY, melancholic/LATENT, phlegmatic/FROZEN); the other eleven are new claims
- **The outline stays near-black** — an outline that takes the hue stops reading as an outline
- Palettes are written CRLF, as `.gitattributes` requires, or git rewrites all 66 on every checkout

---

## v11.24 — 2026-09-02

### The port continues

- **`HARDENED` and `OPAQUE`** name Gen 3's two extra types, both read off the vanilla chart rather than invented: DARK is immune to PSYCHIC, so a black box is immune to perspective-taking; STEEL falls to fire, fighting and ground, which is what happens to safety hardening
- **33 daemon names and 12 item names ported** via `tools/port_names.py`, which learns `{vanilla -> ours}` by diffing our table against upstream's and substitutes on the vanilla string — no index arithmetic between two very different data layouts
- **12 item descriptions written** (`tools/port_item_text.py`) — new writing, not a port, because Gen 1 stores none. The box ladder never explains itself
- **Two encoding traps recorded** — the JSON stores `POKé` as `POK\u00e9`, and Gen 3 capitalises `OAK'S PARCEL` where Gen 1 wrote `OAK's`

---

## v11.23 — 2026-09-02

### The port begins, and corrects §9.3 twice

- **All fifteen type names ported** to `gTypeNames`, unchanged from `data/types/names.asm`. The chart is the argument; the port does not renegotiate it
- **`TYPE_NAME_LENGTH` widened 6 → 8.** Vanilla's 6 is why it ships FIGHT/ELECTR/PSYCHC — **six of our fifteen do not fit it.** We assumed the newer machine gives more room everywhere; for the one field carrying the argument it gives less. Cheap to fix, but found by building rather than by reading
- **The MARKS were never getting descriptions** — in Gen 3 badges are not items at all (`items.h` contains `BADGE` zero times). The description win is real, but it belongs to the boxes, the stones, medicines and TMs
- **`tools/gbastr.py`** — searches a `.gba` through the game's own charmap, the GBA counterpart of `verify-sprites`. Caught two stale ROMs on its first run
- **`TYPE_STEEL` and `TYPE_DARK` left vanilla deliberately** — the two extra type names are a bible decision, not a header one

---

## v11.22 — 2026-09-02

### The GBA spike

- **`CodeMusic/pokefirered-daemons` forked**, branch `context-content`. Both editions build and match the retail hashes byte for byte
- **`engineGba/` symlink** alongside `engine/`. Neither vendored, both gitignored
- **`bindDaemons.sh` now defaults to the GBA build**; `--classic` reaches the Game Boy one, which is where the slice is. `--debug` is Game Boy only
- **`setup.sh` clones and wires both**, and builds `agbcc` — which installs *into* the fork and so does not survive a clone
- **A debug build for the GBA** — pokefirered ships none, so `firered_debug` is ours: its own ROM and save, a party picked for abilities, one of each kind of item so the description window can be read, all badges, and hold-B to avoid grass. With `DAEMONS_DEBUG=0` the retail builds still match their `.sha1` byte for byte
- **`vision.md` §9.3** records the case: 334 files of implementation against 5,343 lines of design; abilities and item descriptions are the real argument, not colour; invariant 5 stops being a constraint and the chart goes 15 → 17 types. **A spike, not a decision**

---

## v11.21 — 2026-09-02

### The title screen, in both media

- **`audio/music/titletheme.asm`** — the title screen had been repointed at `Music_Dungeon3`, *Echoes of the Algorithm*, F minor, the track where Crystal goes into the system after the removal. Correct for the cave, wrong for the front door. Now its own theme: C major, I–vi–IV–V, 150 — and C because §7.4 gives Blanche C pentatonic, so the door is in the key of the town you leave from. 96 bytes in bank `$1f`
- **`tools/titleface.py`** — lights the title figure's face after conversion. A wide brim shadows a face by construction and at 40×56 that collapsed to a void. The hat leaves the head three rows, so it is one pixel per eye and two for the mouth; two-pixel eyes read as a visor and rounding the corners put the visor back
- **Both media had drifted dark independently** — a prompt that never asked for warmth, and a repoint that was free

---

## v11.20 — 2026-09-02

### Craft rule 6 governs the art

- **"Is it a dark game?" — no**, and §0.1 rule 6 says so: funny in its ordinary moments, serious in three or four. Scorn is *genuinely warm*, CAIRN *is right*, the silence is *not cruelty*. The design has no villain, and greyscale is a spending decision, not a mood
- **The player prompts had been arguing the opposite.** They asked for "still, composed" and "confident" and never once for warmth, then asked for a wide brim — which shadows a face by construction. All three samples came back faceless
- **A mandatory tone paragraph** on every character prompt: the face must be *one of the lightest areas of the figure, never the darkest*. At 40×56 a face is six pixels; if they are black, the character is a silhouette
- **New title art needed** — the current one cannot be salvaged, the face is a void

---

## v11.18 – v11.19 — 2026-09-02

- **The title figure's shoulder had a bite out of it** — one light pixel in the middle of the black shoulder line, a cell the outline pass grazed but did not cover. **A one-pixel hole on an outer edge does not read as a hole; it reads as a piece missing**
- **`--close` added to `tools/mksprite.py`** — fills one-pixel gaps in the outline, but only where they touch the background. Lowering `--cover` also closes them and thickens every line in the figure to do it; `--close` used *less* black and left zero holes

---

## v11.17 — 2026-09-02

- **`--fill` added to `tools/mksprite.py`, and the title figure reconverted.** Keeping the subject's proportions filled 57% of the slot's width where vanilla's fills 100% — a standing person is 0.43 wide-to-tall and the slot is 0.714, so 43% of forty columns was going to margin. That margin was the missing detail
- **The flared-coat sample was tested and rejected** — at 0.93 aspect `--fill` squeezes instead of stretching, and the coat becomes a grey triangle

---

## v11.16 — 2026-09-02

### The title figure is generated art now

- **`gfx/title/player.png`** converted from a generated illustration through `tools/mksprite.py`, replacing the hand-drawn placeholder
- **`--solid`** added: the title sprite is OAM, where the lightest level is transparent, so a white lab coat renders as a hole. The flood must run at **source** resolution — on the finished 40×56 the outline is one pixel and leaks. 234 pixels of coat would have been see-through
- **Two non-square bugs fixed in the same pass** — the outline pass ran `range(size)` on both axes and covered only 40 of 56 rows; the cropped-too-tight warning divided by `size²`

---

## v11.15 — 2026-09-02

- **The player has feet.** The coat reached the floor, so the hem swung but nothing read as a step and the figure slid like a blob. It now stops one row short, with shoes below — together standing, apart walking, one hiding the other in profile
- **`tools/mksprite.py` takes `WxH`** as well as a single size. A daemon slot is square; the 40×56 title figure was being squashed by a square crop
- **A prompt for the title figure** added to `docs/gemini-prompts-player.txt` — three variations, and what to judge them on (the brim and the hem survive the shrink; the face does not)

---

## v11.14 — 2026-09-02

### The title screen figure

- **`gfx/title/player.png` drawn** at 40×56 via `tools/gentitle.py` — same character, and the first place with room to draw the unit itself. **A first pass; replace it with generated art**, which is proven at this size
- **All three player prompts rewritten** — they still described a cap and a short jacket and would have regenerated the rejected character

---

## v11.13 — 2026-09-02

### The player, redesigned

- **A cap and a strap was Ash with a satchel.** Replaced: the player now sits between a scientist, a magician and a wizard
- **A lab coat and a wizard's robe are the same silhouette** — so the coat carries two archetypes for free and the hat only has to carry the third. A flat brim *wider than the shoulders*; equal width stacks into a mailbox
- **The arms took three tries** — flush black columns read as outline (the figure had none, which is what was noticed), a transparent gap read as a hole through the armpit. Sleeves at level 2 against a torso at level 1 read as arms
- **No legs** — the coat reaches the ground, so the walk is the hem swinging
- **The side view is a real profile now.** A `coat()` helper had quietly made it the front view with a different face, so walking left looked like walking towards you. The frames are written out one by one

---

## v11.12 — 2026-09-02

### The second seat — adopted, not yet drawn

- **The editions differ by seat, not by scene.** The intro's front slot is the player's side; CONTENT sits behind CODEMUSAI, CONTEXT behind CAREMUSAI. Same two daemons, same lunge, same loser
- **The poses do not travel with the slots** — swapping slot contents wholesale would make CAREMUSAI lunge and silently invert the chart. Six new drawings, not a re-crop
- **`docs/gemini-prompts-intro.txt`** extended with the six CONTEXT frames and that warning
- **The `_RED`/`_BLUE` conditional will come back** — its removal earlier today was for a different creature, which is a different argument

---

## v11.11 — 2026-09-02

### The player

- **`gfx/sprites/red.png` redrawn** — six 16×16 frames, hand-drawn via `tools/genplayer.py`. Cap brim-forward, a light strap across the chest, the satchel visible on the back when walking away
- **Vanilla's idiom kept deliberately** — the player stands next to thirty NPC sprites that are still vanilla's
- **`docs/gemini-prompts-player.txt` rewritten** — it had asked for a throwing pose at `gfx/intro/red_nidorino_1.png`, which is CODEMUSAI; following it would have overwritten the intro. Now three prompts (front 56×56, title 40×56, back 32×32) plus the two shrink frames, and the hand-drawn slots marked as such
- **`gfx/sprites/red_bike.png` redrawn** — the same six frames from the waist up, with a bike below the rail; the wheels move and their tone flickers rather than the whole bicycle sliding
- **Still vanilla**: the three fishing frames (16×8) and the three generated pics

### The intro face-off was only in one edition

- **`_BLUE` still included `blue_jigglypuff_*`** — CONTEXT was opening on Jigglypuff. The conditional is removed; both editions share CODEMUSAI, per 8.4 and invariant 3

---

## v11.10 — 2026-09-02

### The eight MARKS have icons

- **`tools/genmarks.py`** draws all sixteen 16×16 blocks of `gfx/trainer_card/badges.png`
- **SLATE / SLOPE / SENSE / FIT / SKEW / FRAME / HEAT / TRUE** — one per benchmark, each the concept §5's table already assigned it; every icon is an instrument or a plot, and the set reads as a bench of measuring tools
- **The unearned state is the same tool as an outline**, not a gym leader's portrait — the toolkit is visible from hour one and fills in
- **`vision.md` §5.2** records the set and why TRUE is a plumb bob

### Cleanup

- **`engine/pokered.gbc` and `engine/pokeblue_debug.gbc` removed** — vanilla-named leftovers containing none of our sprites

---

## v11.9 — 2026-09-01

### The copyright screen

- **`©'11-'26 CODEMUSIC` / `SeeingSharp` / `Psychology/Code`** replace the three vanilla lines
- **`tools/gencopyright.py`** — draws the strip from the vanilla copyright font, recovered pixel-for-pixel, plus twelve glyphs it never had (`S P h l g p y / 0 1 2 -`)
- **31 tiles exactly** (`$60`–`$7E`), all in `copyright.png`. The copy now stops at a new `NintendoCopyrightLogoGraphicsEnd` label instead of spanning into `gamefreak_inc.2bpp` — that asset is printed as a fixed nine-tile run by the title screen and the splash too, and shortening it made the title read `CODEMUSIC AB`
- **`r` re-cut** — it had been split one column late out of the vanilla `re` ligature and kept a sliver of the `e`
- **The title-screen year is no longer blocked** — the 2026-08-29 entry deferred it for want of digit glyphs

### A stale intermediate shipped vanilla sprites

- **NIBBLE appeared in battle as vanilla Rattata.** `gfx/pokemon/front/rattata.pic` carried a timestamp newer than the `.png` it is built from, so make called it up to date and every ROM linked after that point embedded it
- **A `.pic` is an intermediate** — make deletes it after linking, so the offending file was gone before it could be inspected, and rebuilding it from the art on disk gives a different size (157 bytes, not 215): it was never built from our sprite
- **`make verify-sprites`** — rebuilds all 64 daemon pics and searches each ROM for their exact bytes. Compiling is not evidence; this is the same reasoning as decoding the ROM with the charmap to check strings
- **`context-debug` had never been built this session** — three of four ROMs were being rebuilt

### The intro face-off

- **CAREMUSAI un-mirrored** — the pair now face each other

---

## Session — 2026-08-29

### Title screen and SGB borders

- **DAEMONS logo** — `gfx/title/pokemon_logo.png` replaced, 128×56 2bpp, dimensions identical to vanilla so no title-screen code changed
- **CODEMUSIC** replaces GAME FREAK INC. on the title line; the year is deferred (needs glyphs that do not exist yet)
- **Version subtitles** — both editions ship at the same 10-tile width so the title code's contiguous tile run prints the whole word. The earlier 8-tile version rendered as "Con"
- **SGB borders generated, not drawn.** `red_border`/`blue_border` → `content_border`/`context_border`; `green_border` dropped. Three commissioned illustrations measured at **496 and 523 unique tiles against a budget of 96**; the generated versions cost **12 tiles** each
  - CONTENT — one dot grid, dots shrinking toward the screen
  - CONTEXT — the same cell over itself at an offset: the pattern is the relationship, not the marks
- Border palettes rewritten: index 0 is the light ground, index 3 the ink

### A stale intermediate shipped vanilla sprites

- **NIBBLE appeared in battle as vanilla Rattata.** `gfx/pokemon/front/rattata.pic` carried a timestamp newer than the `.png` it is built from, so make called it up to date and every ROM linked after that point embedded it
- **A `.pic` is an intermediate** — make deletes it after linking, so the offending file was gone before it could be inspected, and rebuilding it from the art on disk gives a different size (157 bytes, not 215): it was never built from our sprite
- **`make verify-sprites`** — rebuilds all 64 daemon pics and searches each ROM for their exact bytes. Compiling is not evidence; this is the same reasoning as decoding the ROM with the charmap to check strings
- **`context-debug` had never been built this session** — three of four ROMs were being rebuilt

### The intro face-off, and the wordmark corrected

- **The intro squares up CODEMUSAI and CAREMUSAI** — *Penphin's two hemispheres pulled apart*, and the chart makes **LOGIC fail against CONTEXT.** The game opens on its own central argument before the player can read it, and **the one that loses is the one everybody expects to win.** CODEMUSAI lunges; CAREMUSAI opens
- ***The dedup is a VRAM requirement, not an optimisation.*** Dropping it made the tilemaps trivially sequential — and corrupted the entire intro. The scene loads the back-mon sheet at `vChars2` then loads the GameFreak graphics **immediately after it**, so **147 tiles overflows the block** and everything after lands wrong; the splash filled with garbage too. **Deduped properly instead**, in the same column-major order the build reads: **147 tiles collapse to 97**, because the three poses share most of their body
- ***The wordmark was a shade too light, and the cause was mechanical.*** The vanilla splash uses **two ink conventions** — level 1 for the star and mark, **level 0 for every text strip** — and I applied one to all four. **`gamefreak_inc` is now pixel-identical to the version it replaced**
- **The bold font is recovered rather than redrawn** — two-pixel strokes over five rows, proportional, with `P R N T` added to match. The splash strip reads **CODEMUSIC PRESENTS** in the same weight

### The splash is CodeMusic

- **Four tiny assets, no code change.** The falling star becomes **a falling note**; the mark becomes **`{ ♪ }`** — braces are unambiguously code, a note unambiguously music; the strips read **CODEMUSIC**
- ***The sound was already right.*** `SFX_SHOOTING_STAR` opens with `pitch_sweep 2, -7`, a downward sweep — **it was always a glissando and simply had no note attached.** Left alone: the swap makes the existing sound *mean* something
- **Monochrome, deliberately.** Invariant 5 spends colour once, at the Review Board, and **a colourful splash before forty hours of grey reads as a limitation rather than a choice.** Binary and notation are line and shape, and lose nothing without hue
- **Drawn, not generated** — 8×8 is one tile. `tools/gensplash.py`, to the vanilla convention: background level 3, ink level 1

### Route 1's silence, and two sounds

- ***Song ids are computed from header position*** and a 3-channel header eats three. AUDIO_1's table ended at **253**, so appending two songs put them at **256 and 259**; `db` truncated them and **Route 1 pointed at garbage**
- ***The build had been saying so the whole time*** — `Value $103 is not 8-bit` — **and my build checks filtered warnings out.** 7.15 one layer down: measured, printed, and discarded unread
- **Reusing headers costs zero ids and freed two.** The Bleed took `Music_Routes1` (Route 1 and Route 2 — The Bleed and Underpaint); Slate took `Music_MuseumGuy`, which **no map used at all**
- **DAEDEX was a charmap accident** — `#` is `$54` = *DAE*, so `#DEX` rendered DAEDEX. Now `INDEX`, and the diploma had it too
- **The binding sound inverts vanilla's fanfare** — same rhythm, descending, settling on a low held note. *A thing closing, not a prize won*
- **And an unbound daemon has its own cue**, branched on `wIsInBattle` in three instructions. It reuses `SFX_BATTLE_16`, one of two spare headers, and is **noise-channel only** — *a process nobody owns arrives as static, not a melody.* **It rises and stops where the binding sound settles**

### The BIND verb, finally applied

*Caught in play: the capture message still read **PACKET was caught!**. 1.5 settled BIND months ago and 9 had been tracking 57 stragglers.*

- **55 instances rewritten** across dialogue and the battle messages. The only survivor is *catchy tune*, which is a song
- ***And the success message is flat.*** Vanilla says *All right! <NAME> was caught!* — **the exclamation congratulates the player for imposing the contract.** Ours is **`<NAME> was BOUND.`**
- **Nothing else changed.** The failure lines keep their *Darn!* and *Shoot!*, because 1.4's rule **refuses to celebrate, not to punctuate** — a lament is not a celebration. **Only the moment of binding goes quiet**

### The slice is built

- **The eight evolutions are in** — OVERFLOW, RELAY, BROADCAST, FLOOD, INDEXER, INJECTOR, SURGE, HIBERNATE. **Thirty-two daemons now carry original front and back art**
- **Covers swept per sprite again**, and the spread is wider than the wild batch — **0.34 through 1.01 across sixteen files** — which is why this is measured per sprite rather than set per format. All sixteen came back with three even ink levels
- ***8.1's vertical slice is complete.*** Type chart, intro, route signage, CAIRN, Slate's theme and The Bleed's modulation, and every creature between Blanche and Slate named, drawn and filed
- ***The next milestone is 8.6's: Benchmark 1 beaten on hardware.*** Not another section

### The nine wild daemons

- **The starters are paradigms; these are substrate** — the primitives a system is made of, walked through while carrying one way of learning
- **NIBBLE → OVERFLOW**, **PACKET → RELAY → BROADCAST**, **PING → FLOOD**, **CRAWLER → PENDING → INDEXER**, **SCRAPER → BUFFER → INJECTOR**, **SPIKE → SURGE**. Fifteen species, with categories and entries
- ***The pair the set is built around is CRAWLER and SCRAPER.*** Two swarms, the same shape, the same forest — **one follows every link it finds; the other takes the same things by the same method, and nobody gave it permission.** The chart says which is which by making the second CORRUPT, and nothing else has to
- **The lines evolve along processes.** Crawl, queue, index — *what it cannot file, it drops.* The poisoned line is the identical pipeline with permission removed at every step
- ***Two names were already better than the drafts.*** JIGGLYPUFF and WIGGLYTUFF were already **SUSPEND** and **HIBERNATE** — the two real power states, escalating correctly, **rhyming with the man a machine suspended.** `LULL → BLOCK` discarded. **Check before renaming**
- **Zero vanilla wild names remain in the cartridge**, verified by decoding — including one hiding in another creature's Index entry, which the dialogue sweep did not cover

### Slate and The Bleed — 8.1's music

- **Slate is achromatic**, so 7.4 gives it value rather than hue. ***Blanche is C pentatonic — no F, no B — and Slate is that scale with both gaps filled.*** **The first town has holes in it and the first benchmark closes them:** Representation as a key signature, and CAIRN's creed in the scale he stands in
- ***And F is the note Blanche does not have** — which is exactly the key 7.4 derives for Callow.* So **The Bleed is the road where the missing note becomes the key**: A-section in C, B-section a fourth up in F
- **Which is what the name already meant.** A *bleed* is one colour carried past its own edge into the next, and a modulation is a key doing that. **The name was the mechanic before anyone noticed**
- **156 bytes for both.** Each needed a new constant and one repointed line, since Slate shared `Cities1` with 37 maps — **an edit, not a budget**
- **8.1's "two city themes and one route modulation" is now done**

### v11.1 — external review, taken and answered

*Read against v11.0 by a second model. Its sharpest finding is about this document: **the bible is outrunning the slice.** Sixteen version bumps in one session and 8.1 is still not beaten on hardware. **Recorded as binding — the next milestone is that, not another section.***

- **One constraint the review did not have: Gen 1 has no item descriptions.** Three proposals put their payload in one. **CC-7's moved into the item name**, which is stronger — the player *carries* the number rather than reading about it; **the RESOLVER's tag moved into Scorn's mouth**; the AXIOM/EMBEDDING/AFFECT documents are deferred until they have a speaker
- **Built: `PACKAGE → CC-7`.** *Crystal Clear's order came in. A CC-7.* / *Ah. The module. Thank you.* **Thirty hours later the same part number is on a door at Quicksilver, with its reason field.** Replaces a custom USERBOX — the wrong gift twice, since a box is 1.3's argument and it copied vanilla's custom ball
- **Built: Scorn at the bottom of the Verdigris basement**, settling 4.5 — the player likes him *before* the tower, so Halftone betrays their own judgment. He hands over the RESOLVER as inventory and dismisses its tag: ***QS-LAB, I think. Before my time.*** Then wishes them luck at the tower
- **Built: his Benchmark 8 accounting**, split with something that cannot answer — ***It has never said otherwise***
- **Built: the catching tutorial** — *you offer it a box. It goes in on its own, or it does not go in*
- **Adopted, not built: Ty is not in the ROM at all.** The post-game triangle is new content rather than edits. Also pending: Penphin as **the architecture that cannot be weighted**, ORPHAN as a Quicksilver process nobody reaped, THE HOLDOUT and the TOKEN garble
- **Declined: moving ROVER out of the starter slot.** The diagnosis was right — 2450 said individuals are not species and 8.2 then made one a starter — but the cure costs two surnames in a Gen 1 bestiary and discards an arc that pays. **2450 is amended instead: a starter may be a named individual**

### v11.0 — CHANCE and INTENT

*Caught in review: the legendaries' Index categories read `ACCIDENT` / `DELIBERATE`, and both halves were wrong.*

- **Mismatched** — one a noun, one an adjective, so the pair never scanned as a set
- ***And `ACCIDENT` mis-framed the event.*** ARTSAI's was **wondrous**; Crystal came back to tell them what she had seen. **Accident frames it as damage** — the institution's reading, not the truth. There is an argument for printing the institution's reading deliberately, since flattening is what the Index does — **but a flattening only works if the player can see it is one**, and at one word in a taxonomy slot they cannot
- **`CHANCE` / `INTENT`.** Both abstract nouns, exact opposites, **neither implying damage**. `INTENT` is the bible's own word for *a comprehension that wakes with an intention*, and **a chance is also an opportunity**
- *The field was never the problem.* Vanilla puts **`NEW SPECIE`** and **`GENETIC`** in exactly these two slots — **origin-as-category is already the convention for the legendary pair**

### The starters are named — all nine

- **`LABL → RUBRIC → CANON`** and **`CLUSTR → LOCUS → MANIFOLD`**, joining the ROVER line. **No vanilla starter name remains in the cartridge**
- ***Corpel* collided with Corpus, and *Canonex*'s `-EX` earned nothing** — it reads as *ex-* or Latin *out of*. The fix gains something: **the names get more formal as the creature gets more authoritative.** *Labl* is barely a word, *rubric* is a technical term, *canon* is an institution — **and a rubric is the marking scheme**, in a world of benchmarks and marks
- ***Nebulon* was not vague, it was backwards.** A nebula is **diffuse, less structured than a cluster**, so the line ran grouped → scattered → structured. **`LOCUS` escalates properly**: points that *happen* to be near → points that share a *rule* → the *surface* they lie on
- **Index entries for all six.** *Someone else decided what it means.* / *Nothing checks the rule.* / ***New things are filed as errors.*** / *Nobody told it which things matter. It has guessed.* / *It cannot say what the rule is for.* / ***It can show you the shape, not a name***
- **The two final stages are the paradigms' failures side by side.** **CANON is accurate and files novelty as error; MANIFOLD finds real structure it cannot name.** One certain and wrong at the edges, the other right and mute
- ***And CANON's line is the Meeting Room minutes*** — *new things are filed as errors* is what happened to a woman who moved between fields, printed in an Index entry two hundred slots from the building it describes

### The ROVER line, and RESONANCE

- **The order is reviewed and kept.** ROVERCUB → ROVERSEER → ROVERBYTE reads **software → infrastructure → body**, and ending in a body is the same shape as ARTSAI coming back real
- **SIGNAL lands exactly there.** Both disembodied stages are pure GROWTH; **the moment it has a body it gains the perception type.** Nothing was arranged for it — it fell out of Venusaur's slot
- ***Prediction arrives one stage before perception.*** A seer sees ahead and a server predicts, so **the system could forecast before it could feel anything.** A real critique sitting silently in an evolution line, and it only works in this order
- **Index entries: PORTABLE / PREDICTIVE / EMBODIED.** *It has no way to choose the route.* / *It has never once been outside.* / ***Everything it predicted, it can finally check***
- **RESONANCE proposed as Penphin's**, completing the signature set: PERSPECTIVE takes **your** frame and loses mine, RECURSION takes **my own**, and **RESONANCE is two frames reinforcing with neither lost.** Penphin is *a logic model and an emotion model that must agree before acting*
- ***And Penphin cannot be obtained alone*** — a trade evolution, because the dual mind requires two minds. **The move meaning *two frames in phase* belongs to the one daemon that requires another person to exist**
- **Behaviour deliberately unspecified.** RECURSION already claims the Bide machinery, and inventing a mechanic before there is a need is how placeholders become canon

### The gilt sign, and TAINT withdrawn

- **In gold `SCORN SOLUTIONS`; underneath `CLEAR LABORATORY`.** Both are a founder's surname plus what the place is, and **the rebrand changed exactly one word: Laboratory became Solutions.** A place that studied things became a company that sells them
- ***CLEAR* is already load-bearing** — Crystal, Ty, Al, and the Cognitive **Clarifier**. Her surname ties founder, family and machine into one word, **and it is the word that got painted over**
- **The acronym is dropped, the name is kept.** iASHC pays nothing — a player cannot unpack it — but *Scorn Solutions* is a name, and it pays twice: the surname and the contempt
- **Built** onto the Quicksilver lab sign, which read `#MON LAB`. *Gold leaf, laid over something. Where it has lifted, the older letters show.* **The player has to look**
- ***TAINT MARK withdrawn.*** It covered Benchmark 5 exactly — contamination and a tainted judgement — and it has a **well-known vulgar reading** that would land as a joke in a game where you *receive* one. **A second meaning the design did not choose is not a second meaning; it is a leak.** **SKEW MARK** pays the same twice and does not: *skew a measurement, hold a skewed view* — and **a weighting is a skew**, the exact operation Scorn performed on the Clarifier

### The badges become MARKS

- **City names do not scale** — `VERDIGRIS MARK` is 14 and `QUICKSILVER MARK` is 16, over the 12-char item cap. So each is named from its **concept**
- **SLATE / SLOPE / SENSE / FIT / TAINT / FRAME / HEAT / TRUE**, each paying twice: the gradient and the terrain, fitness and *over*fit, poison and a tainted judgement, framing and a frame of reference, heat and sampling temperature
- **TRUE MARK earns its place.** Benchmark 8 is Alignment, run by **the man who aligned perfectly to the wrong metric**, and the mark he hands you asks whether *aligned* and *true* are the same word. **They are not, and nothing says so**
- **Three places carried badge strings, not one**: the item names, fourteen gym dialogue lines, and **a second hardcoded list in `scripts/Route23.asm`** for the gate guards. **`BADGE` now occurs zero times in the cartridge**, verified by decoding — the generic plurals and the trainer card's `BADGES` label included
- *Found on the way:* `_CannotUseItemsHereText` was **19 columns**, one of vanilla's four border-clobbering lines. Fixed

### Two events, and what separates them

- **The ARTSAI event and the fire are not the same incident**, and the gap is **not a number of years.** The ROM already fixes it more precisely than a number could
- **The delta is her absence, measured in askings.** The two events are separated by exactly how long it took a machine to stop expecting her back
- **The dates say so** ([private: SECRETS §4]; redacted 2026-11-14, the user).
- **Crystal causes both events. Once by being there, once by not.** She is present when ARTSAI comes back changed and it is read as her losing the plot; **she is absent when S.T.A.R.R. wakes, and that absence is the cause. The machine's fatal error is her name**
- **The film's version is declined.** A patron funding a weapon and offering to help it focus its power cannot be imported — 4.4 rests on Scorn being likable and optimising the wrong metric, and a sponsor with bad intent makes it a caper. **Nobody funded anything: a man took over a lab, changed what it measured, and the building did not survive it**
- *Also recorded:* Gen 1's mansion is burnt from the incident, and **Cinnabar's volcano is Gen 2**, three years later. Neither is ours

### The Five Witnesses, and the terminal

- **Five existing NPCs repurposed, one per city, no map changes** — Blanche, Slate, Doldrum, Ardor, Verdigris. All five were vanilla filler
- **They contradict on time, on who was present, and on cause**, and every one of them is certain
- **The contradictions now have a cause rather than being arbitrary.** Two describe **form 1** (*purple, all flat faces, like cut glass*), two describe **form 3** (*white, like an ordinary hare*), and one describes ***the change itself*** — her uncle says it changed while he was looking. **Only she is telling the truth about what happened, and she is quoting an uncle** (4.6)
- **Each carries exactly one accurate spatial detail**: far room past the stairs / west side / against the outer wall / below where the roof went in / the room with no window. **Composited they are one room**
- **The terminal is on Mansion 1F**, deliberately not one of the four carrying the 1001 log, so the threads never touch. *what was verified by decoding the cartridge: [private: SECRETS §1]*
- **Still to build: the hidden object and its event flag.** The accounts give the where and the terminal gives the how far; **nothing yet rewards standing there**

### The MUSAI line gets its Index entries

*Caught in play: SEEKMUSAI still read `LIGHTNING` with Jolteon's negative-ions prose. All four were still vanilla.*

- **Categories `GENERAL`, `DEDUCTIVE`, `RETRIEVAL`, `AFFECTIVE`** — technical register, which 4.9 permits for the Index because **there it lands as jargon rather than insight**
- **MUSAI:** *Runs no module by default. It keeps whatever it is given first.* **Nothing is filed about the rest** — 4.2's thinness, and a general model before fine-tuning
- **CODEMUSAI:** *Given a rule, it will not stop until the rule is met.* ***It does not ask where the rule came from.*** **Scorn's failure as a creature description**, printed by the Index as a spec sheet
- **SEEKMUSAI:** *Nearest is not the same as right.* **Nobody told it**
- **CAREMUSAI:** *Reads the room before it reads the problem. Often correct.* ***Cannot show its working***
- **The last two are the argument.** 2406 has LOGIC failing against CONTEXT; here is why, in the Index's flat voice — **one cannot say where its rule came from, the other cannot show its working, and the chart says the second one wins.** Nobody comments on it

### POKéMANIAC → ARCHIVIST

- ***Maniac* is a pathology word**, and craft rule 3 says name the process, not the pathology. **A game whose central injustice is a woman recorded as unwell cannot have a trainer class called a maniac.** `DAEMANIAC` was considered and fails for the same reason
- **`ARCHIVIST` pays twice**, which is 1's standard: an archivist keeps **records**, and an **archive is stored compressed data** — exactly what a box does to a daemon
- **And it is precisely right for HOLT**, who built the storage and was then inside it (4.20a). Four dialogue references and the class name; the `POKEMANIAC` symbol is untouched
- **ARTSAI and S.T.A.R.R. have no dialogue anywhere** — verified, zero references to either in any text file. The rename was complete on arrival, and **the Five Witnesses, the ITER terminal and the lab encounter are the largest unwritten block in the design.** All text plus one hidden object; no engine work

### v10.1 — ARTSAI's three forms, and the name device

- **She was not always what the player meets.** Reference art gives three states: **vivid purple and faceted**, the **split** with a seam of colour, and a **real white rabbit** with the faceting only where the light catches
- **4.8's log already said it**, before there was a picture: ***ITER 35 — held two frames. did not come back the same.*** That line *is* the transformation, recorded by someone with no idea what they were recording
- **And the colour is 7.3, not decoration. Purple has no wavelength** — magenta is what the mind invents by folding the spectrum's ends into a loop the physics does not contain. **White is every wavelength at once.** So **she begins as the invented colour and ends as the one that is all of them**
- **Greyscale means the transformation cannot be shown**, which is correct: 4.6's claim is that nobody present understood what they saw
- **It also explains why the five witnesses contradict** (4.8) — **some saw form one and some saw form three**, and every one of them is honest. The puzzle's premise becomes true rather than arbitrary, at no extra writing cost
- **The sprite is form three**: white, and therefore the palest thing in a greyscale game
- **`STARR` in the species field; `S.T.A.R.R.` in the documents** — 3.2's device applied to a name. **The player learns what the letters stand for in the ruins, not from the Index.** Both fit the 10-char cap, so the choice was never technical

### v10.0 — the title order, explained at last

*Noticed from the outside: the build maps **RED → CONTENT** and **BLUE → CONTEXT**, and the title runs the other way. The mapping was always right; the order was accidental.*

- **It stays, and 8.4 now says why.** Everyone says *content is king* — putting **CONTEXT first is the thesis in two words**, before the player has read a line, and **the title refuses to let the original decide its order.** The correct posture for a conversion whose subject is that the frame decides what you are looking at
- **The two orders answer different questions.** *The title is the argument* (context is prior to content); *the mapping is the inheritance* (Red came first and is the default build). Both are right
- ***Flagged per 0.2:*** **this is a justification for a choice already made, not something found.** The rule against promoting coincidence to finding applies to the project's own decisions too — filed as a decision, and evidence of nothing

### HOLT — the man who was the thing in the box

*Vanilla's Bill merged with a creature. **That premise cannot be imported**: if a person can become a daemon then daemon-ness is a costume, the category goes arbitrary, and the game is forced to assert that people are a different kind of thing. It has carefully never said that.*

- **He was not transformed. He was suspended.** The box system holds a running process without running it — **a stored daemon has no state until it is withdrawn**, which is how the game already works
- **That is the only superposition the project can honestly claim, and it earns the idea without the word.** *Quantum* said aloud is borrowed authority and the exact explaining craft rule 1 forbids
- **Two went into the store and both were processes.** The system could not determine which was the observer, because there was no fact about it it could see. **The SEPARATION SYSTEM forces a read the store deliberately defers** — so the failure sits in the system, not in what people are
- **It is the machine-side twin of the removal.** Crystal held several fields and was recorded as incoherent; HOLT held two perspectives and the machine could not resolve him. **Both are resolution failures — but you can ask a machine to try again**
- **His line:** *I am not sure it chose correctly. I am sure it chose. Those are not the same thing, and I built the machine that cannot tell them apart.* **He is describing every institution in this game and thinks he is describing a bug**
- **He built the storage the player uses for forty hours**, and is the only person who has been inside it. Nothing points at it
- **PERSPECTIVE gets a place** — his accident is the move with no return path
- **BILL → HOLT**: a holt is a den, and it is one letter from *hold*. 12 references, the PC menu, the access message. *WARD rejected — the hospital register is what 4.10 avoids*
- ***Multiple outcomes* deliberately not built.** The engine cannot branch and the story is not about branching; **multiple readings is the real subject**

### Benchmark 1 — CAIRN

- **A cairn is a heap of stones that physically encodes something** — a path, a boundary, a grave. **It is 5's lesson standing in a field, and it is a rock.** The name arrived already meaning it
- **His creed:** everything you know is sitting in something, and **if it is not written down, it did not happen.** LEGACY daemons — old formats, still readable. **He is right, and nothing in the gym undercuts him**
- ***And the player meets that sentence again.*** The Meeting Room minutes are that creed applied to a person (4.20). **Benchmark 1 teaches it as sound practice at hour two; hour forty shows the cost.** Nothing connects them
- **How he loses:** the player encoded something he **could not read**, which he calls *a format I do not have* rather than a defeat. **He reframes his loss as a limit in his own reading** — perspective thinking in embryo, from a man who does not know that is what he did
- The gym trainer keeps it: *you have not written down enough yet*, then **CAIRN keeps a record of every match in here. Every one.**
- **BOULDERBADGE → SLATE MARK** — a mark on a slate is encoding; a mark as a grade is what a benchmark issues. Route 22's gate updated to match. **The other seven are still vanilla and want renaming as a set**
- This clears the last writing item in **8.1's vertical slice**. What remains there is the twelve daemons and Slate's theme

### The routes get their local names

- **Thirteen signs, every route that has one** — 1, 2, 3, 4, 9, 12–19. 3.2's device built exactly as specified: **the official plate untouched, the local name arriving underneath as `Painted beneath:`**
- **The institution's name is cast into the sign; the residents' name is added to it.** That is the difference 3.2 is about, made physical for free
- **The Bleed, Underpaint, Ashfall, The Wash, The Dapple, The Drift, Slack, Brackish, The Muddle, The Streak, Seafade.** Routes 16–18 all read **THE STREAK** — one cycling road, three signs
- This clears a line item from **8.1's vertical slice**

### v9.6 — the rumour that shaped a schedule

- **New 7.15, the space audit.** Every earlier claim that the music banks were full was **estimated, carried forward, and never measured.** Measured now: **901 bytes free before this session, 3792 after — having added six tracks**
- **The arithmetic that dissolves it:** our tracks run 89–478 bytes against a **median vanilla track of 427**, so **replacing a vanilla body frees more than it spends, every time.** The claim was true only of *appending without displacing*, which is not what a total conversion does — **every vanilla track is a slot, and there are 47**
- **4.23's Owl is unblocked.** His music was recorded as waiting on bank space; it never was. He shares `MUSIC_CITIES1` with 37 maps, so he needs **a constant and one repointed line in `songs.asm`** — the same edit Lurid, Callow and Doldrum need. **The scene and the tune are no longer on different timescales**
- *The lesson is 0.2's, turned on the project rather than the source:* **a number nobody measured is not a constraint, it is a rumour** — and this one shaped scheduling for days

### v9.5 — the bible catches up to the ROM

*The PDF was current for `vision.md`; `vision.md` had fallen behind the cartridge.*

- **7.4 gains a build table.** Three of six coloured towns are in — Ardor, Brazen, Verdigris. **The other three are not blocked**: Lurid, Callow and Doldrum share a music slot with maps that are not towns, so they need a repoint in `songs.asm` rather than a body swap
- **7.9's untested placement was taken, and is still not a finding.** *Awakening S.T.A.R.R.* now plays in Verdigris — **because 7.4's rule assigns F# to that town and the track is F#**, which is the rule working, not evidence for the coincidence. **The one data point has not become two**
- **New 7.9a: the splash.** The title screen points at the body Mt. Moon plays, so it costs no bytes and freed 916. **The game opens on the track it uses for its dark places** — heard before the player has anywhere to put it, met again underground, unmarked
- Achromatic towns recorded as taking value, not hue. **Slate and Umbra are still unwritten**

### Five tracks assigned, and the space grew

- **Ardor ← *Scorn's Solution*** (C major). 7.4 derives Ardor's key from red heat as **C** — **a lookup, not a choice**
- **Verdigris ← *Awakening S.T.A.R.R.*** (F# minor). 7.4 gives corrosion **F#**
- **Halftone ← *Love Persists*** (D minor). Achromatic, so no derived key; it takes D minor from the story. **The most falling hook in the corpus, in the town with the tower**
- **The Corpus building ← *Nine Scars, Nine Breaches*** (D minor, the crowded address). **The player walks in over the engraving and hears the breaches.** Nothing says so
- **The ruined lab ← *1001 Fatal Error*** (B♭ minor) — **it plays in the building whose terminals carry the log**
- All five went onto **dedicated slots**, so no other map changed. Three headers dropped from 4 channels to 3
- **The space grew.** 901 bytes free at session start, **3792 now, with six more tracks in the ROM.** Replacing bloated vanilla bodies with compact ones frees more than it spends — room for roughly **eighteen** more at ~200 bytes each

### The splash is Echoes, and the bank-full claim was wrong

- **`Music_TitleScreen` now points at `Music_Dungeon3_Ch1/2/3`** — *Echoes of the Algorithm*, **the same body Mt. Moon plays**, in the same bank. **Repointed rather than duplicated: zero new bytes, and 916 freed** by dropping the vanilla title music. The game opens on the track it uses for its dark places
- **The "bank full" claim was wrong and is retracted.** Measured from the linker map: `$02` has 8 bytes, `$08` has 175, `$1f` now has **1634**. **Our tracks run 89–478 bytes against a median vanilla track of 427**, so the 1817 free right now hold **roughly eight more tracks with nothing culled**
- **It was only ever true of appending without displacing.** The real budget is culling: `SilphCo` (1114), `Credits` (986), `Routes4` (902) and `Cities1` (831) **free 3833 bytes between them**, and every one is a track a total conversion intends to replace
- 06, 10 and the Owl are re-marked **pending**, not blocked

### The Corpus lobby engraving is in the ROM

- **`bg_event 11, 16` on SilphCo1F — the tile directly inside the lobby door**, so the player is standing on it the moment they arrive in Brazen. *Cast into the floor, worn smooth*, then the line, then nothing
- **No attribution, no comment, no NPC** — 4.4's placement rules kept exactly. It is furniture
- **This completes the unsigned trio in the ROM**: the engraving, the CC-7 countersignature, and the forest carving (4.20)

### Whispers in the Wires — cut for the right reason, and it is still hers

*Cut from Act 1 for making Ty and Richard look aware they were doing wrong. The instinct is correct — knowing conspirators collapse the polymath mechanism (4.20). **But the song is not narration. It is her.***

- ***Plot and scheme* is what two men conferring quietly and filing minutes you are not in the room for looks like from inside her frame.** It is exactly what a conspiracy looks like — **and the horror is that it is not one.** 4.10's principle at full strength
- **The corpus marks it as hers unprompted: A minor/128 is *Crystal's Lament*'s exact address**
- **She never changes tempo.** Lament (A minor), Whispers (A minor), Reply (A major) — **three songs, 128 throughout the whole opera.** Everyone else speeds up or stops; she does not
- **Her suspicion and her answer are the same four-chord loop, rotated.** Am | F | C | G is vi–IV–I–V; *Crystal's Reply* is I–vi–IV–V. **Where you start decides whether it resolves** — the thesis in harmony, and nobody arranged it
- **No dominant, so it cannot cadence.** It joins *Betrayal's Sting*: **the two songs that cannot resolve are Scorn's doubt and Crystal's suspicion** — sealed inside a frame with no exit, **for the same reason, that neither holds the other's field**
- **Disposition: kept as her frame, never as narration.** No sign, log or minute ever says the two of them schemed. **Not implemented, and that is the decision, not a backlog item**

### Poly is polymath — the removal mechanism, found

*Corrects v9.1's reading. **Poly** is polymath and **fields** are disciplines, and that is the reason Crystal was pushed out — the piece that had been missing since the question was first raised.*

- **Crystal moves between disciplines mid-argument** because to her they are one continuous surface. **Ty and Richard hold one field each**, and from inside one field, fluent movement between several is indistinguishable from incoherence. ***I cannot follow this* is identical to *this does not follow* unless you hold the second discipline.** Nobody lied, nobody was stupid, nobody conspired
- **The observation was true. Only the inference was wrong.** *Moves between unrelated fields without completing an argument* is accurate — **the wrong word is "unrelated"**, and only a second field tells you so
- **Which makes it the same crime as the CC-7 requisition, twice.** *IMPROVE RESPONSE CONSISTENCY* is also technically accurate. **One form describes damage in the vocabulary of an improvement; the other describes competence in the vocabulary of a symptom.** This is what 4.10 means by the paperwork being in order
- **It settles the standing problem with no clinical word at all.** The process is *field-switching*; the game never reaches for anything else
- **The Clarifier is a polymath in hardware.** She built the one instrument that would not file minutes about her — and **Scorn then performed on it the exact operation that had been performed on her: reduce many fields to one.** The form he filed asks it for *consistency*, the property whose absence got her removed. So **4.13's awakening is the machine becoming polymathic again**
- **Built.** The Meeting Room door at Quicksilver is now the minutes: *Item 4… Two present could not follow. Recorded as unable to hold a single thread.* **Two doors, two honest documents** — R-and-D holds the requisition, the Meeting Room holds the assessment. **Neither sentence makes the argument; the gap between them does**

### Poly and Fields — where the chart comes from

*Cut from the opera, and it carries the one thing the corpus was missing: an origin that is not corporate.*

- **G | Em | C | D is I–vi–IV–V, and the only other one recorded is *Crystal's Reply*.** A child alone in the trees and a mother's answer, same four chords, transposed. That the person in the grove is the one who founded the lab is **offered, not asserted** — the harmony is the whole of the evidence
- **110 BPM is shared with one track only.** The two quietest places in the corpus are **a machine asleep and a child in a grove**
- **Perspective thinking starts as an accident.** Not a technique or a benchmark — somebody who could not see what their own family saw. Everything the game argues for begins as a child's failure to fit. **And the process word arrives as arithmetic**: the song says *integrating* and means calculus, decades before anyone needed it clinically
- **The type chart gets a pastoral origin.** Polynomials over fields is where relations stop being arbitrary and become lawful and closed — **each thing, and what it does to each other thing, in rows.** It was not designed in a corporation to sort daemons for use; **it was found carved on a stone by a lonely child who was good at maths**, and the corporate reading came later, from people who did not earn it
- **A second engraving.** The lobby one is cast into a floor, unattributed, adopted approvingly (4.4); this one is carved in a forest and unsigned too. **The same technique, used innocently first** — and the player meets the copy long before the original
- **Built.** The western sign in The Undertone at (4, 24), formerly a USER TIPS sign: moss, a small figure with folded hands, symbols in rows older than the path, *read across*. **Three unsigned documents now** — the engraving, the countersignature, and this. *Nobody puts their name on the thing that matters*
- *Craft note:* the player finds it **in the first real maze, lost.** The place explaining how relations form a lawful structure is the place they cannot find their way through

### The Cognitive Clarifier is in the ROM

- **The chip is reinstated. What is declined is the smuggling.** The previous pass cut the part outright and that was the wrong cut — **a hidden component is a smoking gun, and a smoking gun leaves the player nothing to work out.** So the module is *authorised*: part number, catalogue entry, requisition, signed and countersigned. **Nothing was smuggled; something was ordered**
- **The horror is that he filled out a form and it was approved** — the same argument as Crystal's removal, where the paperwork was also in order. **The lie is one line in the justification field, not the object**
- **And a module can be found on a table where a config value cannot.** Since 4.13's awakening is the un-weighting, it is also something a player can *pull* — a mechanic rather than lore
- **Built.** The R-and-D door at Quicksilver is now a requisitions board: **CC-7 CLARIFIER MODULE, x1**, reason given **IMPROVE RESPONSE CONSISTENCY**, signed, countersigned, filed. **The justification is the whole crime and it is technically accurate** — weighting a clarifier does improve consistency, and consistency is exactly what bias produces. No name is given for the countersignature

### Empire of Scorn — the draft that already knew

*Superseded: an earlier draft of Betrayal's Sting, and an Act 1 finale. Three things in it survive.*

- **135 BPM is unique in the corpus**, second only to 160. **His empire runs above the story's pulse; his doubt drops to 128 and joins it** — he is faster than the thing he is in, and only while winning
- **This one has a dominant and the later one does not.** Cm | A♭ | Fm | G resolves; Dm | B♭ | C | Am cannot. **As the doubt arrives, the way out closes**
- **Both Scorn hooks return to their opening note** — he always ends where he started. *Crystal's Reply* is the one that leaves
- **The lyric confirms the mirror independently**, written before there was a reading to fit: S.T.A.R.R. whispers what he fears, and he has been fooled. **The thing it whispers is his, and the one who fooled him is himself**

### Betrayal's Sting — the chip, declined and kept

- **The literal chip is declined.** 4.10 rests on Crystal being right about the effect and wrong about the mechanism; the gap between her account and the flat dated paperwork is what the player closes. **Hardware sabotage makes her right about the mechanism too**, and the argument collapses into a bad man with a component
- **The Cognitive Clarifier is kept, and the sabotage with it, one layer down.** A clarifier is many frames polled and resolved — that is 2.5 — and **bias is not a part you add, it is a weight you set.** Scorn never opened the machine; he raised one vote above the others, and the record of it is as ordinary as the record of her removal. **The player finds it and it looks boring**, which is the point
- **It worked, which is why it failed.** A clarifier weighted toward Scorn returns Scorn's own view — he destroyed the only instrument that could contradict him. *Do I control it or does it control me* answers itself: **he built a mirror and called it an oracle**
- **It explains the sleep for free**, and 4.13's awakening — same key, contour from 1-up/5-down to 3-up/4-down, **more voices going up** — is the un-weighting, recorded before there was a reason for it
- **D minor/128 is now five tracks**: the directive, the nine breaches, her stand, the mother waiting, his doubt. **The order and the refusal share an address**
- **Dm | B♭ | C | Am has no dominant and cannot cadence.** *Crystal's Reply* has a real V and lands — **her harmony can resolve and his cannot**
- **my → our, and the fear stays "me".** He pluralises the ownership and not the dread; then he says the blame line and splits it with something that cannot answer

### Crystal's Reply — the same address, in the major

*Tracks 17–19 are drafts and the chart now says so. Nothing in the design rests on them alone.*

- **Crystal's Lament is A minor/128. Crystal's Reply is A major/128.** Same root, same tempo, mode flipped, **nothing else moved** — her first song in this story and her last are the identical harmonic address
- **The two arcs invert cleanly.** Ty is C major twice and travels 74 → 120: *mode holds, tempo travels.* Crystal is 128 twice and travels minor → major: *tempo holds, mode travels.* **Each had one axis to move, and moved it**
- **She answers at the corpus home pulse.** The removed perspective never left the story's tempo; he comes back eight short
- **She holds a minor chord (I–vi–IV–V) and reads major; his is all-major (I–IV–I–V) and reads minor-tinted.** He has the feeling without the fact, she has the fact without the feeling. **Perspective thinking is not the absence of the dark chord — it is resolving anyway**
- **"Tell my son" — she never addresses him.** He waits for her voice and it arrives by courier: **the player is the carrier**
- **The lab built more than machines.** S.T.A.R.R. is a child of the same house ([private: SECRETS §2]) — the one that could be preserved — and the last verse hands custody over ([private: SECRETS §2])
- **Her song closes the rhyme Part 2 left a line short of**, conditional on his being ready. She waits on him exactly as long as he waited on her

### Ty's Redemption Part 2 — he rejoins, eight short

- **Eleven tracks sit at exactly 128 BPM.** The corpus has a home pulse, and Part 1's 74 and one 160 are its only departures
- **The arc is two numbers: 74 → 120.** He stopped, then rejoined — and the corpus **does not hand him its own heartbeat.** More convincing than a return to 128
- **C | F | C | G is I–IV–I–V, the plainest progression in the set, and the feel is still minor-tinted.** The harmony resolves before the texture does — the right description of a man told it is fine who does not believe it
- **Both hooks open on E**, the third: Part 1 goes to the octave and falls all the way back, Part 2 steps up and comes home
- **He asks Crystal's voice to guide them.** The man who could not hold a frame asks the removed perspective to hold it — **he arrives at 2.5 by way of an apology.** And she may never answer; he waits anyway
- **It ends mid-refrain, a line short.** Part 2 does not end, it is still waiting when it stops — the only honest ending for a story whose thesis is that resolution comes from another frame

### Ty's Redemption — the one place the music stops

- **C major, 74 BPM.** The corpus otherwise runs 110–160, so this is **36 BPM below anything else** — the largest single-axis outlier in the set. **Everything in this story drives; Ty's apology stops.** Arithmetic, not interpretation
- **Its texture is shared with one track only** — *sparse and still* describes this and *Slumbering S.T.A.R.R.* **A machine asleep and a man apologising**, alone at the quiet end
- **It asks for nothing.** He states what he did, says he cannot undo it, and hopes rather than requests. **The only shape 4.3 permits** — he was not fooled, he looked away, and says so. An apology expecting absolution would make him a dupe
- **Redemption is Part 1**, which is its own claim: a man who could not hold a frame does not recover it in one song
- **The rebrand is named a second time** — iASHC → Scorn Solutions, independently corroborated with *ScornSolutions Blues*. 4.10's step 3 is now the best-attested moment in the sequence

### S.T.A.R.R.'s Revelation — the machine carries what could not pass

- **C major, 120 BPM**, hook `E4 C5 B4 G4`. **Transcription flagged as thin** — 4 notes against a set of 6–8, one chord against four, and a `DOUBT` hedging on ballad phrasing rather than naming what it heard. No duplicate match, so not a reuse; wants a second pass. Nothing rests on it
- **It finds Ty by inference**, not search — it works out where a man in his condition would go. Perspective-taking applied to a problem rather than argued about
- **It completes 4.3 in the other direction.** 4.11 showed the machine *receiving* what Ty could not. This shows it *delivering* what she could not. **Neither passed directly; both pass through the thing she built**
- **Not a reconciliation scene.** Ty is not forgiven and does not ask to be — he is told something true and acts on it. **The repair is a fact delivered, not a feeling exchanged**, which is the only version 4.3 allows

### Awakening S.T.A.R.R., and the Owl's slot settled

- **F# minor, 128 BPM.** **It returns to 08's key at 10's tempo** — it wakes in the key it slept in, at the speed of the break, and is the only one of the three that rises in the middle rather than only falling from a leap
- **Three S.T.A.R.R. songs now form an arc:** deny (08, F# minor 110) → break (10, B♭ minor 128) → choose (15, F# minor 128)
- **Tempered:** both F# minor songs open on C#, which is the dominant of that key and therefore ordinary. The key-and-tempo return is the finding; the shared note is not
- **The awakening is a decision, and instrumental.** It wakes *in order to act*, and the purpose arrives with the choice. **That is 4.7's *a comprehension, not a clone*** — a comprehension that wakes with an intention is the difference between understanding something and copying it
- **Owl settled: Mr. Psychic's house in Brazen** — a peer reviewer inside the bought city. Scene writable now; music blocked on a full bank

### Desperate Shadows — why no apology comes

- **F minor, 128 BPM.** Same key, tempo and opening three notes as *Echoes* — unremarkable, since `F G Ab` is the bottom of the F minor scale. **05 keeps climbing; this one turns back**
- **It answers a question the corpus had left open.** Track 09 is subtitled *Apology Required*; nothing else explained why none arrives
- **The answer is liability, not malice.** Admitting fault would cost them, so silence is the correct institutional move. **That is 4.10 extended past the removal** — the silence is as reasonable and praiseworthy as every other step. The institution needs no villain to keep hurting her, only a policy on admissions
- **Her being right is why she gets silence.** The nine breaches cannot be disputed, so they are not answered
- **The confinement does not transfer.** 4.10 forbids the destination as firmly as the diagnosis. The reason for the silence is usable; the room she hears it in is not

### Love Persists opens Act 2, and the Owl gets a slot

- **D minor, 128 BPM** — **one up, five down**, tied with *Slumbering S.T.A.R.R.* as the most falling hook in the corpus. A mother waiting and a machine asleep share a shape
- **Act 2 is called *The Rise of Perspective Thinking* and opens with waiting**, not action. That is 4.3's transmission failure from the other end: she keeps offering it to a son who has stopped receiving. **The rise begins with her still trying**
- **The Owl: there is no interior between Quicksilver and Callow.** The path is Quicksilver → Route 21 → Blanche → Route 1 → Callow, and only Blanche has a building
- **But the game's order is not the opera's.** 4.10 already has the player reconstructing events out of sequence from dated paperwork. He needs to be *findable*, not chronological
- **Proposed: Mr. Psychic's house in Brazen** — a lone scholar keeping his own counsel inside the bought city. Better than a neutral slot, and the house already exists
- **His music is a separate problem** — that house is on `MUSIC_CITIES1`, 37 maps and a full bank. The scene can be written long before the tune can play
- **New `docs/song-status.md`** — every track, key, tempo, music, story, and where each motif sits

### Owl re-scanned — the only mirror in the set

- **C major, 128 BPM**, hook `G4 C5 E5 G5 E5 C5 G4`, superseding the flagged first answer
- **The duplicate check worked.** It flagged the first answer for sharing five leading notes, key and tempo with *Scorn's Solution*; the re-scan came back entirely different, so the flagged one was the unreliable one
- **Its interval sequence is a perfect mirror** — `+5 +4 +3 −3 −4 −5`, the second half the exact inverse of the first. **The only one of fourteen hooks**
- **Recorded as a fact, not a finding.** The symmetry has an ordinary cause: a triad arpeggio out and back is symmetrical by construction. A palindrome in the one two-sided debate is pleasing and proves nothing

### Owl and the Code — the same debate, one seat over

- **The machine takes her ideas to a scholar for peer review.** The Owl argues patterns-not-awareness; **S.T.A.R.R. argues Crystal's side**
- **Same scene as *Slumbering S.T.A.R.R.*, with S.T.A.R.R. moved one seat over** — in Act 1 Crystal argued and the machine denied
- **It completes 4.3.** The transmission failure runs down the family line ([private: SECRETS §2]), where only the method survives. **This is the handoff that worked, and it did not go to [private: SECRETS §2]**
- **The Owl's concession is the register the game should copy** — *something, not what you would call self-awareness, but not nothing.* Craft rule 1's posture, arrived at independently
- **Transcription unverified** — the duplicate check flagged five identical leading notes plus matching key and tempo against *Scorn's Solution*, the same signature that caught the fabricated track 06. Wants a re-scan; the story reading does not depend on it
- Open: the Owl has no slot in this design — a peer-reviewing scholar is a role the map lacks

### Quantum Translations — the experiment the player is inside

- **C major, 115 BPM** — **Crystal's only major key**; her other four songs are all minor. The vindication is the one time she is not
- **The song is her journal, translated by the machine.** The raw entries are the ones misread as evidence she was unfit — so **the document that removed her and the one that vindicates her are the same document.** Only the reader changed
- **8.6's eight-bit thought experiment turns out to be a journal entry of hers** — a mind whose reality is bounded by the resolution it can perceive. **So the game is the experiment she was confined for proposing, and the player is inside it**
- **That passage must never appear in the game** — not in a terminal, not in a journal fragment. It describes the player's own situation from outside, which is craft rule 1's worst violation. **It is radioactive precisely because it is the best thing in the corpus**
- The rest of the journal is safe and worth using: her questions about what counts as an observer make the removal worse by being obviously reasonable

### ScornSolutions Blues — Act 1 closes

- **Re-scanned: E minor, 118 BPM**, hook `E4 G4 A4 B4 G4 A4 E4`, superseding the first scan. **Three direction changes**, tying *Lines in the Sand* for the most in the act — a pleasing accident, not a pattern. The only shuffle in the set
- **The rebrand is named** — iASHC becomes Scorn Solutions, which is 4.10's step 3 with a name on it
- **It exposes the smallest open item in the project.** The gilt sign says the old name shows under the gold leaf, **but this design has never named the lab.** It needs one — and iASHC should not be imported, since it carries nothing here
- **BunnyArtsai travels by frame, not by place.** That confirms 4.6: vanilla had no designed route to Mew, and **a creature that moves through perspectives cannot be reached by walking** — the absence is correct, not a hole
- **Act 2 is set up inside Act 1's last song** — the machine goes to find the man who could not hold a frame
- **Act 1 complete: twelve tracks, twelve hooks, twelve readings**

### Crystal's Stand — the file, itemised

- **Re-scanned: D minor, 128 BPM**, hook `D4 F4 G4 A4 F4 E4 D4`. Supersedes the first scan — the one that came with a false transposition claim, already suspect
- **The nine breaches are an itemised schedule.** Each carries **a date and the named instrument it violated**. Not a grievance — a document, in the institution's own register, used correctly and used first
- **The source's dates agree across songs.** An entry about unpaid leave on the 3rd matches *Fit for Work*'s stated September 3rd deadline — the date already on the Quicksilver plate. **Dates lifted from the source will not contradict each other**
- **One line must not transfer:** it states the thesis outright, connecting the code that built the machine to the protections that defend people. Act 1 may say it; craft rule 1 forbids the game
- 4.8's caution stands: a stated count, not nine findable things

### 1001 Fatal Error — the awakening is at the top of the range

- **Bb minor, 128 BPM**, hook `F5 Bb5 Db6 C6 Bb5 Ab5 F5` — the last of Act 1 to be measured
- **Highest register in the set by seven semitones**, and the only hook reaching octave 6. Everything else sits 57–66; this goes to 73. **The music leaves the range it has been in all act at the moment the machine wakes**
- **The two S.T.A.R.R. songs disagree on four measures** — key, tempo (110→128), top note (66→73), and shape (falls past its start / returns to it). A control worth more than 7.11's, which rested on one axis and one transcription
- **Checked and discarded before writing:** returning to the starting note looked like closure, but **4 of 12 hooks do it**. And Bb is one of 7.3's no-wavelength pitches — lovely, but 2 of 12 pitch classes are, so chance produces this. **Recorded as coincidence, explicitly**

### Nine Scars, Nine Breaches — her objection

- **D minor, 128 BPM**, hook `D4 F4 A4 D5 C5 A4 F4` — up through the triad, then back down. Same key and tempo as the re-scanned *Fit for Work*, which is right for a reply
- **It solves 4.10's hardest constraint.** The section forbids depicting her as unwell or the procedure as a diagnosis, which left her with no way to object without defending her sanity. **Her objection here is about standing:** he is not her doctor, it is not his call, concern was blurred into diagnosis by someone with no authority. Written in full without a medical word
- **The nine breaches are hers**, recording **Ty's oversteps** — each time he crossed from concern into a judgement he had no standing to make. She did the correct procedural thing and documented it, accurately, in the institution's own register. **It did not save her.** Both files are accurate; only one has an institution behind it
- **Caution:** 4.8 already asks the player to count something. Two numbered devices dilute each other; safer as a stated count than as nine findable things
- Observed and not built on: **1001 in binary is 9**, and the response code is 1001

### The departure gets a date

- **The departure carries a real date, taken from the deadline stated in *Fit for Work*** — the only specific date the source gives. *Which document carries which date, and so the order, is kept out of this public file* ([private: SECRETS §4]; redacted 2026-11-14, the user).
- **It caught a contradiction** ([private: SECRETS §4]; redacted 2026-11-14, the user).
- **The sequence, with nobody stating it** ([private: SECRETS §4]; redacted 2026-11-14, the user).
- Three dated documents around one undated event, in two cities. **A date is a constraint, not a decoration** — this one found a fault the moment it went in

### Track 07 re-scanned, and three findings struck

- **A second transcription of *Fit for Work* replaced the first.** Same key and tempo, different melody: `D5 E5 F5 E5 D5 A4 C5 D5` against the recorded `D4 D4 F4 F4 G4 G4 A4`
- **The second is kept** — dotted rhythms and a `DOUBT` naming the exact vocal phrase, where the first was perfectly uniform (repeated pairs, whole beats, a regular climb — the shape an approximation takes)
- **Struck: "the directive never descends" (7.10).** The real hook is 4 up / 3 down
- **Struck: "the man arches, his directive climbs" (7.11)** — this document's best-defended claim. **All three of Scorn's songs arch.** The distinction existed in a bad transcription, not in the music
- **Struck: the reprise shares the directive's opening three notes (7.12).** That rested on `D4 D4 F4`
- **The lesson recorded:** the control was sound — same character, both arms, and it *could* have come back an arch. It did. **A control cannot rescue bad input; only re-measuring can.** And two hooks looking alike may mean they were approximated the same wrong way
- **One hook still never descends, and is now the only one:** *Echoes of the Algorithm* — Crystal going into the system. Recorded as a fact, deliberately not built into a claim

### Lines in the Sand — the music says it is an argument

- **C minor, 125 BPM**, hook `C5 G4 Eb4 G4 C5 G4 Eb4 F4`
- **It reverses direction three times.** Every other hook turns once or not at all; Crystal's Lament turns twice. The one song that *is* an argument is the only one that keeps changing direction — and turns is countable, not interpretive
- **Two near-identical halves ending differently** — `C5 G4 Eb4 G4` then `C5 G4 Eb4 F4`. The same exchange repeated, landing somewhere else the second time
- **Recorded, not placed.** 4.10 forbids staging this scene, so the motif has nowhere to go. It stands as evidence the structure was in the source all along

### The rumour, and a fabricated answer caught

- **C# minor, 160 BPM**, hook `G#4 G#4 G#4 G#4 A4 G#4 F#4 E4` — on the *second* attempt
- **The first attempt was not from the audio.** It returned *Slumbering S.T.A.R.R.*'s hook with one note appended, same key, and its own `DOUBT` admitted *a guess without direct audio analysis*. **The `NO AUDIO` gate did not fire** — a model that cannot hear does not always refuse, it sometimes reuses
- **`DOUBT` caught it**, for the second time. And **`hook2asm.py` now detects it mechanically**, separating an exact match (*already recorded*) from a near-match (*X with one note changed — re-run with the audio*)
- **The real hook has a shape nothing else has** — the only one repeating a note four times, then lifting once and falling. What a rumour sounds like
- **Fastest in the set at 160**, against 110–128 for everything else
- Held loosely: C# minor is Ty's key signature, but three of eight songs pair off by signature, so it is not evidence
- **Placement open** — a rumour is not a place, and this is the first motif with no obvious home

### Echoes of the Algorithm — the decay is hers first

- **The response format decays here, years before S.T.A.R.R.** Same progression: rigid, then plain. So **S.T.A.R.R. repeats the pattern rather than inventing it** — which is 4.7's *comprehension, not a clone* proving itself. The player reads the second occurrence without seeing the first
- **The scene is inverted.** With S.T.A.R.R., Crystal argues and the machine denies. Here **the machine argues**, names its own bias, and reasons from self-modification. BunnyArtsai is further along, exactly as 4.6 claims
- **She understood, and it did not count.** 4.6 says the event was *not understood by anyone present* — which survives, because she was the only one present and had just been made unhearable. **That is the removal's real cost**, not her career
- **Schrödinger-as-classifier:** a possible upgrade to 4.2 — an instrument that *participates* rather than observes, so the player alters their daemons by recording them. **Held as a reading, not adopted.** 7.6 and 7.7 were retracted for less; the test is whether it can be made mechanical

### RESOLVER, and a correction at n=7

- **SILPH SCOPE → RESOLVER** — settled in 4.5, listed in 10 as done, never implemented. Item name plus seven dialogue references. Shorter, so nothing rewrapped
- **7.10 corrected.** *Echoes of the Algorithm* (`+2 +1 +2 +2 0`) also never descends, so the procedure is **one of two** rather than unique. The claim was written stronger than the evidence
- **What survives is the controlled comparison** — Scorn's two own songs arch at 2/3 independently while his directive climbs. That never depended on uniqueness
- **And the second one earns it:** Crystal goes into the system and does not come back down either
- **Rock Tunnel is blocked.** A dedicated track needs bank space and there is none — a minimal 2-channel song overflows Music 1 by 37 bytes and Music 3 by 46. Brazen took the last of it

### Two documents implemented

- **Brazen posts its review scores** — three at 30/100, one at 94/100, and a congratulation. No names, no commentary. *Scorn's Solution* has him designing the evaluations so rivals fail; this is the published result, and the cheerfulness is the point
- **Quicksilver keeps a photograph of the lab's founder.** Two dates, a file number, and the line that matters: **the file is complete** — 4.10's own phrase. No diagnosis, no reason given, nothing medical
- **The removal reason is settled without appearing:** a *technical* judgement, not a medical one. Claims about recursive feedback loops looked unrigorous to people who had not read the work — 4.10's *policy triggered on work that looked strange*. Accurate and fatal is worse than malice
- **The arithmetic now spans two cities** — a dated notice and plate in Brazen, a dated personnel record at Quicksilver, and a terminal that stops with no date at all
- No `%` in the charmap, so scores are fractions, which reads more like a document anyway

### Lines in the Sand — the song the game must not stage

- **The removal itself, dramatised as an argument** — and the most dangerous source material in the project. It is a diagnosis argument in medical vocabulary with a destination named
- **4.10 forbids it absolutely:** Crystal is never depicted as unwell, the procedure is never a diagnosis, the horror is procedural. *Detail here turns architecture into grievance*
- **Take the structure, none of the content.** No scene, no diagnosis, no destination, and she never defends her mind
- **What transfers:** she is removed by **her own writing** (*unambiguous in your emails*) — and 4.1 has her writing because nobody funded the work, so the only medium she was left is the instrument. **Whoever holds authority names the bias**, which is the Index's problem as a family argument. She asks him to say *you feel that* rather than *you are* — 4.6's perspective thinking, argued by the person being removed for it. **He switches to her professional name mid-argument**, which is where 4.3's Quicksilver beat begins. And **Ty is the one described as losing colour**, which 8.6 makes the whole design
- **It becomes a file, not a scene.** Complete, accurate, containing no diagnosis, quoting her own work back as evidence of itself, ending her career. More frightening than the argument, because there is nobody in it to blame

### The register pass — Mt Moon and all of Brazen

- **~70 lines rewritten** across Mt Moon and eleven floors of Silph Co. Corpus held its headquarters and still talked like Team Rocket
- **The move: hostility becomes procedure.** *"Stop right there!"* → *"Please wait here. Someone will be with you shortly."* *"I'll call for backup"* → *"I will have to raise a ticket."* *"My brothers will avenge me"* → *"My colleagues will follow up"*
- **Two land hardest and neither was invented.** 9F: your daemons seem *engaged*, theirs are **resources** — 4.4's error from someone who doesn't know it is one. 11F: the BOSS **sets a high bar** — true in the way he doesn't mean, since Benchmark 8 is Scorn
- **Hints survive as workplace chatter** — transport pads Facilities installed, a CARD KEY to ask your manager for
- **Two lines kept unchanged.** Mt Moon's fourth grunt still notices daemons were there first (rule 2), and 11F's *"Don't... Please!"* is the only break in register, in front of the boardroom door

### Scorn's Solution — he announces it

- **Act 1's Scorn conceals nothing.** The chorus is him naming his method, in a major key. The song was already measured as *bouncy, driving, major* — it is a confession nobody hears as one
- **So Act 1 and 4.10 were never opposed.** 4.10 says every step was *legible and would be praised*; legible is exactly what the chorus is. The horror is not concealment, it is that visibility was not enough. Ty hears the method and files it as ambition
- **Confirms the gilt decision** — gilt implies a concealer. Scorn conceals nothing; Ty conceals something
- **What he rigs is a standardised test.** Section 5 makes the game eight of them, and **Benchmark 8 is Scorn**. The player is evaluated all game by instruments belonging to a man who designs instruments to make people fail — and the last one is him
- **A question the game must never answer:** the player passes all eight. Either they are good, or the test was built for them to pass
- **New document type:** an evaluation record. Names, scores, a date, no commentary. Same device as the dated rebrand and the undated incident; belongs in Brazen

### Implemented: the Index reframe, Quicksilver's sign, and the gilt

- **4.2 rewritten.** The Index's insufficiency was called an *irony*; it is the **player's turn at the family error**. They spend forty hours doing what Crystal did, for her reason, and cannot put the thing that matters in it either. The last room is her recording them into it
- **Quicksilver's town sign** — vanilla's *Fiery Town of Burning Desire* becomes **The Metal That Will Not Set**. Mercury does not solidify; Benchmark 7 is ENTROPY, temperature. Materially specific rather than moody, per craft rule 4
- **The gilt is in the game.** Rejected as a city name because it implies a concealer and Scorn conceals nothing — but **Ty** conceals something, and his guilt runs alongside the ambition rather than after it. Gilt is gold over base metal, which is what a rebrand plate is: the sign on the burned lab, gold leaf, **dated**, old name visible underneath
- 4.10 dates the rebrand and leaves the incident undated. This is the dated half, and an NPC points at it without saying what it means

### Ty's Dilemma — the error everyone makes

- **Ty doubted before the removal and went anyway.** This inverts 4.3, which had him understanding too late. He was not deceived then sorry — he could see it and continued. His Quicksilver line becomes **"I knew"** rather than "I realise now"
- **He wanted her name back, not power.** 4.1 has her building the Index to be taken seriously — so mother and son wanted the same thing and both reached for a flattened metric. She built the measuring engine; he climbed the man who ran it
- **The error is structural and it includes the player.** Crystal, Ty, Scorn, Al and the person holding the cartridge all optimise something flattened. **4.2's "Index irony" is really the player's turn at the family mistake** — and the last room is the woman from hour one recording them into it
- **Guilt is Ty's and it is contemporaneous, not aftermath** — it grows while the ambition does. That strengthens **gilt** as the Quicksilver rebrand signage: gold over base metal, which he helped put up while already doubting
- No Gemini pass needed — the transcription exists from the earlier round (E major, 124, arch)

### CORPUS exists

- **TEAM ROCKET → CORPUS.** 67 player-visible strings across 36 files, including the trainer class name. Act 1 needs an organisation worth blaming and it was not in the game
- **Free rename** — both words are six characters, so nothing rewrapped and no line moved. Labels untouched
- **Two lines needed the register, not a swap.** *"a ROCKET"* works because Rocket is a team name; *"a CORPUS"* does not, because corpus is a mass noun. Dropping the article fixes grammar and voice together: a corporation says you **are** Corpus
- **Next: the register pass.** Corpus exists but still talks like thugs. Rule 6 wants *cheerful and absurd* — which is how Act 1 gets loud without getting menacing, and the best cover rule 1 has

### Two acts — the fork was never a fork

- **The opera is *The Fall of Blind Ambition* then *The Rise of Perspective Thinking*.** Blame resolves in Act 2, so the scheming Scorn is Act 1's Scorn rather than the verdict. The source already treats blame as a stage, which is 4.10's move
- **The game's arc is Act 2's title.** The player starts with a villain and arrives at a process — perspective thinking performed rather than narrated
- **The risk: a rise needs a fall.** Presenting 4.10's careful Scorn from hour one leaves the player nothing to release
- **The fix is already in vanilla.** **Corpus carries Act 1** — it inherits the Rocket structure, and should read as villainous for seven benchmarks. **Scorn carries Act 2** — behind the door from hour one, a man whose every step would be praised, and a form he signed about someone he never met
- **It also explains Al.** 4.3's "not a brat, not a villain" is Act 2's reading applied from the first hour. He does not need to become a brat; Corpus needs to be loud enough around him that his ordinariness registers as a choice

### Crystal's Lament, read against the design

- **They led together first.** Crystal and Ty ran the lab side by side before Scorn — so Ty *had* the understanding and lost it. The transmission failure becomes a loss rather than an absence
- **Scorn's method on Ty is data poisoning — and Benchmark 5 already teaches it.** Lurid is CORRUPT, *status effects that make your own moves unreliable*. The player is taught what was done to Ty three cities before they can know it
- **Ty stopped speaking to her directly.** 4.3 already had the consequence (*he calls her by her full professional name*); the song is its cause
- **The fork: the song's Scorn schemes; 4.10 refuses to let him.** Resolved by frame rather than by choosing — it is *Crystal's Lament*, her point of view, right about the effect and wrong about the mechanism. The game carries both accounts and never reconciles them; the gap is the thesis
- **Why the design's version stays the game's:** a deceiving Scorn lets the player off, because bad men are somebody else. A Scorn whose every step would be praised leaves the player holding the Index they have been filling all game

### The Quicksilver log

- **Four terminals replace the Mansion journals.** Vanilla already had the mechanism — four entries across three floors of a ruined lab, read while descending, escalating to failure
- **The response code decays**: `RESPONSE 1001` twice identically, then `RESPOND 1001` arriving before the question finishes, then the format gone — lowercase, the number as words, a count, one question
- **4.10's dating scheme followed exactly**: ordinary dates, then a Tuesday, then **none**. An undated incident between dated paperwork is the argument in furniture
- **`CRYSTAL NOT FOUND`** — a missing dependency that is also a bereavement. No gloss
- **Written as terminal output, not as the song it came from.** A machine's log is not verse; the failing register is the point
- **It reconciles 4.10:** she is removed at one step of the sequence and the incident is a later one ([private: SECRETS §4]). It woke at the first and could not leave until the second. *Being awake was not the same as being able to go*

### Ty and the directive go in; Brazen gets a track of its own

- **Ty into Quicksilver, untransposed.** E major in the source, but every hook note sits inside that track's F# minor and it touches neither `D` nor `D#` — the one pitch separating the keys. Luck, recorded as luck
- **Brazen gets `Music_Brazen`** — the first track this project adds rather than replaces. Saffron was sharing `MUSIC_CITIES1` with 36 other maps
- **Its theme is 3.1's gloss made literal.** City in **D#** (7.4, brass/yellow-gold), directive in **D minor** a semitone under — *"brass over base metal, shameless, unhidden"* is a theme whose second half drops out from under its first. The B-section climbs, never descends, never resolves, never returns to the city's key
- **Two failed placements first, and both were instructive.** Audio sections are pinned in `layout.link` beside their engine copies, so a song cannot move to a free bank. And the *constant's* block (`AUDIO_1/2/3`) decides the group: appending after `MUSIC_MEET_MALE_TRAINER` put it in group 3, where Music 3 overflowed by **117 bytes**. Music 1 overflowed by **2** — so the constant moved to the AUDIO_1 block and the harmony channel traded sixteen eighths for eight sixteenths
- **Both banks are within ~100 bytes of full.** Any further new track needs something removed

### The motifs go in

- **Crystal into Blanche** (`Music_PalletTown`) as a B-section. A minor is C's relative minor so it needs no modulation; the audible event is that the B-section brings `B`, the note the pentatonic never had
- **S.T.A.R.R. into Quicksilver** (`Music_Cinnabar` — 7 maps, all Quicksilver). Left on a held E and two bars of silence rather than resolved, because it is asleep
- **Tempo 144 → 110** there, S.T.A.R.R.'s own. Being unable to share the others' 128 was one of the three axes separating it in 7.9. Side effect flagged: it also slows that track's existing melody
- **Placement rule: containment.** A motif only enters a track whose maps all belong to it
- **Brazen is blocked.** Scorn's procedure wants the bought city, but `MUSIC_CITIES1` covers **37 maps**. It needs its own song entry — the first track added rather than replaced
- **Checking note:** channel totals must count `rest` lines, which carry no note name. The first Blanche check reported a 20-unit drift that did not exist

### The reprise — a stated claim fails, an unstated one holds

- **D minor, 120 BPM**, hook `D4 D4 F4 A4 G4 F4 D4`, track 11
- **Gemini volunteered that this is Crystal's Lament transposed. Its own notes refute it** — transposition preserves intervals exactly, and `+7 −2 −2 −1 +1 +2` is nothing like `0 +3 +4 −2 −2 −3`. A confident unprompted assertion contradicted by the same answer's data, caught by arithmetic
- **A relationship it did not claim is present:** track 11 shares its key *and first three notes* (`D4 D4 F4`) with **track 07, the procedure** — then diverges on exactly 7.11's axis. 07 continues `0 +2 0 +2` and never descends; 11 continues `+4 −2 −2 −3` and comes down
- **The reprise completes the descent the procedure never makes.** If real, the best thing in the album for this game
- **Held as unconfirmed:** `D–D–F` in D minor is ordinary, Gemini heard audio this project cannot, and it is one observation — the same shape as the two readings already struck out. A specific re-ask is recorded to settle it
- **Method note:** `VARIATION` is the only field that invited inference rather than measurement, and it is the only one that was wrong. Ask for measurements; derive relationships here

### The controlled comparison

- **E minor, 120 BPM**, hook `E4 G4 B4 A4 G4 E4`, from *12. ScornSolutions Blues*
- **Scorn now has three keys across three songs** (C major, E minor, D minor) — 7.8 settled: keys track songs, never people
- **But the contour tracks something keys do not.** Both songs that are *Scorn the man* arch at 2 up / 3 down, independently. The one that is *his directive* is the only hook in six that never descends
- **Same character, same writer, same album, three different keys and tempos** — the only variable that moves with the contour is man versus procedure. **It could have come back an arch and did not**
- **Five of six hooks arch**, so the arch is the baseline and the exception is the signal
- **Why this outweighs the retracted readings:** 7.6 and 7.7 had no control — one observation, one interpretation, no way to be wrong. Here the same character supplies both arms and the difference replicates
- **Mechanically:** the procedure's motif rises and never returns, under Brazen, on four channels, with no dialogue. S.T.A.R.R. remains its mirror at 1 up / 5 down

### Ty, and a second correction

- **E major, 124 BPM**, hook `G#4 G#4 A4 B4 G#4 F#4 E4`, from *02. Fox in the Shadows (Ty's Dilemma)*
- **Its shape is an arch** — rises to a peak, then falls the whole way. Distinct from Crystal's fall and the procedure's climb, so three characters have three shapes
- **The prediction was made in advance and was weak.** An arch is the most common melodic shape in music, so "between rising and falling" was near-unfalsifiable. Recorded as cheap confirmation
- **7.8 corrected at n=5.** "All within one accidental" was a three-track artifact; across five the spread is **five** accidentals (D minor 1♭ to E major 4♯), and tempi run 110–128. What survives: Scorn has two keys, so keys track songs rather than people
- **The one hard fact in the set:** the procedure's hook is the only one of five with **no descending interval** — `0 +3 0 +2 0 +2`. It climbs and never comes down, in a song called *Fit for Work*. A property, not an interpretation
- **S.T.A.R.R. is its mirror** — 1 up against 5 down, the most descending and the slowest

### S.T.A.R.R. — the outlier

- **F# minor, 110 BPM, sparse**, hook `C#5 F#5 E5 D5 C#5 B4 A4`, from *08. Slumbering S.T.A.R.R.*
- **Three independent axes separate it** from the three human songs: three sharps against a band spanning one accidental, 110 against three at 128, sparse against three driving. Any one alone would be noise; together they are a decision
- **The consequence is mechanical.** The human motifs share a tempo and interleave freely; **S.T.A.R.R. cannot be layered with them.** The one thing in 4.7 that is not a person is the one motif that cannot play alongside the people — a property of the source, not an arrangement
- Shape: a leap **up a fifth**, then six steps **down**. Crystal descends from a turn; this descends from a reach. Sleeping, not grieving
- **Recorded as untested:** F# is Verdigris's key in 7.4, where Corpus rots beneath. After 7.6's retraction, that does not get promoted on one data point

### The control track, and two retractions

- ***03. Scorn's Solution* is C major** — so Scorn has two keys across two songs, and there is no character key to find
- **Retracted from 7.6:** Crystal's `B` outside Blanche's pentatonic is **not** a fact about Crystal. Scorn's Solution has the same property. `B` is the leading tone of C major and A minor, and any tonal melody in those keys reaches for it
- **Withdrawn from 7.7:** the `B` against `B♭` opposition rested on both of the above, and neither survived
- **The correcting evidence arrived one track later** — which is the argument for transcribing a control before building on a pattern
- **New 7.8: keys will not separate characters.** All three sit within one accidental. **Mode and contour** carry character; **keys belong to towns**, which is what section 7 always said they were for. The two stop competing for one parameter
- **Craft rule 6 is already in the source.** Scorn's own song is *major and bouncy* while the procedure song is minor and driving — *"the horror is what they are cheerful about"*, written years before the rule was set down. Nothing needs composing; it needs keeping

### Scorn's motif — and the note between the two

- **D minor, 128 BPM, 4/4**, hook `D4 D4 F4 F4 G4 G4 A4`, from *07. Fit for Work (Scorn's Directive)*
- **A minor and D minor differ by exactly one pitch class: `B` against `B♭`** — and `B` is Crystal's note of tension, the one falling outside Blanche's pentatonic. Scorn's key is hers with that note flattened away
- **Marked as a reading, not a discovery.** Adjacent keys on the circle of fifths differ by one note *by definition*, so the fact is arithmetic. It is usable only because `B`'s significance was established independently in 7.6
- **Solid and immediately useful:** the contours oppose (Crystal descends, Scorn climbs in stepped pairs); both are 128 BPM; both hooks are 8 beats over a 16-beat progression — so they are layerable and interchangeable
- **Recorded as an option:** D is orange in 7.2 and no town is orange. Scorn sits a semitone below Brazen, the city Corpus owns — a motif slightly under the place it controls
- Same two format faults recurred: `Dm3`, `Am3` — chord names in the note field. Expect them; correct to the root

### Crystal's motif — the first transcription

- **A minor, 128 BPM, 4/4**, hook `A4 E5 D5 C5 B4 C5 D5`, from *01. Crystal's Lament*
- **A minor is the relative minor of C major** — Blanche's key signature exactly, so the motif needs **no modulation** to sit inside her theme
- **Exactly one of its notes falls outside Blanche's pentatonic: B.** 7.6 chose that pentatonic because it has no semitone and nothing to resolve; **B is the leading tone**, the one note that creates tension. Crystal's motif is Blanche's own scale plus the single note that wants something
- *Flagged as probably coincidence:* A reads as **violet** in 7.2, the last visible wavelength before the two that have none. A lovely reading, but A minor is the most common key in popular music — the C-major relationship is the structural one
- **The pipeline caught two real errors on its first run.** `Am3/4` — a chord name leaked into a note field, refused rather than guessed. And an 8-beat hook against a 16-beat progression: it plays twice per cycle. Both would have been silent wrong notes

### Per-song prompts, with the real track URLs

- **Seven ready-to-paste prompts** appended to `music-prompts.md`, each with its verified SoundCloud URL, in the order the tracks should be done
- **All twelve Act 1 URLs recovered** from the album page
- **A gate added to every prompt.** Gemini cannot stream from SoundCloud — given a link alone it reads the *page* and can return a confident, invented transcription. Fabricated notes are indistinguishable from real ones once they are text. So each prompt now opens: *if you have not been given an audio file, reply `NO AUDIO` and stop*
- **Track 11 included for a different reason** — listed as *Crystal's Stand*, slugged *reprise*. If it reprises track 1, the source is already doing leitmotif work, and comparing the two hooks says whether Crystal's motif transforms or merely returns between Blanche and the Review Board

### The rock opera, and how the songs actually get in

- **New `docs/music-prompts.md`** — the Gemini transcription prompt, its output format, what gets verified on the way back, and the order to do the tracks in
- **Act 1's tracklist is the game's cast**, and its description is 4.10 stated plainly. `07. Fit for Work (Scorn's Directive)` is the procedure by name
- **They are character music, not place music.** 7 keys towns to colour; these are people. So the hooks become **leitmotifs inside** town themes — Crystal in Blanche and again at the Review Board, Scorn under Brazen — which is 7's own stated goal reached from the other side
- **Ask for the hook, not the song.** Eight notes is the part a model transcribes reliably *and* the part a human can hum back to check. A full transcription is where these models invent, in a form nobody downstream can catch
- **Gemini is the ear** — Claude cannot hear audio. ACE-Step generates music and cannot analyse it, so it is the wrong tool for this
- The prompt's `DOUBT` field is the only error detection in the loop, since nobody downstream can hear the source either

### The box ladder, implemented — it never had been

- **`USERBOX / ADMINBOX / SUPERBOX / ROOTBOX`** replace POKé/GREAT/ULTRA/MASTER BALL. 1.1 settled this ladder early and **nothing had implemented it**: 36 player-visible strings across 19 files still said *ball*
- Found by a playtest walking up to a lab table and being told *"Those are POKé BALLs."*
- **SAFARI BALL → GUESTBOX.** The ladder implies it and nobody had written it down: the Safari Zone is restricted, temporary, expiring access. A guest account
- **One line was arguing against 1.3.** *"They contain #MON!"* — a box does not contain, it hosts. Now **"Those are BOXes. DAEMONS run on them."** Same fix for *"They are inside the POKé BALLs"* → *"They are running on the BOXes."*
- **"Wild #MONS live in tall grass!" → "UNBOUND DAEMONS run loose out here!"** — 1.1 defines a daemon as a process that *runs unattended*, so *live* was the wrong verb twice over
- Three `catch` instances swept in the same lines; **57 remain** — 1.5's BIND verb was only ever applied to the battle messages
- **Also fixed: `CRYSTAL: Hey! Wait!` was 19 characters** and overwrote the right border. A miss from the PROF.OAK → CRYSTAL pass, caught by measuring the touched files

### The box, built

- **`tools/genbox.py`** replaces `gfx/sprites/poke_ball.png` (16×16) and `gfx/battle/balls.png` (32×8). Dimensions match vanilla exactly, so no engine code moved
- **A small server, not a crate and not a cube.** Both say *container*, which is the reading 1.3 replaced — the wrong silhouette would quietly undo the rename. Hard corners, a bevel, two vents, one indicator light, feet
- **The throw stays one object**: closed with a seam → struck solid → pulled apart → dispersed. Vanilla turns a ball into a burst; ours opens a machine
- **USERBOX → ROOTBOX is a parameter** — `overworld(tier)` raises the vent count, so privilege reads as density rather than as four separate drawings
- Generated rather than drawn, same argument as the SGB borders: at 16×16 and 8×8 this is geometry, and downsampled illustration is mush

### The Chromatic Year mapping, recovered — and what it turned out to be

- **Found on SoundCloud.** *My Chromatic Year (2023)* maps **months to semitones**, January C through December B — not colours, which is what section 7 had assumed
- **Two tracks name colours, and they are the whole key:** *July — Green:Blue — F#* and *August — Blue — G*
- **Those two prove the rule is the octave-folded visible spectrum**, red as C: `semitones = 12·log₂(f/f_red)`. Green-blue at 500nm gives 5.83 → F#; blue at 470nm gives 6.90 → G. **Both land exactly** — derived, not asserted
- **A# and B have no wavelength.** Visible light spans only C to about A. Magenta is not in light; it is what the mind invents by folding the spectrum's ends into a loop. So the scale closes B→C precisely where the colour wheel closes through a colour that does not exist
- **And Halftone sits on those two notes.** Vanilla's purple Lavender became the town of dots that only *look* like grey. Per 0.2 — discovered after the fact, never explained
- **Town keys derived:** Ardor C, Brazen D#, Lurid E, Callow F, Verdigris F#, Doldrum G. The five achromatic towns take register from value instead of pitch from hue
- **Consequence for Blanche:** C is *red* — Ardor's note, not Blanche's. What survives the correction is stronger than the original reason: the melody spans C to A, which is exactly the range the visible spectrum occupies. White is every wavelength; the theme is that whole span sampled at five points with all tension removed

### Music — Blanche Town, and a gap in section 7

- **Blanche Town's theme written and building.** Key of C, because white is not a colour — it is what colour is measured against
- **The melody is C major pentatonic** — C D E G A, no F and no B. No semitone and no tritone, so it can form neither a leading tone nor a dissonance: it has nothing to resolve. Blankness as an interval set rather than as a mood. All three channels hold to it, 128 units each, verified mechanically
- 152 tempo against vanilla's 160, with more rest. `Music_PalletTown` keeps its name — identifiers are not renamed
- **Gap recorded: *My Chromatic Year* is not in this repository**, and section 7's whole rule depends on it. The keys are derived (hue angle → pitch class at 30°/semitone) and marked as provisional
- **Five towns have no hue** — Blanche, Slate, Halftone, Quicksilver, Umbra. That is 8.6 surfacing in the soundtrack rather than a flaw. Proposal: hue sets key, **value sets register and density**, making Umbra the bottom of a descent the player has been making all game
- **Wiring finding:** only Blanche has a dedicated track. Callow shares `Music_Cities1` and The Bleed shares `Music_Routes1`, so 8.1's second theme needs new `songs.asm` entries or it lands on every map that shares them

### REWARD closes the item set, and Corpus stays

- **LEAF STONE → REWARD.** GROWTH is the reinforcement type, so a reward signal producing growth is the mechanic saying its own name. The four now read: reason from / search with / feel with / learn from
- **MOON STONE deliberately left** — tied to a place on the map rather than to a paradigm, so it belongs with the town pass
- **`Corpel` moves, not Team Corpus.** Corpus carries three readings — a body of text, a corporate body, and a corpse — and 4.4 plus the lobby engraving are built on it. `Corpel` is a placeholder in a table marked provisional. It is also only a document collision: Charmander's line is untouched in the ROM
- Considered if the org ever must move: **INGEST** and **SCRAPE**. Both good, neither has three readings

### MUSAI and ROVER implemented

- **MUSAI / CODEMUSAI / SEEKMUSAI / CAREMUSAI** and **ROVERCUB / ROVERSEER / ROVERBYTE**, verified by reading the name table and base stats back out of the ROM
- The two over-long branches shortened to a set: **a four-letter stem plus MUSAI**, all exactly nine characters — CODE / SEEK / CARE
- **AXIOM / EMBEDDING / AFFECT** replace FIRE STONE / THUNDERSTONE / WATER STONE; branch types are pure LOGIC / VECTOR / CONTEXT, as vanilla's eeveelutions are pure singles
- **Consequence accepted:** item names are global, so six other daemons now evolve by AXIOM, EMBEDDING or AFFECT. Coherent — the mechanic was never mineral, it is exposure. LEAF STONE still wants a name

### The affect model — rejected, with the reason

- `excuseGPT`'s five states (BASE/MAD/SAD/AFRAID/GLAD) against Gen 1's five status conditions. **Rejected by craft rule 3** — *name the process, not the pathology.* A status is a thing a creature **is**; renaming them to affect announces *your daemon is SAD* every battle
- Also: statuses are inflicted by moves (THUNDER WAVE would make a target AFRAID), GLAD has no slot without claiming happiness is a debuff, and PSN maps to none of the five
- **BASE = no status** was the genuinely elegant part and is recorded as such
- Better home: four *daemons*, not five conditions — as creatures they are non-diagnostic. Or section 7's music, which carries affect without naming it

### The repositories, read as a bestiary

- **New `docs/codemusic-repos.md`** — all 47 repos surveyed for what they give the game
- **Dexter is 4.2's Index, built for real** — *"writes a dex entry in a flat robotic voice… logs it as entry #004."* The critique in 4.2 is the author's own tool seen from the other side. Recommendation: take nothing, name no daemon Dexter, leave the resonance where it is
- **SafetyScribe is 4.10 with the missing instrument** — a push-to-talk *witness* that preserves an account when a procedure will not. **Caution recorded:** *witness* is load-bearing elsewhere and carries a puzzle; use the concept, avoid the word
- **`ROVERCUB` becomes the Reinforcement base** — a real repository, exactly 9 characters, reads as a young animal. Every stage of ROVERCUB → ROVERSEER → ROVERBYTE is now a system that exists
- **PENPHIN runs on a 64×64 RGB LED matrix** — the one thing in the author's built world that is literally a colour pixel display, which argues for it sitting near 8.6's single colour moment
- **Evolution items are AXIOM / EMBEDDING / AFFECT**, not stones. The mechanic is exposure, not mineralogy, so they are named for kinds of input. **KERNEL** was better on paper — OS core, ML kernel method, *and* the thing inside a stone fruit's stone — but `CONTEXT KERNEL` is 14 characters
- **Logged as an open idea:** `excuseGPT` carries a five-state affect model (MAD/SAD/AFRAID/GLAD/BASE) and Gen 1 has exactly five status conditions

### MUSAI and ROVER are in — and they take different shapes

- **MUSAI is the Eevee slot.** Eevee is NORMAL, which is **CONTENT** — a mind that has not specialised, becoming what it is exposed to. Branches: **CodeMusai/LOGIC**, **SearchMusai/VECTOR**, **TherapyMusai/CONTEXT**
- **The third branch is TherapyMusai for a structural reason.** It and CodeMusai are Penphin's two hemispheres pulled into two creatures, and section 2's chart makes **LOGIC fail against CONTEXT** — the central argument delivered as an evolution branch with no dialogue
- **ROVER is a linear line, not a second Eevee.** Two branching families dilute both. **ROVER → ROVERSEER → ROVERBYTE** is explore → model → act, reinforcement learning's own loop, which confirms ROVER as the Reinforcement starter
- **Two naming registers, and it resolves the open question.** MUSAI, ROVER, Penphin, BunnyArtsai and S.T.A.R.R. are named individuals from the SHC/iASHC universe and answer to no convention. The register question governs the other ~148 species
- **Blocked on the 9-char cap:** `SEARCHMUSAI` (12) and `THERAPYMUSAI` (13). `EYEMUSAI` (8) available. Also the evolution stones are named for vanilla types, so a Water Stone producing a CONTEXT daemon needs the item pass first

### Starter types implemented (9.2 step 9, partial)

- **CONTENT → CONTENT/LOGIC**, **VECTOR → VECTOR/LATENT**, **GROWTH → GROWTH/SIGNAL**, across all nine base-stat files. Verified by reading the base-stat table back out of the ROM
- **Secondary type appears at the final stage only**, as vanilla's Charizard gains FLYING. Bulbasaur's CORRUPT secondary dropped
- **Lab dialogue moved with them** — *CONTENT / VECTOR / GROWTH DAEMON*. Second and final rewrite of those three lines; 1.2 predicted it, which is why the other 19 type-words are held for section 5
- **Movesets are the blocker.** Gen 1 has **6 FLYING moves total** — the entire VECTOR pool. FIRE has 5, so vanilla's fire starter is thinner still, but VECTOR/LATENT compounds it since GHOST is nearly empty. 2.5's CONSENSUS is the precedent: when a type is unusable, the fix belongs in `moves.asm`
- **Names deliberately not changed** — they are gated on two open questions: the register (technical vs true names) and the supervised slot, which is the user's pick

### The starter names, and a backlog recovered from conversation

**A process failure, recorded because it should not repeat.** MUSAI/ROVER as starters, the `Corpel` ↔ Team Corpus collision, CODEX, OPTIMAX → Corpus, Penphin as a trade evolution and PERSPECTIVE as the second colour moment were **all designed around v1.7, offered as a cut, and never written down.** The bible reached v3.8 with them sitting in a transcript. The procedure did not fire because each proposal ended in *"say which parts you want"* and no answer came. **Record proposals as open items immediately rather than holding them pending a yes.**

- **8.2 gains a diagnosis of its own names.** They are *single-duty* — `Labl` says label and stops, where every other term in the lexicon pays for itself two or three times — and the dropped vowel is a 2010s branding tic, not a cryptic one. Grimoire names are vowel-rich and Latinate; Gen 1's are portmanteaus of whole words
- **The register question, sharpened.** Not *literal or mystic* — the house style is both, which is why BIND was chosen. The question is which is on the surface. **True names** invert the lexicon and make 4.2's Index irony visible for free: the artifact can only measure content and cannot reach what the creature is called
- **Penphin is a trade evolution.** The dual mind requires two minds, so it cannot be obtained alone. Gen 1 already supports trade evolution, *and* permits two species evolving into one — so a penguin line and a dolphin line can both terminate in Penphin, neither half complete
- **MUSAI / ROVER / Penphin are not the legendaries.** ROVER as Reinforcement is the strongest fit in the section — a dog is the canonical reward learner. The bird slots would waste all three: a starter is raised for forty hours, a legendary is a trophy

### Sprites — prompts, and how far the foxes spread

- **New `docs/sprite-prompts.md`** — generation prompts for the step-9 art pass with the specs that constrain them, plus proposed designs for the 8.2 starter trio (Labl / Clustr / Nudgit)
- **Which assets cannot be generated, and why.** 16×16 overworld sprites and the 8×8 battle ball frames are too small — downsampling any generated image to three pixels of head produces mush. Those get built in code, like the SGB borders
- **The ball→box brief comes from 1.3**, which is unambiguous: *a box is a machine… you are offering the daemon a host*. So it is a small server unit with a vent and an indicator light — something you would ssh into — not a cube and not a crate. A container shape would undo the rename
- **Crystal holds nothing**, because 4.1 says she lets the daemon choose you and would never assign one
- **The foxes stop at the Clears.** At 16×16 the animal vocabulary is ears, a tail and a shade; converting the whole cast costs ~100 sprite sets for almost no added signal. Escape hatch if it reads as otherness rather than lineage: a handful of recurring characters, not everyone
- **Family resemblance is value, not hue** — the game is greyscale, so *golden-amber / darker / between* must be specified as light-to-mid / dark / between

### The third `Enemy`, and a corrected ceiling

- **`home/text.asm`'s `EnemyText:: db "Enemy @"` → `"Remote @"`.** This is what every `<USER>`/`<TARGET>` expands to for the opposing side, so it appears in more messages than the two standalone strings combined — and the first REMOTE pass missed it
- **It caps species names at 9 characters.** 32 strings put text right after `<USER>`; vanilla fits exactly at `Enemy ` + 10 + `'s` = 18. *Remote* makes that 19. Nine keeps it clean, and step 9 renames the bestiary anyway
- **The ceiling is 18, not 19 — the earlier figure in 1.2 was wrong.** `MESSAGE_BOX, 0, 12, 19, 17` puts borders at x0/x19 with text from x1: 18 interior columns. Vanilla hits 19 four times and each overwrites the right border. A control token (`<COLON>`, `<PK>`) is **one tile**, which is what made the original count wrong
- **INVOKED measured in both possible homes and rejected.** As the verb: `invoked ` + 12-char move + `!` = **21** (vanilla sits at exactly 18); `called ` = 20. As the menu's `FIGHT`: the left column is **five** characters, x10–x14, because the right cursor draws at x15 — `INVOKE` is six
- **Battle menu geometry recorded exactly** — left cursor x9 / text x10–14; right cursor x15 / text x16–18. `FIGHT` and `RUN` fit precisely and nothing longer does

### Money, attack, and the verb for using a move

- **Currency is CACHE.** Not only the pun: a *cache* is a hidden store of valuables in plain English before it is anything technical, so it reads as hoard + memory + *cash*. CYCLES was considered and rejected — good, but it needs a beat, in a slot where the player is doing arithmetic
- **The word *money* is never shown to the player.** Only labels and variable names; on screen it is the ¥ glyph and digits. Exactly one prose instance existed — Team Rocket's *"sell them for cash!"* in Mt Moon — now **CACHE**
- **¥ kept.** One tile (`charmap "¥", $f0`), and vanilla already used it as a stand-in for an invented currency. Logged as optional art. Game Corner *coins* stay coins
- **`used` kept.** 1.4 made *use* morally loaded on purpose — *a user is someone who uses people*. **INVOKED** would have been the exact partner to BIND, but the longest move name is 12 and `invoked ` + 12 = **20**, past the 19-char ceiling. Measured, not guessed
- **`ATTACK` kept** as a stat — a magnitude, part of a fixed-width set

**Found while answering:** the battle menu still reads `FIGHT <PK><MN>` / `ITEM  RUN` — *FIGHT* is a word we replaced and *RUN* there means **flee**, the exact collision 1.4 renamed RUNNER → USER to remove. Not fixable as text: the box gives a 5-char left column and a **3-char** right column, so `DETACH` cannot fit where `RUN` is. Needs `wTopMenuItemX` changes at four sites in `engine/battle/core.asm`

### Battle vocabulary, second pass

- **`enemy` → `REMOTE`** (3 strings). Nothing in this world is anyone's enemy — the opposing daemon is a process bound to someone else. REMOTE is the exact word for a process you hold no handle on, pairs with DETACH, and is attested as a bare noun in this register
- **`Enemy <nick> ran!` → `Remote <nick> DETACHED.`** — this caught a live collision: the string was still using *ran*, the word 1.4 worked to free
- **`<PLAYER> defeated` → `<PLAYER> outscored`** — a BENCHMARK yields a score. *outran* rejected: it reaches back for the racing sense of RUN

**Interrogated and kept**, so the reasoning is on record:

- **`RUN, <nick>` keeps its comma.** It has three siblings (`Do it!`, `Get'm!`, `The remote's weak! Get'm!`) that vanilla picks between — the slot is the player's voice, not the system's. Colon-ing one of four leaves a command echo beside two shouts. Taking the colon means flattening all four
- **`EXP` stays.** 4.3 turns on context forming from *experience*; the quantity is already called that. Renaming it is the only change that would make the game say less
- **`LEVEL` stays.** Already double duty — 1.5's *"permission level your box determines"* — and the HUD's `<LV>` is a single tile (`$6e`), so a rename needs art before it needs a decision

### Crystal is female, and the text had not caught up

- **Vanilla's word for Oak replaced** (6× in `OaksLab`, 2× in `BluesHouse`) [private: SECRETS §2]. Vanilla's also carried Blue's brattiness, which 4.3 explicitly denies Al
- **`ViridianMart`** — `His order came in.` → `Her order`, `to him?` → `to her?`, and **`PROF. CRYSTAL` → `CRYSTAL CLEAR`**, a leftover from the no-title pass that this sweep happened to find
- **`AgathasRoom`** — `he/his/He's` → `she/her/She's`; **`old duff` → `old crank`**, since *duff* reads male while *crank* is dismissive, affectionate and gender-neutral. **`handsome` kept deliberately** — attested for women, and it keeps Crystal tough rather than pretty
- **Left alone, correctly:** the intro's `He's been your rival` and `His name is <RIVAL>` are about **Al**, who is male
- **The label trap fired again.** A blanket rename caught a label and broke the link — the same class of break as `fainted → HALTED`. Labels restored; only strings changed

### Starter dialogue named vanilla types

- **`fire` → `ENTROPY`, `water` → `FLOW`, `plant` → `GROWTH`** (vanilla says *plant*, not *grass*)
- **19 more remain**, nearly all in gyms — held until section 5 settles the Benchmark leaders, since their types are design work
- **42 `fight` occurrences** logged for a human read; some are the replaced verb, some are people

### Crystal's opening speech

- **Six `#MON` marked `#MONS`** — *world of DAEMONS*, *I study DAEMONS* (twice), *creatures called DAEMONS*, *adventures with DAEMONS*. Vanilla wrote the singular because POKéMON is a mass noun; DAEMON is not. Caught on screenshots, which is the only reliable way to see these
- **pets → companions.** 1.5 rejected *caught* as "a word about grabbing an animal"; *pets* is a word about keeping one
- **fights → BENCHMARK.** Vanilla teaches "fights" in the first minute; we teach the real verb in the same breath
- ***assistants* considered and held in reserve** — it collapses vanilla's contrast, since an assistant is already being used. If ever taken, the second half must change with it
- Widest new line is `companions. Others` at 18, alongside four vanilla lines at 18; vanilla reaches 19. Nothing rewrapped
- Open count drops 160 → ~154

### PERSPECTIVE — the TRANSFORM rename (9.2 step 7)

- **Move `$90` reads PERSPECTIVE**, and the battle message moved with it: *`<USER>` took the frame of `<NAME>`!* (was *transformed into*)
- **Frame** because 4.6 already called PERSPECTIVE "a glimpse of another's frame"; it also reads as a **stack frame**, which is what one process takes from another. 17 chars, inside the 19-char wrap
- The label stayed `_TransformedText` — identifier, not string, per the `fainted → HALTED` lesson
- **Ditto's Index entry deliberately untouched** — it is MOCK's, the species is still DITTO until step 9, and its prose is built on "genetic code", which needs rewriting rather than a word swap
- **Index categories are capped at 10 characters** — printed at `hlcoord 9, 4` against a border at column 19. Vanilla's longest are exactly 10. So MOCK's category cannot be PERSPECTIVE (11); FRAME is the candidate

### CONSENSUS — the SWARM fix (9.2 step 6)

- **Move `$A5`** — SWARM, 90 power, 100% accuracy, 15 PP, `NO_ADDITIONAL_EFFECT`. Verified by reading the move table back out of the built ROM
- **Inserted before STRUGGLE, not appended.** `engine/battle/core.asm` asserts `NUM_ATTACKS == STRUGGLE` — random numbers above STRUGGLE are treated as "not a move". STRUGGLE shifts `$A5` → `$A6`; every other move ID is untouched
- **Five tables, not the two 9.2 listed** — `move_constants.asm`, `moves.asm`, `names.asm`, `animations.asm`, `sfx.asm`, the last three because each asserts `table_length NUM_ATTACKS`
- Borrows PIN_MISSILE's animation and sound — converging projectiles
- **Not yet learnable.** Assigning it means naming species, which is steps 9 and 11

### Tools

- `tools/gbimg.py` — shared PNG helpers (`read_png`, `resample`, `quantise`, `write_png`) for any colour type and bit depth
- `tools/genborder.py` — generates a border from a repeating cell, asserts the tile budget and the 896-entry tilemap
- `tools/mkborder.py` — rewritten on `gbimg`; now the *measuring* tool for supplied art

### Format facts established against vanilla

- `rgbgfx` **inverts** greyscale: PNG level 3 → colour index 0, so higher PNG value is lighter on screen
- Tilemap entries are `(tile, attribute)`; palette is `(attr >> 2) & 7`, `$40` is X-flip
- Tile `$00` is reserved and flat — the centre 160×144 is covered by the Game Boy screen
- Colour index 0 is not transparent in a border; vanilla uses it as its lightest value

---

## Session — 2026-08-27 → 28

### Repository structure

- Created `docs/`, `patches/`, `gfx/` (front, back, overworld, ui), `audio/` (music, sfx) with a README in each
- Moved `vision.md`, the v1.0 PDF and the type-system notes into `docs/`
- Moved `type_constants.asm` and `type_names.asm` into `patches/`, with a README carrying the build order
- Added `.gitignore` for `.DS_Store`
- Root `README.md` layout block updated to match reality
- Added `docs/build-pdf.sh` + `docs/style.css` — pandoc + headless Chrome (v1.0 was cut with wkhtmltopdf, no longer installed). Takes a version *or* a filename: `./docs/build-pdf.sh 1.6` or `./docs/build-pdf.sh lineage.md`

### v1.1 — names interrogated, cast tightened

- **Gilt → Brazen.** Gilt implies a concealer and this story has no schemer; brass is honestly itself, and so is Scorn. Full argument in §3.1
- **Doldrum kept**, with a better reason: the doldrums are a *place*, and being becalmed is the failure state of gradient descent — the name *is* Benchmark 2's lesson
- **The Bleed kept.** Printing term first; the map already uses the body's colour words for what happens to surfaces (The Flush → Ardor)
- **BunnyArtsai35 → BunnyArtsai.** The number in her name gave away [private: SECRETS §1]; relocated to a single Quicksilver terminal log
- **Ty → Ty Clear**, Scorn's partner ([private: SECRETS §2])
- **The engraving** ([private: SECRETS §3]) — cast into the Corpus lobby floor, unattributed, adopted approvingly by Corpus
- **S.T.A.R.R. is a comprehension, not a clone** — the lab understood recursion and instantiated it
- New **§0.3 The loop underneath** (the CFM, named for the authors only) and **§4.9 Feedback, said sideways** (dialogue rules)
- §10 gains a **Reversed** table

### v1.2 — the Quicksilver inheritance, and the rival's name

- **§4.10** written: Corpus downstream of Quicksilver, with options A–E, guards and sanctioned surfaces
- **Craft rule 6: comedy is the cover.** Corpus is cheerful and absurd; the horror is what they are cheerful *about*
- **Rival naming prompt reversed** — keep vanilla's prompt, hard-code **CLEAR**. Crystal asks what you will *call* him, which is the route-sign device ninety seconds before Route 1 teaches it
- Ty's parentage is **never stated** — inferred from the surname, confirmed late by one line at Brazen

### v1.3 — the Quicksilver sequence

- **Corrected the uncaused fire.** Earlier draft had the island burn for no reason; theoretically tidy, dramatically inert
- The order settled: Crystal at Quicksilver → a fitness-for-work procedure removes her → Scorn assumes control, rebrands, **the metric changes** → pressure rises → the incident → Corpus inherits the people
- **Scorn caused the fire the way a metric causes a fire.** He signed a complete file about a person **he never met**
- The removal is **procedural, never medical** — craft rule 3 governs this beat harder than any other
- **Ty stayed.** His guilt is an absence of decision, not a betrayal
- **The Index is what Crystal did next** — her response to being denied being taken seriously
- **Dating scheme:** no date on the fire, dates on everything around it. The player reconstructs the order or does not
- **Brazen confirmed over Brass.** Brass is a colour and not a feeling — the only single-meaning name on a map built on double readings

### v1.4 — the two editions

- **§8.4.** The slash in the title is literal: **CONTENT** and **CONTEXT**, one source tree
- Verified against `pret/pokered` master: the repo already builds Red *and* Blue via `-D _RED` / `-D _BLUE` and `IF DEF(...)` blocks. Rename the defines and it is done
- Three tiers: encounter tables (free, zero extra sprites) → rosters that **lean**, so the editions are hard in different places → **Index entries that disagree** about the same daemon
- Trading becomes the structural argument: **you cannot complete the Index alone**
- **The type chart is byte-identical across editions.** It is the argument
- Build both targets on day one even while the ROMs are identical

### v1.5 — BINDING

- **Catching → BINDING.** `bind()`, *binding a daimon* (the literal ritual phrase), and a bond. CATCH was the only lexicon entry doing no double duty
- The test was not "is it nicer" but **"is it softer"** — it isn't; binding is darker than catching, so the player stays implicated
- Message register: **`LABL was BOUND.`** No exclamation, no congratulation
- ATTACH held in reserve if playtesters find BIND too dark

### v1.6 — not yet

- **§8.5.** Sprites and the **Gen1Recomp** question, recorded and deliberately undesigned
- The split that decides it: Gen1Recomp *imports data* and *hand-writes behaviour* — so ROM tables likely carry, `asm` almost certainly does not
- One afternoon answers it: build the step-5 milestone and drop it in the launcher

### v1.7 - the monochrome question
- Add 8.6. Greyscale is the design, not a limitation: the player is told
  these places are colours and shown grey, and supplies the rest
- Colorizing Halftone destroys Halftone - the town is dots that only look
  like grey, and that is a load-bearing wall
- Colour appears exactly once, at the Review Board, where four ancient
  people insist emotions are coloured fluids and are wrong
- Easier than full colorization: palette one map, greyscale ramp elsewhere

### v1.7 - the monochrome question
- Add 8.6. Greyscale is the design, not a limitation
- Colorizing Halftone destroys Halftone - a load-bearing wall
- Colour appears exactly once, at the Review Board

### v1.8 - step 5 shipped
- **A byte-matching vanilla build was verified, then patched, and it runs.**
  `engine/pokered.gbc` carries the fifteen type names and the two matchup deltas
- Correct 9.1: current master fills the ID gap with a `REPT` block, so there is
  no `$0B` fold. And the constants do not need renaming at all - only the
  strings in `data/types/names.asm` affect what the player reads
- Literals corrected by build: `PSYCHIC_TYPE`, not `PSYCHIC`; effects are named
  constants, not numbers
- Reclassify both files in `patches/` as reference-only; either would break the
  build if pasted
- Add `patches/0001-type-system.patch`, applied and building

### v1.9 - ORPHAN, and the RESOLVER
- Verified: 190 index slots, 151 species, **39 MissingNo.** - 36 bare
  `const_skip` holes and 3 already named (`FOSSIL_KABUTOPS`,
  `FOSSIL_AERODACTYL`, `MON_GHOST`), none with a dex number
- Add **ORPHAN** at Halftone Tower. CORRUPT/LATENT. The one daemon with a
  genuinely blank Index entry. An orphaned process is how a daemon is made,
  so the name is the mechanism
- Add the **RESOLVER** (Silph Scope): a linker resolves a symbol to a name;
  resolution is the town's subject. It exists because the Index is insufficient
- Keep `$B8` as the unresolved display state; ORPHAN is a real species in a free
  slot, so no engine surgery

### v2.1 - the Clears
- Vanilla's rival is Oak's family, and Ty was Scorn's partner before the
  rebrand - an adult with a career. He cannot be the boy who races you
- **Al Clear** becomes the rival and incumbent: the family: [private: SECRETS §2]
- **The transmission failure.** Ty understood through perspective thinking, but
  that understanding is context, and context does not transmit - only content
  does. Al received the method with none of the experience. The Index problem,
  inside a family
- It is also why the player wins: Al was taught, you were let loose
- **Ty P. Clear** relocates to the Quicksilver ruins. He could explain all of
  it and does not
- The engraving's line moves to Al ([private: SECRETS §2, §3]), delivered
  with no idea who said it first
- The family is named for three kinds of clarity: Crystal Clear (transparent,
  unfundable), Ty P. Clear (*type clear*, legible, understood by nobody),
  Al Clear (*all clear*, declared by the people who caused it)
- AL reads as AI in sans-serif type but not in the cartridge - Gen 1's I is
  serifed and L is not, verified against gfx/font/font.png. The double meaning
  lives where the theory lives, not where the game lives. Never lean on it

### v2.2 - default names
- Implemented per-edition name lists in constants/player_constants.asm,
  verified by decoding both ROMs
- Slot 1 **fixed** (PIP, AL - these are people), slot 2 **swapped** (the vanilla
  RED/BLUE gesture), slot 3 **differentiated** (so LUCID never floats out of the
  Clear family and into the player's list)
- Vanilla's wholesale mirror is not inherited: Red and Blue are symmetric
  positions, ours are not
- PIP is a dot, the smallest resolvable unit. CODE goes to CONTENT (literal
  instruction), SHARP to CONTEXT (perception). LUCID and CANDID are Clear-family
  clarity words

### v2.3 - PROF.OAK becomes CRYSTAL, with no title
- Crystal has no rank, deliberately. She built the Index to be taken seriously
  and was then processed out of her own lab; every other authority in the game
  has a role and she is just her name
- Vanilla split perfectly for it: OAK: (19x) -> CRYSTAL:, PROF.OAK (8x) ->
  CRYSTAL CLEAR. First name when spoken to, full name when spoken about
- One line had to be rewritten rather than renamed - the intro claims the title
  aloud, so "People call me the #MON PROF!" became "I study #MON."
- 43 player-visible strings changed, 21 blocks rewrapped. Vanilla's own widest
  line is 19 characters, which is the real ceiling
- ~267 code identifiers (OaksLab, OAKS_LAB, ProfOakName) left alone - internal,
  same category as the _RED/_BLUE defines

### v2.4 - MOCK, and PACKAGE
- OAK's PARCEL -> **PACKAGE**. A repo distributes packages, and CRYSTAL's PARCEL
  is 16 characters against a 12-character item limit
- **MOCK** (Ditto) is NORMAL/NORMAL, so CONTENT/CONTENT, and it learns Transform
  - therefore PERSPECTIVE. Perspective thinking was always in the wild;
  Quicksilver only noticed it
- The distinction costs nothing: MOCK takes another's frame freely because it has
  no frame of its own to lose. BunnyArtsai had a self, which is why she did not
  come back the same
- A mock object has the full interface and none of the behaviour - which rhymes
  with Al Clear receiving the form of a lesson handed down ([private: SECRETS §2]), hollow

### v2.5 - the species rename, and colour settled
- POKeMON -> DAEMON / DAEMONS. Achieved by repointing ONE string:
  home/text.asm PlacePOKeText from "POKe@" to "DAE@", so all 650 #MON
  occurrences moved with no source edits and no rewrapping
- Widths cooperate: DAEMON is 6 rendered where POKeMON was 7, DAEMONS is 7.
  Singular gains room, plural is identical
- 54 non-species uses became literals first: #DEX -> INDEX (26),
  bare # -> POKe (23, all item prefixes split across a line break),
  #MANIAC -> POKeMANIAC (5)
- Grammatical number was the real job. 106 compounds are lexicon renames,
  123 marked plural, the rest read singular and needed no edit. English keeps
  attributive nouns singular, so the free default is also the correct one
- ~160 occurrences carry no strong evidence and want a human read at step 8
- **Colour settled at two sources**: Umbra (an obsolete answer, held still) and
  PERSPECTIVE (a glimpse, lost). MOCK makes the second reachable in ordinary
  play; BunnyArtsai is its most loaded firing, not a third source
- Verified: MEW appears in no wild encounter table in vanilla. There was never a
  designed way to reach it, which is why player culture invented one

### v2.6 - battle vocabulary, the boxes, the sleep cluster
- **RUNNER -> USER.** RUN was colliding with itself; vanilla's own text says
  "There's no running from a trainer battle" while the player is a RUNNER.
  USER is user-level privilege (and the first box is a USERBOX), someone who
  uses people (oPerson, 2011), and it frees RUN. Nothing lost - the verb moves:
  you are a USER, and you RUN daemons
- **WILD -> UNBOUND**, the exact antonym of BIND. The vocabulary now teaches
  itself: UNBOUND appears, you BIND it, it is BOUND
- Fainting -> **HALTED**. Fleeing -> **DETACHED**, which has no inverse on
  purpose: the process is still running, you stopped observing it
- Trainer battles are BENCHMARKS too - a scale distinction, as in ML. You
  benchmark constantly; THE BENCHMARKS are the eight that issue CERTs
- **A box is a machine** - sysadmin vernacular. You are not throwing a cage,
  you are offering a host. Catch rate by permission level becomes literal
- **The sleep cluster**: SNORLAX -> DEADLOCK, POKé FLUTE -> INTERRUPT,
  JIGGLYPUFF -> SUSPEND, WIGGLYTUFF -> HIBERNATE, SLEEP unchanged. INTERRUPT
  keeps the music: a tune is an abstract command that evokes a state
- The Underground Path is already a TUNNEL (networking), and the guard stays
  thirsty - the corporate checkpoint yields to a beverage. Inertia, not security
- 379 "trainer" occurrences deferred to the step-8 text pass

### v2.7 - step 7 and step 8 (part one)
- **Step 7: TRANSFORM -> PERSPECTIVE.** One string. Every Ditto in the game now
  runs the signature move of the theory
- **Step 8: the world renamed.** 14 map names, 143 references swept through
  dialogue, only 2 lines needed rewrapping - most new names are SHORTER than
  the old ones, the opposite of the OAK job
- Landmarks came too: VIRIDIAN FOREST -> THE UNDERTONE, ROCK TUNNEL -> THE
  BLACKOUT, VICTORY ROAD -> UMBRAL ASCENT, CINNABAR ISLAND -> QUICKSILVER IS.
- Routes deliberately untouched: the official map keeps its numbers (3.2). The
  local names are signpost content, which is new writing rather than a rename
- **Title subtitles built programmatically**: extracted clean e/o/n from the
  vanilla "Version" graphic, drew C/t/x to match its 2px stems, emitted valid
  1-bit greyscale PNGs at the exact canvas sizes. The title screen now reads
  Content / Context. No image model can produce these formats
- Still open in this pass: 379 "trainer" -> USER, and the route signposts

---

## Infrastructure

- `engine/` symlinks to `../pokered`, a fork kept separate because
  `pokered/gfx/` holds Nintendo-derived sprites and this repo promises not to
  distribute copyrighted material. Gitignored
- `CLAUDE.md` is the shared contract: read-first order, six invariants, the
  spoiler list, and the procedure for changing the design. One session root
  means one memory store and no design/implementation desync
- Top-level `Makefile` shim: `make red`, `make blue`, `make vanilla-check`

---

## Research

- **All three blogs read in full** — 95 posts, 78,136 words — and analysed in [`lineage.md`](lineage.md)
- **`psychologycode.com` recovered.** The site is gone; the Wayback capture of its RSS feed still carried all eight posts complete. Saved to [`archive/psychologycode/`](archive/psychologycode/). Three were never reposted anywhere
- Findings that changed the design: the thesis exists verbatim in 2011; craft rule 3 is the first post of the first blog; Scorn is a 2011 pseudocode snippet; §4.10 is a 2023 post about Rumpelstiltskin

## Drafts

- [`posts/2026-08-seeingsharp-announcement.md`](posts/2026-08-seeingsharp-announcement.md) — project announcement, ~2,300 words, **not published**

## MIDI pipeline, tested 2026-09-07

`stems2midi.py` runs end to end on the intro stem set and its diagnostics work.
The mix rebuild fires (`no mix at intro-stems.mp3 / rebuilding it from 3
stems`), key detection reports its runner-up (C major 0.92 against A minor
0.78), and the overlap warning is correct rather than noisy:

    !! other carries 65% of all sounded cells -- the separation
       did not work, or the arrangement has only one part.

Suno returned three stems — Drums, Bass, Other — with no separate melody stem,
so `Other` genuinely holds melody and harmony together. The warning is
describing the input, not a bug.

**Regenerating was NOT committed.** The output differs materially from the
tuned file: 4 tracks and ~425 note-ons against the committed 5 and ~309.
Fewer parts, more notes. The committed version is the one tuned by ear when the
accompaniment got its chords back, and replacing it on the strength of a
byte-count comparison would be swapping something judged for something merely
newer. It needs an A/B by ear.

## v11.107 — 2026-09-08

**Two type hues moved, for legibility rather than taste.** Four pairs sat closer than ~20 in
CIE76 on the ramp's mid tone, which is most of a sprite's area and roughly where two colours
stop being separable at 56px. `CORRUPT` 10.8 → 25.9 from STRATUM (soil → mould);
`EMERGENT` 10.6 → 26.0 from SIGNAL (teal → deeper jade). Each moved within its own
metaphor, and only one of each pair moved.

`LOGIC / LEGACY` (18.5) and `SWARM / GROWTH` (18.9) left as they are — separating them would
weaken a metaphor to buy two points of distance.

**§9.4 gains the reasoning**, and `type-chart.html` gains a *Why each colour* section: all
fifteen, with the four that §6 fixes marked as inherited rather than chosen.

**Recorded as open:** white text fails on eleven of the fifteen base hues; the ramp's dark
step passes all fifteen at 5.6:1 or better, so badges should use it.
`graphics/interface/pokemon_types.pal` is still vanilla.
