# DAEMONS v11.422.4 — release notes

*Released 2026-12-04 12:34 · built against the design bible v11.422*

- **Engine**: CodeMusic/pokefirered-daemons `679803456` (context-content)
- **Design**: CodeMusic/DAEMONS `eaad1dfc`

| ROM | edition | SHA-1 |
|---|---|---|
| `daemonsContent.gba` | CONTENT | `7a07a9a39f3318b12eff38e33c3db52dda0a68bb` |
| `daemonsContext.gba` | CONTEXT | `f4af01e8b6a8a5fdd4df01890e8e4a31723a9626` |
| `DEBUG/daemonsContent_debug.gba` | CONTENT (testing build) | `75b7be6d7200df748ac1c782ae30948780b1548a` |
| `DEBUG/daemonsContext_debug.gba` | CONTEXT (testing build) | `b31f4f6f5c186544f4261303375106e294f04ad3` |

## The engine since v11.422.3

- `679803456` T-657 batch 4: the DAY-CARE man names both daemons with a gap between them ({STR_VAR_1} {STR_VAR_2}, not run together; DAEMONS speech4.json). DRAFT
- `02f36746e` T-657 batch 4: FOUR ISLAND's islanders speak in pictures (40 lines: the town, TULIKKO the fox, the BLOCK WRITE tutor, the centre and the mart, and the DAY-CARE couple); AL and the CORPUS grunt keep their words as visitors, the DAY-CARE's mechanics stay words, PHLEGMATIC's 8 lines stay words while the user is asked (DAEMONS tools/port_t657.py from speech4.json). DRAFT
- `6bc6e6cca` T-692: the aide says CRYSTAL CLEAR, not PROF. CRYSTAL -- the only rank left in the ROM, in the scene where her absence is the event (bible 1.1: no title anywhere; the Fourth Review, finding 2)
- `8c3ce4693` README: the newest release is v11.422.3 (THREE ISLAND in pictures; T-657)

## The design and tools since v11.422.3

