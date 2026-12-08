# DAEMONS v11.425.1 — release notes

*Released 2026-12-07 21:19 · built against the design bible v11.425*

- **Engine**: CodeMusic/pokefirered-daemons `648977db0` (context-content)
- **Design**: CodeMusic/DAEMONS `9823a701`

| ROM | edition | SHA-1 |
|---|---|---|
| `daemonsContent.gba` | CONTENT | `ee48b7c76236a121987a3b3aa572f14f3e0e3f66` |
| `daemonsContext.gba` | CONTEXT | `54e491941f896dfaf6ad5b6e1eb68df31bd7f118` |
| `DEBUG/daemonsContent_debug.gba` | CONTENT (testing build) | `84bc058b5b04654fec2693835262ddecc0f8273f` |
| `DEBUG/daemonsContext_debug.gba` | CONTEXT (testing build) | `a952055a90d28d7c379bd567749276692329eb38` |

## The engine since v11.423.2

- `648977db0` Merge pull request #7 from CodeMusic/story/t622-daemicom-books
- `ae8bb6bbf` T-622, T-623, T-624, T-625: the DAEMICOM's four books, read beside the bedroom's old console. DRAFT
- `84e25ad97` Merge pull request #5 from CodeMusic/t775-certificate
- `853dd8d43` Merge pull request #6 from CodeMusic/story/t709-penumbra
- `58b9d672f` T-709: PENUMBRA, a book found on Route 23, fourteen pages in the NOTEBOOK. DRAFT
- `18e2d64b7` T-775: the INDEX's certificate in our own art (DRAFT) -- the region map's paper and ink, a staff round the page with the seventeen types' notes on it, open for the GAMUT INDEX and filled in their colours for the GLOBAL one; no Poke Ball, none of vanilla's creatures (DAEMONS tools/gbacertificate.py). Its words have a palette of their own, ink and the paper's shadow, instead of what the dialogue box before it left
- `3b4a9b5b8` T-812: SUBSTITUTE's doll is a rubber duck
- `437880df8` T-811: the wireless games' daemons are ours: TRIPLECORE at the tree, ROVERBYTE at the rope
- `2fce361b0` T-810: the link battle's VS screen counts in PORTs, in the TERMINAL's teal
- `08bebd114` T-809: the HALL OF FAME's backdrop is the paper it records you on
- `06da6875e` The trade scene's machine is a PORT (T-808). DRAFT
- `b1b23d78c` RETRO, DREAM and FAB MAIL drawn to what they say (T-807). DRAFT
- `8f22ab90e` SLATE's museum shows its two CORES, not vanilla's skeletons (T-806). DRAFT
- `69fa8af86` The crossing between the islands: our hydrofoil on a sea of notes and bits (T-805). DRAFT
- `6b6fc9d90` The link rooms drawn our own: paper and ink, a staff on the stands, two rings on the court (T-449). DRAFT
- `8042c79f9` Merge pull request #4 from CodeMusic/story/leftovers
- `dbd78a789` Wording: CORE in capitals in the three cores' descriptions, THROTTLED in Smelling Salt's. DRAFT
- `9e18dc8ce` Merge pull request #3 from CodeMusic/story/t749-dates
- `2ad6190c6` T-749: the MANSION's session logs redated, with their NOTEBOOK titles (the user, 2026-12-06); and six small wording fixes from the last review. DRAFT
- `02a909e32` Merge pull request #2 from CodeMusic/story/continuity-words
- `efde87579` T-743, T-744, T-747: vanilla leftovers out of the dialogue; BIT ROT and CORE said one way; state words, plurals, map notes and spelling; a NOTEBOOK entry titled by its kind. Every new word DRAFT
- `69c68a78a` T-693: the warehouse's Admin notes your approach and understands nothing. DRAFT
- `8e7548cb4` T-694: DAEMON TOWER 6F without the blood and the afterlife -- the channelers say someone's words, the REMNANT had been ARTEFACT's mother, and no one rules on where a thing goes when it stops. DRAFT
- `6c5e54022` T-697: the VERDIGRIS kid, who thought it felt greener before the store (bible 0.1's own example); and T-695's two lines in that street. DRAFT
- `307fc8521` T-695, T-745: CORPUS speaks as CORPUS -- the hideout, the GAME CORNER, BRAZEN's street and MT. SMOULDER in the cheerful office's voice, and nobody says TEAM CORPUS. Every word DRAFT
- `8914ecc93` T-798: the back of the USER card says the small hours need a real clock, when the game is on play time. DRAFT
- `f6f31d5d5` Merge pull request #1 from CodeMusic/t712-editions-join
- `46ad14300` T-712: the editions' colour at the join -- the first time CONTENT and CONTEXT meet over a link, the light between them is yellow, not white
- `d315748f1` T-700: the warehouse script's comment says TY hired SCORN (a comment only; the ROM is unchanged)
- `5e82dbe7e` README: the newest release is v11.423.2 (T-762, T-763, T-696)

## The design and tools since v11.423.2

- `9823a701e` T-614: the quotations' book is read by its keeper, the user's pick
- `4d072483b` The tickets' mirror
- `6410eac13` Merge pull request #51 from CodeMusic/c767-priority
- `a203b8912` Merge pull request #52 from CodeMusic/story/t622-daemicom-books
- `2e8a47750` T-622 to T-625: the DAEMICOM's four books, made for the game and the companion's shelf. DRAFT
- `f64943497` T-643: the smoke test chooses its build in the page, as a player does: the playground sends no game now (E-46)
- `77a2dc6a4` C-767: tickets.py assign --priority
- `9b5413f62` T-775: check_palettes reads a screen's own tilemap: a palette of two rows passes when the tilemap draws with both
- `721149b85` E-80: tickets.py mind --private: a memory its daemon keeps to the admins
- `5696d8618` Merge pull request #50 from CodeMusic/claude/dials-kept
- `9eca00ff9` T-786: the six new dials kept (the user, 2026-12-07)
- `5a6312edd` Merge pull request #49 from CodeMusic/claude/dials
- `3b6229036` T-786: the review's: one shape rule everywhere, always a Horizon, one spare cycle LATENT whatever is turned, and what checks the daemons is a person's
- `47b845bc2` T-786: a dial says when a script reads it
- `1e4bf6711` T-786: the year's two spare cycles, one always LATENT (the user, 2026-12-07); the dials as a list
- `36b9af2d5` T-786: THE DIALS, the design (DRAFT; the user, 2026-12-07)
- `948aa6ca0` The tickets' mirror
- `fdad42d51` Merge pull request #48 from CodeMusic/story/t709-penumbra-notes
- `9ca2c82b5` T-709: PENUMBRA's row in the NOTEBOOK, its draft marked as in the game, and its picture
- `7b34fb459` Merge pull request #47 from CodeMusic/t775-certificate
- `2a8ba0855` TODO mirror: brought current from Redmine (T-818 closed)
- `bfaa480b4` T-775: tools/gbacertificate.py draws the INDEX's certificate (DRAFT): three directions, SCORE built; its picture
- `0774cecc4` THE SITE's book: PRIVATE MERGES (E-24); qa pictures; the tickets' mirror
- `96d54501c` MICRO-START: five pages again
- `300f7d143` MICRO-START: back to five pages (E-46)
- `da3d7eb81` The books, the wiki and the README: the playground sends no game, you choose your own cart (E-46)
- `f539b4ad9` THE SITE's book: REGISTER and the levels (E-78), a Field renamed (E-59)
- `227f06710` T-782: the cycles that have ended, for EUDAIMONIA's payday
- `bbc51b308` The tickets' mirror (T-751's grooming)
- `685864209` E-59's picture filed
- `51b017013` Merge claude/upbeat-volta-kdxlya: the 1 December plan, the whole (T-722; the user, 2026-12-04: merge it and file all fifteen)
- `81857de8a` THE SITE's book: HR (E-65), and a merge's review is of the commit it has now
- `12ae98c59` The tickets' mirror
- `ec213feab` T-812: its picture filed
- `2848d14ba` T-812: SUBSTITUTE's rubber duck, the tool and its picture; gbalandmarkrooms knows genhof
- `1de68481d` The tickets' mirror
- `24801678b` E-65's picture filed
- `eb4f3d067` THE SITE's book: NOTICES, TRUSTED TO, STOP, THE TESTS, THE DEMOS (E-27, E-28, E-54, E-58, E-63, E-64)
- `f5520c967` B-41: the embodied book's eleven calls, reprinted
- `3e08d37a8` T-811: the wireless games' daemons, the tool and their picture
- `d842b93ea` E-63's picture filed
- `7f05ad33a` T-810: the VS screen's marks, the tool and its picture
- `74f09fb8f` T-718: listeners.py, what listens beyond this machine and is not known
- `b76d0c292` T-809: the HALL OF FAME's paper, the tool and its pictures; the trade and the ferry seen running
- `87ad58059` E-54's picture filed
- `7901a9933` E-54: the ROM smoke test leaves its result for EUDAIMONIA
- `5301c088a` E-57: the metronome reads the user's choices from EUDAIMONIA, and keeps the last ones
- `360c06b7f` E-28's picture filed
- `39f47e98e` E-27: tickets.py note, and new --relate
- `4ba646db4` T-808: the trade scene's machine, the tool and its picture
- `564e5cc55` T-807: the three letters, the tool and their picture
- `5fc24b9f8` T-648: the FRM pages, a demo per cycle and the index, made by demopage.py
- `4f9cf4a43` T-806: the museum's two CORES, the tool and its picture
- `458815a50` T-805: the ferry crossing's tool and its picture
- `29137a37f` The tickets' mirror
- `323dbe94e` T-449: the link rooms' tool, and DOLDRUM CAVE drafted three ways
- `7b86c5d57` push.py: the mirror is brought current just before its check, since other lanes' tickets move all day
- `05faf10ea` The tickets' mirror
- `fa7200501` bookaudio.py --check runs where nothing is recorded (no soundfile): the audio gate works on roverbyteseer
- `5966a5f8b` Merge remote-tracking branch 'origin/main'
- `1d0774bed` T-795: the nightly tickets job moves to roverbyteseer; its slim clone takes FRM/statuses.json
- `26d43067f` Tickets nightly 2026-12-07: the Redmine export (T-581)
- `87be83054` T-640, T-641: push.py runs the push routine as a plan, and the files changed decide its checks
- `353e295b2` T-795: rom_archive.sh copies again under launchd's own rsync, and straight to the drive on roverbyteseer; egg_sync.sh prunes nothing there unless told to
- `036c11f8c` T-742: the export masks home addresses; personal detail reworded out of the tickets
- `b519c33dd` T-719, T-797: Hermes's tickets wait for the user or grooming; a lane THE METRONOME woke is shown no outside email and answers none
- `3de012a11` T-801: the daemons' retros stop at STOP, and only a person signed in runs a room
- `75da6a0df` T-739: T-224's private detail out of the public mirror; the export leaves out an edit's long before and after
- `32e989a22` T-741: check_secrets.py greps the companion, eudaimonia, embodied and praxis too
- `da8312d58` T-750: tickets.py closes without a commit (close --no-commit --reason) and supersedes (supersede --by)
- `d32894073` The tickets' mirror; THE SITE's pictures filed (T-729)
- `0ab161a64` Merge pull request #46 from CodeMusic/claude/whole-cycles
- `a7853d3e3` T-771: a cycle's tickets are read whole, past a hundred
- `2d83f15bd` Merge pull request #45 from CodeMusic/claude/two-week-cycles
- `9746bba12` T-771: two-week cycles from R2, six weeks to a Revolution
- `ba5083ccc` Merge pull request #43 from CodeMusic/story/t623-manual
- `7e0e822b9` T-623: the review's fixes: what a DAEMICOM's screen really shows, the d-pad's caveat, and the steps' missing presses
- `8d52f2869` Merge pull request #44 from CodeMusic/story/t709-shadow
- `784f9fc33` T-709: PENUMBRA, a short book for the road to Umbra, proposed. DRAFT
- `aefa718a5` T-623: THE DAEMICOM USER MANUAL, drafted from the user's prompt and what the program does today. DRAFT
- `0b036f2b3` Merge pull request #42 from CodeMusic/story/t624-familiars
- `2ea24c353` Merge pull request #41 from CodeMusic/story/t600-book
- `e5e207c56` T-625: the review's fixes: connecting and pairing covered, the way out is a combination, nothing invented about the hardware; no italics in game strings
- `0cdde0a92` T-600: every daemon's picture in the book -- the NEXUS residents' and SYMBOL's were missed -- and it refuses to print without one
- `69de2da26` T-624, T-625: THE BOOK OF FAMILIARS and THE BOOK OF TALISMANS, drafted from the user's prompts. DRAFT
- `ccf872c24` T-600 step 3: quotebook.py prints a draft of the book of quotations; the staff's lyrics no longer collide, and its review's small fixes. DRAFT
- `fd1dd65d8` Merge pull request #40 from CodeMusic/story/t600-staff
- `64927dda3` T-600: the score tool is genscore.py; genstaff.py, the BENCHMARK staff's sprites, restored
- `7b41fe899` T-600 step 2: THE STAFF -- every verse and chorus written as music in its key and colours, and a line laid out form by form (tools/genstaff.py). DRAFT
- `83bba1b22` TODO mirror: brought current from Redmine (T-802 closed)
- `1c8485c10` Merge pull request #39 from CodeMusic/story/continuity-words
- `e43eee8e7` T-757: FRM/statuses.json, one list of the statuses -- tickets.py, groom.py and metronome.py read it; check_statuses.py fails if Redmine or EUDAIMONIA's copy differs
- `25c27746a` T-644: cleanup.py -- after a release, one ticket lists the DRAFT marks, DEBUG trials, gone drift and old holds that could go; it deletes nothing
- `0cc5caeba` dreamfold: a worktree session's folds are found (its project folder's name has a dash for every mark, the dot of .claude among them)
- `f3a712c48` T-642: guardrails.py -- a release halts on a memory budget overrun and hears about a changed save struct and the DRAFT count; romrelease.py runs it and keeps each release's numbers
- `7933db86a` TODO mirror: brought current from Redmine (T-799, T-800 closed)
- `b4248237b` T-643: the smoke test a release waits on -- both editions boot, reach the title, start a game, save it and open it again, in mGBA's core in a Chrome with no window; romrelease.py runs it after the builds and files nothing if it fails
- `573c05e7d` Books: THE COMPANION tells what you can text ROVERBYTE -- PERSPECTIVE and its commands (C-748, C-749, C-750, C-760, C-762, C-765); the screens C-753 split are mapped to their sections
- `8e70429ce` T-614: three voices to pick from for the quotations' book; T-521: its picture
- `a5ab40995` T-744: the item tools write the settled words (pairing, OVERHEATED, THROTTLED, colours)
- `63d30287d` Books: PRINCIPLES OF MIND's glossary defines every key term, 165 entries (T-733); the player's manual tells the party picture and the follower colouring in, and the editions' first meeting (T-762, T-763, T-712); CLAUDE.md names dmail (T-776)
- `4964fbce0` T-707: check_lexicon says FireRed's four kept nouns out loud -- GAME CORNER, S.S. ANNE, BIKE, SAFARI -- and fails one once the user says rename
- `13c9b0bfd` Merge pull request #38 from CodeMusic/claude/company-retros
- `09c2ea54c` T-648: the review's fixes: a branch of the retro's own, one ticket however often a run dies, no patterns no retro
- `7b1b55f1f` The tickets' mirror
- `7114694f5` Books: THE SITE's pictures retaken, with where each lane's daemon is, AGENTS TALKING and THE TYPES (T-729); lineage's numbering explained and its PDF reprinted (T-725, T-726)
- `26285c484` T-712, T-798: their pictures, and the manual says the card says so
- `434f182ae` T-648: the daemons' own retros, tools/retro.py (not switched on); a woken lane's letters
- `79fe40654` Merge pull request #37 from CodeMusic/lane/playground/E-22
- `07da03ff6` T-706: textcensus.py -- how much of FireRed's text is still FireRed's: 79% of the words changed, 1,541 of 4,951 blocks byte for byte pret's
- `8efdfa8d0` E-22: the playground's host for THE WIRE, as built (wire-spike.md 1.2)
- `969ae9ed6` Books: THE COMPANION tells JOURNEY whole, choosing a meal, and the three kinds of friends (T-728, T-730); the player's manual says the small hours need a real clock (T-698); CLAUDE.md names the hermes lane (C-729)
- `293f7aead` shelfcovers: a cover that looks the same is left alone, so a reprint on another Mac changes nothing (T-734)
- `fc3780918` Merge pull request #36 from CodeMusic/claude/metronome-notes
- `c59d68bf0` T-780: the review's notes: whose letters they are, a stalled answer, a test
- `76de46710` releasedocs: names matched as written, or in a heading (T-727); every folder the app keeps pages in is walked (T-728)
- `a11c30127` Bible v11.425: the lexicon and a dozen small contradictions brought level with the ROM; the type chart reprinted with its charset (T-699, T-700, T-701, T-702, T-703, T-705, T-723, T-724, T-740, T-746)
- `bc7a23d71` Merge pull request #35 from CodeMusic/claude/metronome-shifts
- `92c72791c` Merge pull request #32 from CodeMusic/claude/frm-retros
- `8a0acf365` T-780: THE METRONOME keeps the lanes' hours, and a woken lane reads its D-Mail
- `6e7f9a101` T-319: check_agent_vocab also fails when a struct the playtester's bridge reads by fixed offset changes (tools/agent_structs.py)
- `e1d297e01` T-651: R1C2F's picks applied (carried 54, cycle 35, revolution 36, moved on 41) and R1C3H's grooming proposal (602 tickets, 36 for the cycle)
- `e0d0d5da8` Tickets nightly 2026-12-07: the Redmine export (T-581)
- `6de030b6e` Merge pull request #34 from CodeMusic/claude/reverent-rosalind-6bb71e
- `0376ea52b` T-793: dmail --reply --all, and a real person's letter says so
- `81bdda306` Merge pull request #33 from CodeMusic/claude/reverent-rosalind-6bb71e
- `404ef9706` T-776: D-Mail is on roverbyteseer, from whichever machine asks
- `5200fe6e7` T-776: tickets.py's company verbs -- dmail, rung, selfreview, oneone, feat
- `9291e13e3` Tickets: the mirror, after THE COMPANY's design and the metronome merged
- `efc765d79` Merge pull request #30 from CodeMusic/claude/reverent-rosalind-6bb71e
- `ad1aa6880` FRM: the retros' names, LevelUp++ and Fine-Tuning (the user, 2026-12-06)
- `a8e47abf7` Merge pull request #31 from CodeMusic/claude/metronome
- `6fe162be6` FRM: a retro follows every cycle, and its board (the user, 2026-12-06; E-66, T-786)
- `3c6dc7ad6` THE COMPANY: D-Mail read in Fields, time off the Navigator's, sickness from hidden state, every policy a dial (the user, 2026-12-06)
- `d4eef3b2e` T-765: the metronome can be told a lane is off shift or away (everyone is on until T-780)
- `bcde1a2a2` T-764, T-767: a scheduled run cannot start sessions, so it becomes the lane's own -- tools/metronome_task.md, one lane taken a run, grooming applied once a cycle; FRM/README.md says so
- `1eac79979` C-740: the sample -- ROVERBYTE sings its own song about the rain. DRAFT
- `0a282950f` T-765, T-766: THE METRONOME's decisions (tools/metronome.py, 20 tests) and the brief a woken lane follows
- `897f2cc49` FRM: THE COMPANY: overtime by choice or asked for, hours set on THE COMPANY page (the user, 2026-12-06; E-60)
- `af7c2ead1` TODO mirror: T-776 to T-784 opened (THE COMPANY's build)
- `118c95f71` Bible v11.424: THE COMPANY, approved by the user (2026-12-06) -- brought to the FRM as merged (LATENT cycles, the bracket rule, E-60's time off); its build tickets named
- `877bbbd12` Merge main (the FRM's company words, CodeMusic/DAEMONS#29)
- `f6d474215` Merge pull request #29 from CodeMusic/claude/frm-terms
- `dfde14e19` FRM: THE COMPANY: the three Fields, the user as Navigator, pay per week (the user, 2026-12-06), as in FRM/README.md's company's words
- `8a4d60af7` FRM: the company's words, the three Fields, six-week Revolutions and the LATENT cycle between them (the user, 2026-12-06; T-771, E-59)
- `0255d0752` Tickets: T-610 closed (the mirror)
- `0016b871b` Tickets: T-649 closed (the mirror)
- `36017a615` T-649: a demo's words are checked before they are recorded (the user, 2026-12-06, "Yes, check them") -- demoaudio writes them (--words), a session reads and corrects them and says so (--checked), and --write refuses any not checked or changed since; R1C1F's nine marked checked
- `fcb8fc67b` T-649: the demo's presentations, and R1C1F's nine -- tools/demoaudio.py makes one audio file a feature: the lane's daemon (Redmine's) says hello and presents it in its own voice (the companion's personaof.ts), other lanes that worked on it say a line in theirs, and a .json says when each line is spoken and each tracked picture or slide shows, for T-648's page. A local model drafts the words from the ticket and its commits and checks them (--words); these nine were corrected by hand before recording, T-657's written by hand. DRAFT
- `4fbc7c79d` FRM: THE COMPANY: a Field is always one lane (the user); a Conductor leads several Fields
- `f5d34fa6d` FRM: THE COMPANY, designed (DRAFT, for the user's review): D-Mail, notices, earned responsibility, shifts, pay, HR
- `59c0dc804` Tickets nightly 2026-12-06: the Redmine export (T-581)
- `96a39c1d7` Book audio: the nine recordings behind the books review, read again in their own voices (T-544)
- `4322a7ba0` bookaudio: THE COMPANION at 48k, as the TEXTBOOK is -- 111 minutes at 64k is 53.5 MB, over GitHub's 50
- `cf741e583` README and wiki: the newest release is v11.423.2 (T-762, T-763, T-696)
- `be990cce2` TODO mirror: T-696 closed, T-775 opened
- `c66518fda` ROM release v11.423.2: party icons greyed by song (T-762), the followers drawn from their approved fronts and greyed slot by slot (T-763), the certificate signed AL CLEAR (T-696)
- `9a788b643` QA: T-696, the INDEX's certificate signed AL CLEAR (engineGba ff3b02b63)
- `98a7ce288` The whole, P8: the roster (every lane, its daemon, its user and who holds it now) and lanes retired together at a project's end, as the user asked on 2026-12-01 -- with what the day showed: who held a lane had to be read from every session's own record
- `82f7274c9` The whole: the user's four rulings of 2026-12-01, by multiple choice -- built first, the first demo and the machines (D7); the agent a plugin on a fork pinned at upstream's tag (D2); the Tiiny a host beside it and the hub's bridge on it as a connector (D3); a PARALLAX between two daemon seats allowed and marked as its own (D4) -- and file_tickets_the_whole.py, its fifteen tickets to file from a machine that reaches Redmine (a dry run without --write)
- `a57f5e6b8` The whole, consolidated: the Tiiny's own pages read first-hand (dev.tiiny.ai, the SDK v0.0.7, and help.tiiny.ai) -- the SDK manages the device and runs models and is no way to put a program on it; only a web app lives on the Tiiny and the store's Hermes is a desktop app; a custom MCP connector is the one documented door; one call with its key gives its load and loaded models. So a host beside it, and the hub's bridge as its connector (DRAFT)
- `492efd16b` The whole, consolidated: what the three earlier sessions and the public pages added -- a host already tells its hub its load on every ask and the hub publishes its hosts (THE BRAIN's connectome), so THE MACHINES needs no second agent; Hermes found running on the hot model with its bridge built; the Tiiny's own health routes; the three models' place in a tenancy; two more of the method's own rules the ask meets (the report nobody reads, one mind in every seat); what already waits on the user elsewhere (DRAFT)
- `f4519a8bc` The whole, consolidated (DRAFT): the 2026-12-01 ask set beside what is ruled and built -- eight new pieces (the host fills THE MACHINES, the Tiiny, the house's agent, the breath as a setting, the live demo, managers and the 1:1, the company, agents hired and let go), where it meets the method's own rules, an order in cycles and the decisions for the user (docs/plans). Nothing built; no ticket filed off the tailnet

## The design bible's own entry for v11.425

### v11.425 — 2026-12-07

- **The lexicon brought level with the ROM** (T-702, T-746): MARK, CHAMPION, PORT, CC-7 and WATCHDOG where CERT, *(incumbent)*, COLD STORAGE, PACKAGE and PREEMPT stood; 1.7's PORT sweep is done; 4.39's deck is Above and Below.
- **Small contradictions closed**: TY hired SCORN, so *never in a room* goes from 8.2a and 4.34 (T-700); four of the seven understandings are the mainland's (T-701); S.T.A.R.R. is awake and waiting, and CRYSTAL's one speech to AL is recorded (T-703); HALFTONE is grey until the book is mended, in 3.6 and 3.7 too (T-705); 9.38 says EMBODIED is being built (T-723); 9.37 counts eight plates and thirty references (T-724).
- **The type chart reprinted** with its charset, so every ×½ prints (T-699).
- Some lines reworded to keep what the first page keeps private (T-740).
- Section 10: one Open question (DAEMON LEAGUE beside REVIEW BOARD). No design decision changed.

## Patches

*Apply one to the ROM it names, in any BPS patcher (Rom Patcher JS works in a browser). Each checks the ROM's CRC and refuses the wrong one. Step by step, with every checksum: `ROM RELEASE/HOW_TO_PATCH.md`.*

| patch | apply it to | that ROM's SHA-1 | tested on |
|---|---|---|---|
| `PATCHES/DAEMONS CONTENT for FireRed 1.0.bps` | Pokemon FireRed (USA) 1.0 | `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTENT for FireRed Rev 1.bps` | Pokemon FireRed (USA, Europe) Rev 1 | `dd5945db9b930750cb39d00c84da8571feebf417` | a real cart, dumped |
| `PATCHES/DAEMONS CONTEXT for LeafGreen 1.0.bps` | Pokemon LeafGreen (USA) 1.0 | `574fa542ffebb14be69902d1d36f1ec0a4afd71e` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen Rev 1.bps` | Pokemon LeafGreen (USA, Europe) Rev 1 | `7862c67bdecbe21d1d69ce082ce34327e1c6ed5e` | a real cart, dumped |