- `eaad1dfc` Tickets: the mirror after T-692 closed (T-581)
- `7a1358fa` Tickets: the mirror brought current from Redmine (T-581)
- `8b256a20` T-657 batch 4: the DAY-CARE man's two daemons with a gap between their names (engineGba follow-up). DRAFT
- `13f57841` T-657 batch 4: FOUR ISLAND in pictures -- port_t657's four_island section (and data/text/day_care.inc, which only FOUR ISLAND prints), genemojifont measures it; the drafts and the precedents applied in docs/drafts/t657/ (engineGba 02f36746e). PHLEGMATIC asked. DRAFT
- `4d5d6db5` Tickets nightly 2026-12-04: the Redmine export (T-581)
- `fe24af9a` Merge pull request #7 from CodeMusic/frm/latent-cycle-fix
- `88cb3a37` FRM: replace the Innovation Cycle section with the LATENT cycle (DRAFT), THE OFFERINGS, Ceremony and Agent Field Load
- `7e268f97` FRM: the LATENT cycle (DRAFT), THE OFFERINGS, and the words Ceremony and Agent Field Load
- `03779881` Merge origin/main into the laptop's main: the 32 commits of 30 November and 1 December that never left it
- `262840d7` Archive Tools Updates
- `0dcf1be5` Tickets nightly 2026-12-02: the Redmine export (T-581)
- `00b048e7` The Fifth Review's status table: item 2 ran once (T-50, 2026-12-02)
- `e82b9a54` T-50: the first play-through, read -- 501 turns on Muse Glimmer, five CONFUSED and none about a line
- `fd9f547f` T-708: restore lineage.md section 12 and the docs README rows
- `a0c1565e` T-708: the books name the tickets the user filed from them, each marked review first
- `fa150571` QA: PEOPLE on the live site -- the account form's picker as lane ops sees it, the camera opened at https and cancelled, and a phone's width (T-671; daemons-redmine 603be6d)
- `841a79b5` T-708: RoverNet's state of the art, from a sourced survey, and the design tightened by it (DRAFT)
- `d427908b` T-708: the Seeing Sharp lineage review -- 27 posts as lineage entries, the book ECHOES IN THE FRAME, and RoverNet designed (DRAFT)
- `f7650a9d` QA: C-711 DAEMONS Server GAME SAVES picture
- `49664eba` C-486 seen: a dream as clear as its song, in the journal and the dream book, on a scratch companion (qa)
- `93ef642d` C-486 seen: a dream as clear as its song, in the journal and the dream book, on a scratch companion (qa)
- `d860520e` T-600 step 1: THE HANDS -- one penmanship a type, drawn from latin_normal by pen habits (slant, join, square, bob, glitch, weight, shadow side), never wider than the plain font, so all 400 quotations keep their 208px measure; 17 hands cost 63.8 KB of the ROM's 830 KB free. tools/genhands.py, the glyph strips and the sheet in docs/drafts/t600/ (DRAFT)
- `5324c7df` T-614: each daemon's own voice made to sing (the user's choice, 2026-12-01) -- gensung's singing_recipe (its companion recipe, unpitched traits turned clear), the verse said with a pause between words and cut at them first (cut_words), each syllable held on its note slice by slice (tune): on their notes 92%, 100%, 75% (ROVERCUB, TANGENT, PENPHIN); own_tuned.mp3. DRAFT
- `9e6a0d2b` T-614: each daemon's own voice made to sing (the user's choice, 2026-12-01) -- gensung's singing_recipe (its companion recipe, unpitched traits turned clear), the verse said with a pause between words and cut at them first (cut_words), each syllable held on its note slice by slice (tune): on their notes 92%, 100%, 75% (ROVERCUB, TANGENT, PENPHIN); own_tuned.mp3. DRAFT
- `7e5be0bb` QA: T-657 batch 3 -- THREE ISLAND in pictures, drawn from the built ROM (v11.422.3; DRAFT)
- `7ff01911` README and wiki: the newest release is v11.422.3 (the islands answer in pictures, T-657); TODO mirror
- `f3e44ca7` ROM release v11.422.3: T-657 batch 3 -- THREE ISLAND speaks in pictures, and a SPOON glyph (DRAFT)
- `658bbf6d` T-614: which voice sings -- gensung's own-voice source (the daemon's companion recipe said whole to the Tiiny's voice design, cut into its syllables, a line's pitch for the ones it cannot measure) beside Kokoro (voices.mp3), and the user's first try, a Kokoro singer for each type (TYPE_SINGER, by_type.mp3, nine types). DRAFT
- `6dda3eba` Merge branch 'main' of https://github.com/CodeMusic/DAEMONS
- `a96bd140` T-614 trial: a verse's quote sung over its own music, a syllable on each note -- tools/gensung.py (Kokoro's friend voice, each syllable moved onto its note and stretched to it by rubberband, formants kept; and the fallback, spoken in rhythm), audio/drafts/t614_sung (ROVERCUB, TANGENT, PENPHIN). DRAFT; the user: "nice, I like it"
- `835bf3da` Merge branch 'main' of https://github.com/CodeMusic/DAEMONS
- `41c3bf10` C-462: SUMMON, a go and an ask (drawn on the Mac, DRAFT)
- `48d1eeba` T-636: one Syncthing folder per private path (tools/private_sync.py)
- `343cc17c` QA: THE AETHER live at aether.daemons.codemusic.ca -- the passkey gate over https (C-648; companion 546a2b2e)
- `c7140181` QA: STORYBOOK on the Pi boards (C-633; companion 8b2efdf7) -- the Cardputer Zero's list and a page, the HackberryPi's square screen, drawn headless against a scratch hub
- `d2efe521` T-613 step 3: the verses set to T-599's picked quotes (genverses reads docs/quotations.md, not the draft): GROWTH, SIGNAL, LATENT and the first slice's samples, 104 quotes; 58 forms' hooks moved, all 400 unique (engineGba 2cff1aefb; DRAFT)
- `5aea9008` QA: RESTORE on a new hub's site, step by step on two scratch hubs and a scratch vault (C-672; companion ba2ea621)
- `e9ce92c1` QA: StoryForge on roverbyteseer -- the rebuilt site seeds and paints a story against n8n.daemons.codemusic.ca (T-682)
- `6f073ca2` QA: ENGINE ROOM, THE DASHBOARD and ACCOUNT on the Cardputer Zero's own screen (C-510, C-511, C-513; companion a2492c0a, taken by the Zero's own --update)
- `47c3a2ec` QA: THE THRESHOLD on the GamePi20, the Game HAT and the DAEMICOM, drawn on a Mac from each board's build (C-628; companion d6c23175, DRAFT)
- `4383d6d8` TODO mirror: T-683, a DSM for daemons (a new book, Backlog)
- `a183c876` C-649, C-650: the uConsole's ROOMS, and THE SANCTUM's new rows with THE MIND (drawn on the Mac, DRAFT)
- `b317331b` QA: T-610's words filmed in the theatre (the same as origin's 1dac5006, kept here so this checkout's files are tracked)
- `240ce093` QA: THE VAULT proved on a scratch hub and vault -- PROVE NOW opening every space, and a damaged file caught (C-662; companion fad97cac)
- `37be78fc` QA: C-485, a summoned daemon sings in the app -- ROVERCUB at 38% (its words clear as far as learned, symbol-words after) and ROVERBYTE whole (its line with the chorus in italics), on a scratch companion (DRAFT)
- `6b7d1eab` C-485 (T-610's app half): gensongs writes each verse's words into the companion's songs.json -- sung, [the word, the note its first syllable is sung on] for every form's verse and every chorus run, from genverses.words_for_forms, the same words the engine's daemon_song_words.h prints (DRAFT)
- `c6cac9ce` QA: STORYBOOK on a scratch companion (C-633; companion 6996b40c) -- THE STUDIO's door, the kinds and YOUR STORIES, pages one and two painted on roverbyteseer's ComfyUI; the words a stand-in mind's
- `1099c56a` Audio: C-487's lean heard -- a battle's end song in balance, leaning REASON in CONTENT and in CONTEXT, and leaning INSTINCT, from the app's own mixer (companion b96fd5c8; DRAFT, for the user's ear)
- `7034b9db` T-610: a summoned daemon's words appear as it sings them, the game's half -- genverses' sung_words and words_for_forms (each word on the note its first syllable is set to), gensongs writes engineGba's src/data/daemon_song_words.h and draws the box (--words-sheet, from the engine's own font and widths); the verses doc; the model sheet in audio/drafts/t610_words and qa (engineGba 4417267bc; DRAFT)
- `a1b8241a` QA: MESH on the Cardputer Zero with a pretend Cap LoRa-1262 (C-446; companion f19f315e, DRAFT)
- `4998010f` QA: C-648 THE HOARD's site on a scratch hub -- the sign-in, the gallery, a picture with its spells (companion 51f0b2e7)
- `b14207a8` Bible v11.419: 9.40's four questions answered by multiple choice, every recommendation -- the islands' people in emoji, their signs in words; never translated; the islands' groves in the mirror alphabet; PARALLAX placed later (T-657)
- `cd937205` T-650: Redmine's new way for a ticket -- Backlog, Revolution Backlog, Cycle Backlog, Ready for Development, In progress, Code Review, Awaiting Feedback (redmine_setup_tickets.rb, Backlog the default; run on roverbyteseer after a database backup); 505 Ready tickets moved to Backlog and 8 Needs decision to Awaiting Feedback; tickets.py new opens in Backlog and ask sets Awaiting Feedback; CLAUDE.md and FRM/README.md say so (eudaimonia 829b432)
- `0a4d56ce` C-646: the uConsole's THRESHOLD, DEPART chosen (drawn on the Mac, DRAFT)
- `ab0e8b14` THE COMPANION manual: THE HOARD, its own chapter after THE MIND -- FILES, JOBS and CREATIONS, putting a file in, a file of your own, read aloud / made to speak / asked, magic videos, JOBS, its SETTINGS, where files are kept (THE ENGINE ROOM), and what is still to come (your hoard and the household's, daemons in it, FIND MY DAEMON, every device, friends by invite code, a site of your own); its nine pages named in pages.json; reprinted, 89 pages (C-615, C-596; DRAFT)
- `c240cc4f` Bible v11.419: 9.40 Two ways of speaking -- words on the mainland, emoji on the islands, reversed in the groves; the player who holds both the game's PARALLAX (T-657; the user, 2026-11-26 and 2026-11-29). Nothing built; DRAFT
- `4cc3b4ac` site: gitignore the daemons-site symlink (the public front door at daemons.codemusic.ca, its own repo)

## Patches

*Apply one to the ROM it names, in any BPS patcher (Rom Patcher JS works in a browser). Each checks the ROM's CRC and refuses the wrong one. Step by step, with every checksum: `ROM RELEASE/HOW_TO_PATCH.md`.*

| patch | apply it to | that ROM's SHA-1 | tested on |
|---|---|---|---|
| `PATCHES/DAEMONS CONTENT for FireRed 1.0.bps` | Pokemon FireRed (USA) 1.0 | `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTENT for FireRed Rev 1.bps` | Pokemon FireRed (USA, Europe) Rev 1 | `dd5945db9b930750cb39d00c84da8571feebf417` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen 1.0.bps` | Pokemon LeafGreen (USA) 1.0 | `574fa542ffebb14be69902d1d36f1ec0a4afd71e` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen Rev 1.bps` | Pokemon LeafGreen (USA, Europe) Rev 1 | `7862c67bdecbe21d1d69ce082ce34327e1c6ed5e` | pret's byte-identical rebuild |
