# T-657: the islands' speech in pictures -- DRAFT

Bible 9.40, decided 2026-11-30: the islands' people speak in pictures, grouped as ideas and never strung into
sentences; their signs, menus, narration and the services they share with the mainland stay in words; nothing
translates it back. This folder holds the survey of every island line, one picture vocabulary, and **ONE ISLAND
drafted in full**. Every draft here is DRAFT. Nothing is built, and the engine was read, not changed.

`speech.json` holds it all: `vocabulary`, `counts`, and `one_island` (each line's label, its words exactly as
in the `.inc`, and its draft). How to read a draft: glyph ids separated by spaces, `_` a gap between ideas, `/` a new
line, `|` a new page. `{PLAYER}` and `NAME:X` are names left as words, and `…` is the font's own ellipsis.
Every drafted line was checked against the 208px limit (14px a glyph, 6px a gap, 6px a letter of a name). None is over.

## Counts: distinct strings that each island's maps can print

| island | people | visitors | narration | signs | shared |
|---|---|---|---|---|---|
| ONE | 106 | 16 | 15 | 9 | 71 |
| TWO | 46 | 0 | 8 | 2 | 85 |
| THREE | 88 | 0 | 9 | 2 | 72 |
| FOUR | 84 | 0 | 8 | 1 | 72 |
| FIVE | 90 | 37 | 22 | 1 | 70 |
| SIX | 139 | 3 | 14 | 5 | 72 |
| SEVEN | 113 | 0 | 11 | 4 | 74 |
| **all** | **666** | 56 | 87 | 24 | -- |

- **people**: what changes to pictures. This covers person objects, trainers (intro, defeat, after-battle, rematch,
  not-enough-daemons) and cutscene lines.
- **visitors**: mainlanders on the islands (HOLT, the ROCKETs, GIOVANNI, TY). They are **recommended to keep their
  words** (see below). TWO to SEVEN are counted by a script, so an untagged cutscene line by a visitor lands in
  *people* there, and the visitor figures are a floor.
- **shared**: lines from files the mainland also prints: nurse, mart, cable club (42 of each island's), PC, ferry,
  companion, groves. These stay in words.
- ONE ISLAND is checked by hand. The rest is an estimate (`counts_note` in the json says how it was made). Text
  printed from C (Trainer Tower, Game Corner prizes) is not counted.

## The vocabulary: 74 ids

*Now 76: MUSHROOM (batch 2) and SPOON (batch 3) were appended, in that order, after these 74.*

That is 72 new glyphs, because QUESTION and EXCLAIM are the font's own `?` and `!`. It is 71 concepts if the four
arrows count as one glyph drawn four ways. Each glyph is a single-ink pictogram of about 14x16, with no letters and
no digits. A number is shown by repeating a glyph (three ISLAND are islands one to three). The faces (SMILE, FROWN,
TEAR) could borrow from the follower's daemon-emoji drawings (T-431, `tools/genemoji.py`). **uses** is a keyword
estimate over all seven islands' people lines. **one** is the exact count of ONE ISLAND drafts that use the glyph.
ICE, CAVE, EGG, MUSIC and GAME go unused on ONE ISLAND and are there for FOUR (ice, the day-care couple), TWO (the
Game Corner), SIX and SEVEN (ruins, caves).

| id | draw | uses | one |
|---|---|---|---|
| ME | a figure whose hand rests flat on its own chest | 399 | 44 |
| YOU | a hand, index finger out, pointing away from the speaker | 290 | 33 |
| PERSON | one standing figure: round head, triangle body | 48 | 10 |
| PEOPLE | three standing figures overlapped, the middle one taller | 114 | 10 |
| CHILD | a small figure, head large for its body | 18 | 6 |
| ELDER | a figure bent over a walking stick | 12 | 1 |
| FAMILY | a tall figure and a short one holding hands under one roof line | 20 | 9 |
| TOGETHER | two hands clasped | 29 | 10 |
| DAEMON | a small machine-creature face: rounded square head, one antenna with a dot, two dot eyes, a seam for a mouth | 115 | 11 |
| EYE | an open eye, almond outline with a round pupil | 56 | 6 |
| EAR | an ear in profile, one curl inside | 9 | 2 |
| MOUTH | open lips, three short lines coming out (speech) | 52 | 9 |
| HAND | an open palm held up, fingers together (hello, help, give) | 97 | 21 |
| MIND | a head in profile with a small spark inside | 79 | 10 |
| HEART | a heart outline, filled with the ink | 83 | 18 |
| SMILE | a round face, two dots and an upturned arc | 34 | 18 |
| FROWN | a round face, two dots and a downturned arc | 20 | 9 |
| TEAR | a single teardrop, its point up | 3 | 3 |
| SLEEP | a figure lying flat under a curved blanket line | 6 | 6 |
| STRONG | a bent arm, the bicep raised | 35 | 13 |
| SUN | a filled disc with eight short rays | 32 | 14 |
| MOON | a crescent, horns to the side | 3 | 1 |
| STAR | a five-point star outline (also: wish, famous, first) | 14 | 9 |
| WIND | three curling horizontal strokes | 15 | 1 |
| SEA | three stacked wave lines | 18 | 18 |
| WATER | a single droplet, round below | 22 | 8 |
| FIRE | a flame of three tongues | 6 | 7 |
| ICE | a six-armed snowflake | 5 | 0 |
| MOUNTAIN | a peak with a snow line | 4 | 7 |
| ISLAND | a mound with one palm, on a wave line | 48 | 18 |
| TREE | a round crown on a straight trunk | 13 | 2 |
| ROCK | a lumpy boulder with one crack line | 11 | 2 |
| CAVE | an arch filled dark, a lip of rock above | 20 | 0 |
| BIRD | a bird in flight, two arcs for wings | 10 | 1 |
| FISH | a fish side-on, tail forked | 4 | 3 |
| EGG | an egg, upright, with a speckle | 25 | 0 |
| HOME | a house: square, pitched roof, one door | 41 | 6 |
| BOAT | a hull with one sail | 11 | 5 |
| MACHINE | a screen on a stand, two dots on its face (a terminal) | 16 | 14 |
| LINK | two chain links joined | 19 | 11 |
| GEM | a faceted gem, table top and pointed base | 5 | 5 |
| KEY | an old key: ring bow, straight shaft, two teeth | 3 | 2 |
| BOOK | an open book, two pages | 17 | 5 |
| GIFT | a box with a bow on top | 29 | 5 |
| MAP | a folded map, three panels with a dotted path | 47 | 1 |
| TICKET | a ticket with notched ends | 4 | 3 |
| MUSIC | a pair of joined eighth notes | 8 | 0 |
| GAME | a die showing five pips (pips, not digits) | 9 | 0 |
| FOOD | a bowl with three steam lines | 13 | 9 |
| CLOTHES | a shirt laid flat (also cap, outfit, makeup) | 12 | 4 |
| FIGHT | two fists meeting, a spark between them | 52 | 10 |
| WIN | a flag raised on a pole | 39 | 2 |
| LOSE | the same flag, fallen, pole tipped | 28 | 6 |
| WALK | two footprints, one ahead of the other | 113 | 6 |
| SWIM | a head and one arm above three wave lines | 13 | 4 |
| SEARCH | a magnifying glass | 28 | 5 |
| BREAK | a shape split by a zigzag crack (break, hurt) | 7 | 6 |
| HOT | three wavy rising lines (heat, warm, sweat) | 15 | 11 |
| TIME_PAST | a curved arrow turning back on itself (anticlockwise hook) | 95 | 6 |
| TIME_NOW | a dot inside a ring | 53 | 15 |
| TIME_FUTURE | a curved arrow turning forward (clockwise hook) | 103 | 8 |
| AGAIN | a circle of arrow closing on itself | 82 | 12 |
| WAIT | an hourglass | 64 | 6 |
| QUESTION | the font's own ? mark (no new glyph needed) | 177 | 35 |
| EXCLAIM | the font's own ! mark (no new glyph needed) | 253 | 32 |
| YES | a tick | 60 | 11 |
| NO | a cross of two strokes | 176 | 31 |
| MANY | three dots in a triangle | 86 | 7 |
| BIG | four corner marks pointing outward | 25 | 17 |
| GOOD | a thumb up | 65 | 24 |
| ARROW_UP | a straight arrow pointing up (also: above, north) | 40 | 6 |
| ARROW_DOWN | a straight arrow pointing down (also: here, below) | 73 | 5 |
| ARROW_LEFT | a straight arrow pointing west (also: from, back) | 62 | 3 |
| ARROW_RIGHT | a straight arrow pointing east (also: to, away, onward) | 217 | 10 |

Conventions the drafts settle on:
- `ARROW_DOWN` is *here*.
- FROWN HAND is *sorry*, and HEART HAND is *thank you*.
- SLEEP STAR is *a dream*.
- MANY HOME across the sea is the mainland.
- More SEA means further away: one SEA is GAMUT, three is HOENN.
- BOOK PERSON is an ARCHIVIST.
- STAR is famous, first, and a wish.

## ONE ISLAND: 122 people's lines, 106 drafted, 16 left to HOLT

All 106 islanders' lines are drafted. 58 of them belong to 14 trainers on KINDLE ROAD and TREASURE BEACH,
counting every rematch and the twins' not-enough lines. CELIO has 29. The other 19 come from the old man, the lass,
the teacher, the spa's six, the beach boy and the Center's crowd. The other 16 are HOLT's, and they are left in words.

## Open: decisions for the user

1. **`keep_words`: CELIO's DOLDRUM** (`OneIsland_PokemonCenter_1F_Text_SomethingElseAnswered`). This is the only
   sign anywhere that DOLDRUM CAVE has opened (8.2a). Every page before the last draws well: two hands linked, a
   third thing listening, a very long time, on no island. *Recommended*: the log gives one word, so CELIO points at
   the MACHINE and **DOLDRUM** stands alone as a name. The machine speaks it, not the island. *Alternative*: draw it
   as `WIND NO _ SEA _ CAVE` and trust the player.
2. **HOLT keeps his words** (16 lines, marked `visitor`). The arrival scene then shows both ways of speaking side
   by side: HOLT talks, CELIO answers in pictures, and HOLT understands him without translating. The same rule
   would cover the ROCKETs, GIOVANNI and TY on FIVE (37 lines).
3. **Names stay words.** `{PLAYER}` stays a word, and *recommended* the same for people's names in a line (HOLT,
   CELIO, CHOLERIC) and for the speaker tags (`CELIO:`, `KIA:`, `MIK:`). Where a name was not needed it was
   drawn instead: KIA as FAMILY, LANETTE as a person over three seas, BLANCHE TOWN left out.
4. **Rules carried by pictures, not kept** (each flagged in `notes`):
   - The twins' *bring two daemons* (`DAEMON DAEMON _ YES / DAEMON _ NO`). The mainland twins teach it in words first.
   - The spa's *go to the middle* (YOU drawn between four WATER). This one is worth watching in a field test.
   - CELIO's gem is on *this island*, kept as the words had it. Adding MOUNTAIN FIRE would point harder, but it
     would change the hint.

## See first

- **The teacher**, `OneIsland_House1_Text_GazeUponVolcanoOnSunnyDays` (T-310's CASE 5): *TIME_PAST _ ME BOOK
  CHILD MANY / MOUNTAIN HOME _ MOUNTAIN FIRE | SUN _ ME EYE MOUNTAIN / CHILD CHILD CHILD QUESTION _ AGAIN |
  TIME_PAST TIME_PAST TIME_PAST TIME_PAST / TIME_NOW _ CHILD CHILD CHILD QUESTION*. Forty years with no digits, and
  the counting shown, never named.
- **AMARA's rematch**: *SEA ME SLEEP _ SMILE / TIME_PAST TIME_NOW TIME_FUTURE _ EYE NO*. This is 9.40's past,
  present and future side by side, unseen.
- **CELIO on HOLT** (a Fame Checker fact): *NAME:HOLT _ MACHINE HOME / SEA ARROW_RIGHT | PEOPLE WALK ARROW_RIGHT _
  NAME:HOLT SMILE / PEOPLE WALK ARROW_LEFT*. People come, he smiles, people go.

## Decided by the user, 2026-11-30 (multiple choice, every recommendation)

- Emoji are text-coloured glyphs drawn into the message font; island PEOPLE's own lines (trainers included) turn to
  emoji; narration, signs and lines shared with the mainland stay words; one island at a time, a sheet each.
- The GARDEN OF ECHOES' animals (ROUTE 24's grove) speak emoji; the mole's last line may stay words.
- One carved line at each island grove's fir, in the mirror alphabet (`grove_carvings.md`).
- Names stay words inside emoji lines (HOLT, CELIO, {PLAYER}).
- Visitors from the mainland (HOLT, the ROCKETs, GIOVANNI, TY) keep their words.
- CELIO's DOLDRUM page: pictures, with the cave's name DOLDRUM standing alone as a word.


## Batch 2: the GARDEN OF ECHOES and TWO ISLAND -- DRAFT, built 2026-12-01

### Decided by the user, 2026-12-01 (every recommendation)

1. **The GARDEN**: the hare's, magpie's and mole's spoken lines are pictures as drafted. The mole's last line,
   "Where was that? I had it written.", **stays in words**. Narration ("The stone is cold.", the SUBTLE LAYER read)
   stays words.
2. **MUSHROOM**, the 73rd glyph (id 72, `{E_MUSHROOM}`), is appended at the end of the vocabulary: a domed cap with
   two spots on a short thick stem. The ROUTINE ARCHIVIST's four lines use it in place of FOOD, and his price is
   pictures: `MUSHROOM MUSHROOM _ YES / MUSHROOM BIG _ YES` (noun then BIG, as ONE ISLAND draws FISH BIG and ROCK BIG).
3. **Visitors**: the shopkeeper, the biker and the game corner info man keep their words (8 lines).
4. **The full bag**: `TwoIsland_JoyfulGameCorner_Text_NotGoingToFitInBag` stays in words.
5. Every other TWO ISLAND person's line is pictures as drafted. Names stay letters; `port_t657.py` keeps
   `{STR_VAR_1}` and `{STR_VAR_2}` as names, measured as ten and twelve W.

Built: GARDEN 9 lines in pictures (1 kept in words); TWO ISLAND 37 in pictures (8 visitors' and 1 keep_words in words).
`speech2.json` carries the decisions (`decided`, and on each line it touches). The text below is the draft as it went
to the user.

Bible 9.40. Every draft here is DRAFT. The engine was read, not changed. `speech2.json` uses the same field shapes
as batch 1's `one_island`: `garden` and `two_island` (label, speaker, words exactly as in the `.inc`, emoji, and
`visitor` / `keep_words` / `notes` where they apply), plus `proposed_glyphs`. The drafts used only the 74 ids; the user's MUSHROOM (below) is now the 75th.
`build.py` rebuilds the json from `drafts.py` and measures every line by importing dm-t657's `tools/port_t657.py`
against eng-t657. It counts `{PLAYER}` as seven W, `{STR_VAR_1}` (a species) as ten W and `{STR_VAR_2}` (a ROUTINE)
as twelve W, and checks for no more than three lines on a page. **It measured 210 lines. The widest is 104px, and
none is over 208px.**

### Counts

- **GARDEN**: 10 spoken lines, all drafted (hare 1, magpie 3, mole 6). Two things stay in words because they are
  narration: "The stone is cold." and the SUBTLE LAYER read that the cairn prints from C.
- **TWO ISLAND**: 46 people's strings, all drafted, which matches batch 1's estimate of 46.
  - 38 are islanders: the sailor, the woman, the beauty, the daemon maniac, the boy, the little boy, the Center's
    two, the ROUTINE ARCHIVIST's 8, the writer, the cape's old woman's 9, LOSTELLE's daddy's 10 and LOSTELLE's 2.
  - 8 are marked `visitor: "proposed"`: the shopkeeper's 4, the biker's 2 and the game corner info man's 2.
  - 3 carry `keep_words`.
  - TWO ISLAND has **no trainers**: none of its maps has a trainer object, so `trainers.inc` holds nothing for it.
  - These stay in words: the 3 signs, the 4 receipts ("handed over", "received"), the mart, the ferry, the nurse,
    the cable club, and the game corner's attendant and info-man lines after the rescue (all from `cable_club.inc`).
- **One new convention**: writing is `HAND BOOK`. The mole and the writer share it.

### The GARDEN's drafts

| line | words | pictures |
|---|---|---|
| hare | Oh. Thank you. | `… _ HEART HAND` |
| magpie | It was warm, the day I found it. | `TIME_PAST SUN _ ME EYE ROCK / ROCK HOT _ SMILE` |
| magpie | I keep it here so it stays. | `ME _ ROCK ARROW_DOWN / SUN HOT _ TIME_FUTURE TIME_FUTURE` |
| magpie | Touch it, if you like. Gently. | `ROCK _ YOU HAND QUESTION / … HAND HEART` |
| mole | Leaf, leaf, leaf. / North wind, two knots. | `TREE TREE TREE / ARROW_UP WIND _ LINK LINK` |
| mole | I have nearly all of it. | `ME HAND BOOK _ TREE WIND SUN / YES YES YES …` |
| mole | The light was here. / I have it down. | `TIME_PAST _ SUN ARROW_DOWN / ME HAND BOOK _ YES` |
| mole | I hear it is beautiful. / I have that down too. | `ME EAR _ EYE HEART / ME HAND BOOK _ YES AGAIN` |
| mole (the song PLAYed) | ... | `…` |
| mole (the song PLAYed) | Where was that? I had it written. | **keep words** (recommended); alternative `ARROW_DOWN QUESTION / ME HAND BOOK _ TIME_PAST …` |

- **The magpie found its stone.** In the pictures it SAW the stone (`ME EYE ROCK`). There is no HAND and no SEARCH,
  so nothing is grasped or hunted.
- **The magpie's mistake is not drawn.** What it keeps is the warm sun, carried into the future. The cold stone the
  player touches next is the only answer.
- **The moral is never drawn.**
- **The mole hears the beauty it never saw**: its EAR, not its EYE.

### Why the mole's last line should stay words (recommended)

The user allowed one break, and this line is the right place for it:
- The mole is the one that writes everything down. When the player's listening reaches it, the record speaks for
  one line.
- It is new speech, not a translation of any picture, so the rule that nothing translates the pictures back is kept.
- It is the line the bible quotes in 3.4.

### keep_words: these go to the user

1. **The ROUTINE ARCHIVIST's price**: `TwoIsland_House_Text_TeachMonMoveForMushroom` and `..._NeedMushroomOrTwoToLearnMove`.
   - The deal is two TINYMUSHROOMS or one BIG MUSHROOM. With only the 74 ids, a mushroom has to be FOOD, and the two
     kinds blur together.
   - He is the game's only move relearner.
   - *Recommended*: pictures if the MUSHROOM glyph below is added, words if it is not.
2. **The full POOL**: `TwoIsland_JoyfulGameCorner_Text_NotGoingToFitInBag`. When the bag is full, the reward is
   held back. That is a mechanic and it is rare. *Recommended*: words.
3. **(GARDEN) the mole's last line**, as above. *Recommended*: words.

### Decisions on visitors (`visitor: "proposed"`)

- **The shopkeeper** (4 lines). He moved here from VERDIGRIS, and his own line says "I'm from GAMUT".
  - *Recommended*: words. His line after the rescue, about THREE ISLAND changing its mind about GAMUT people, only
    lands if he speaks as a mainlander.
  - The pictures are drafted as the alternative: a settler who has learned them.
- **The biker** (2 lines). He is a mainland gang member who finds the islands "confusing".
  - *Recommended*: words, like the ROCKETs. The scene then repeats ONE ISLAND's: he talks, LOSTELLE's daddy answers
    in pictures, and he gets it ("Oh, oh, gotcha").
- **The game corner info man** (2 lines). He might be the shopkeeper's brother, but the code never says so.
  - *Recommended*: he follows whatever is decided for the shopkeeper.

Smaller drops, each one noted in its line's `notes`:
- The red roof of LOSTELLE's house is gone. A glyph has one ink and no colour, and no progress depends on the roof.
- The shopkeeper's money is gone. There is no glyph for it and none is needed.

### Proposed glyph

- **MUSHROOM**: a domed cap with two spots, on a short thick stem. It would make the ARCHIVIST's price exact
  (`MUSHROOM MUSHROOM / MUSHROOM BIG`) and turn his two keep_words lines into pictures. The drafts use FOOD for now.

### Engine note

`port_t657.py`'s `token()` does not accept `{STR_VAR_1}` or `{STR_VAR_2}` yet. The cape's tutor needs both, kept as
names the way `{PLAYER}` is. The tool would also need TWO ISLAND's files in `FILES`, plus `move_tutors.inc` for the
tutor's labels, which are `Text_*` in `TwoIsland_CapeBrink_House/text.inc`.

### See these three first

1. **The writer**, `TwoIsland_House_Text_Writer` (T-310's CASE 4):
   `ME HAND BOOK _ AGAIN / TIME_PAST TIME_PAST TIME_PAST | SUN _ ME HAND BOOK / ARROW_RIGHT ARROW_RIGHT _ NO | SUN _ ME HAND BOOK / ARROW_RIGHT ARROW_RIGHT _ NO | ME EYE _ ARROW_DOWN YES / ARROW_RIGHT _ EYE NO`.
   The same page appears twice, so the player reads the loop instead of being told about it.
2. **CHOLERIC and the tide** (the beauty, a Fame Checker beat):
   `... | SEA ARROW_UP _ EAR NO / NAME:CHOLERIC _ FROWN HAND SEA`. The sea rose and did not listen, and he said sorry
   to it.
3. **The magpie's two lines** (above). These are the words the user chose most carefully: found, not took; and the
   keeping that is never judged.

## Batch 3: THREE ISLAND -- DRAFT, built 2026-12-01

### Decided by the user, 2026-12-01 (every recommendation)

1. **Visitors**: the bikers and PAXTON (the GAMUT RIDER FEDERATION) keep their words, 21 lines. The invasion plays
   as two tongues meeting: the bikers talk, the islanders answer in pictures.
2. **The three full-bag lines stay words**: `ThreeIsland_Text_OhYourBagIsFull`,
   `ThreeIsland_DunsparceTunnel_Text_WhoopsBagCrammedFull` and `ThreeIsland_BerryForest_Text_BerryPouchIsFull`.
3. **LONGCROSS is drawn**: `SEA LINK` with the westward arrow, as drafted (not `NAME:LONGCROSS`).
4. **SPOON**, the 74th glyph (id 73, `{E_SPOON}`), is appended at the end of the vocabulary (`speech.json` and
   `tools/genemojifont.py`; ids are positional, never reordered): a spoon, bowl up, handle straight down, unbent. Its
   advance is 10px. The spoon-bender's line uses it, its `emoji_with_spoon` draft now its `emoji`:
   `MOUTH MOUTH MOUTH … / EXCLAIM EXCLAIM | … NO EXCLAIM / ME MIND _ SPOON BREAK NO | SPOON NO QUESTION … / EYE PERSON QUESTION`.
   The hand version is kept as `emoji_before_spoon`.
5. Every other THREE ISLAND person's line is pictures as drafted (64 lines). Names stay letters.

Built: THREE ISLAND **64 lines in pictures** across 13 files (the town 10, the port 3, the houses 8, the mart 3, the
Center 3, the tunnel 3, LONGCROSS 23 plus its seven rematch intros in `data/text/trainers.inc`, the wood 4);
**21 visitors' lines and 3 keep_words lines in words**. The widest built line is 123px. `speech3.json` carries the
decisions (`decided`, and on each line it touches). The text below is the draft as it went to the user.

Bible 9.40. Every draft here is DRAFT. The engine was read, not changed.
`speech3.json` uses speech2.json's field shapes: `three_island`, a list of {map, label, speaker, words exactly as in
the `.inc`, emoji, and `visitor` / `keep_words` / `notes` where they apply, plus `widest_px`}, then `proposed_glyphs` and
`conventions_new`. `drafts3.py` rebuilds the json. It reads each line's words from eng-t657 by label, and measures every
line by importing dm-t657's `tools/port_t657.py`, with THREE ISLAND's twelve `text.inc` files added to its `FILES`.
The drafts use only the 75 existing ids. SPOON appears only in the alternative `emoji_with_spoon`, where it is measured
as a 14px glyph.

**226 lines measured. The widest is 123px (LOSTELLE at home, with `{PLAYER}` counted as seven W). None is over
208px, and no page has more than three lines.**

### Counts

There are **88 people's strings**, which matches batch 1's estimate of 88.

| map | strings | in pictures | visitors (words) | keep_words |
|---|---|---|---|---|
| THREE ISLAND (town) | 30 | 10 | 19 | 1 |
| THREE ISLAND PORT | 5 | 3 | 2 | -- |
| houses 1-5 | 8 | 8 | -- | -- |
| mart, Center 1F | 6 | 6 | -- | -- |
| DUNSPARCE TUNNEL (the prospector) | 4 | 3 | -- | 1 |
| LONGCROSS (BOND BRIDGE): 7 trainers | 30 | 30 | -- | -- |
| DENSE WOOD (BERRY FOREST): LOSTELLE | 5 | 4 | -- | 1 |
| **all** | **88** | **64** | **21** | **3** |

- 67 lines have an emoji draft: the 64 in pictures, plus the three keep_words lines, which carry their pictures as the
  alternative. The 21 visitors' lines have no draft.
- **Trainers.**
  - LONGCROSS has seven trainer objects: NIKKI, VIOLET, AMIRA, ALEXIS, TISHA and the twins JOY and MEG. Their intro,
    defeat and post-battle lines are in `ThreeIsland_BondBridge/text.inc`. Their seven rematch intros are in
    `data/text/trainers.inc`. Their scripts are in `data/scripts/trainers.inc`.
  - The four biker trainers (three goons and PAXTON) fight from the town's cutscene. Their lines are all in
    `ThreeIsland/text.inc`.
  - DENSE WOOD and the other maps have no trainers.
- **These stay in words.**
  - Signs: the island sign, the two at LONGCROSS, and the two in the wood.
  - Narration: "Rare rocks and gems are displayed."
  - Receipts: the SNAPSHOT, the berry and the NUGGET.
  - Lines shared with the mainland: the nurse, the mart clerk, the cable club on 2F, and the ferry sailor in the HARBOR.
  - DUALCORE's cry, "Gigiih!". It is a daemon's cry, not a person's speech.
  - The grove's fir carving, which is batch 1's `grove_carvings.md` rule.

### THREE ISLAND's own story, as this fork has it

1. **The invasion.** The GAMUT RIDER FEDERATION (the COURIER) ride over from the mainland to "take" the island.
   - Two islanders stand up to them. The player fights three goons and then PAXTON, and the bikers leave.
   - The pictures keep what changed: the bikes are PEOPLE MACHINE, and they go, ARROW_RIGHT.
   - They also keep where they came from: across the sea, MANY HOME.
2. **The lost child.** The pointers are drawn with the real directions.
   - The second islander's line ends `NAME:LOSTELLE _ TIME_PAST / WALK ARROW_LEFT _ SEA LINK`. LONGCROSS is a bridge,
     and it leaves the town to the west.
   - LOSTELLE's friend says `NAME:LOSTELLE _ TREE TREE TREE / ARROW_RIGHT QUESTION`, then `TREE FOOD _ HAND HAND /
     FOOD ARROW_RIGHT FAMILY`. She is picking berries for her daddy's lunch.
   - VIOLET on the bridge says `YOU WALK ARROW_LEFT … / TREE TREE TREE _ YES`.
   - The signs at the bridge and in the wood name both places in words, so the pictures and the words meet.
3. **What changed, said by the port woman**: `PEOPLE MACHINE _ ARROW_RIGHT / NAME:LOSTELLE _ HOME GOOD`.

New conventions: a bridge is `SEA LINK` and the DENSE WOOD is `TREE TREE TREE`. BERRIES are `TREE FOOD` and the bikers
are `PEOPLE MACHINE`. The police are `PEOPLE STRONG` and ghosts are `PEOPLE EYE NO`, people you cannot see. Imagining is
`MIND EYE` and healing is `DAEMON HEART`.

### For the user

1. **The bikers and PAXTON are visitors** (21 lines, marked `visitor: "proposed"`, with no emoji drafted).
   - *Recommended: words.* They are the GAMUT RIDER FEDERATION, said in their own words, and they came over to take
     the island.
   - The invasion then plays out as two tongues meeting. The bikers talk and the islanders answer in pictures.
   - BIKER 2's "Aren't you from GAMUT? You should be on our side!" only lands if the player speaks as the bikers do.
   - The batch 1 and batch 2 decisions on HOLT, the ROCKETs and TWO ISLAND's biker already point this way.
2. **The three full-bag lines** are marked `keep_words`. *Recommended: words* for all three, following the user's
   TWO ISLAND decision. Each has its pictures drafted as the alternative.
   - `ThreeIsland_Text_OhYourBagIsFull`: the SNAPSHOT is held until the player has room.
   - `ThreeIsland_DunsparceTunnel_Text_WhoopsBagCrammedFull`: the NUGGET comes "later".
   - `ThreeIsland_BerryForest_Text_BerryPouchIsFull`: this one is harsher. The berry is **not** held, and the script
     goes on without it.
3. **LONGCROSS: draw it, or keep the name?**
   - *Recommended: draw it*, as `SEA LINK` with a westward arrow. Places have been drawn throughout (GAMUT, THREE
     ISLAND, VERDIGRIS), and the bridge's own sign names it in words.
   - Alternative: `WALK ARROW_LEFT _ NAME:LONGCROSS`, which measures 86px.
4. **The proposed SPOON glyph** (below). *Recommended: add it.*
5. **Smaller choices**, each in its line's `notes`:
   - DUALCORE stays a name (a species, as `{STR_VAR_1}` does).
   - AMIRA's float ring is dropped.
   - "Lying" becomes Papa's mouth saying no, no, no.
   - The "nuggets of wisdom" pun becomes MIND GEM.
   - The twins' "one DAEMON isn't enough" is carried in pictures (`DAEMON DAEMON _ YES / DAEMON _ NO`), as ONE ISLAND's
     MIK and KIA were.

### Proposed glyph

- **SPOON**: a spoon, bowl up, handle straight down. It is drawn unbent, because the bend is the question.
  - It is for the spoon-bender in House 2, T-503's rewrite: "Maybe it was never the spoon. Maybe it was who was
    watching."
  - The same spoon appears in MATTE's BRAZEN lines and in THE SUBTLE LAYER's "Do not try to bend the spoon", and both
    of those are in words. SPOON lets the pictures meet them.
  - Drafted both ways:
    - Without SPOON (`emoji`): `… NO EXCLAIM / ME MIND _ HAND BREAK NO | HAND NO QUESTION … / EYE PERSON QUESTION`.
      It reads, but it loses the tie.
    - With SPOON (`emoji_with_spoon`): `ME MIND _ SPOON BREAK NO | SPOON NO QUESTION … / EYE PERSON QUESTION`.
  - Only one line uses it.

### See these three first

1. **The bridge-builder** (House 3, T-310's CASE 1). The third page is the same line three times, so the player counts
   the checking instead of being told about it.
   `TIME_PAST _ ME HAND _ SEA LINK / ME HAND BOOK _ MANY MANY / ME MIND EYE _ SEA LINK BREAK |
   ME HOME ARROW_DOWN / ARROW_UP BIG NO _ BREAK NO | TIME_NOW _ ME HAND KEY / ME HAND KEY / ME HAND KEY |
   HOME _ KEY NO QUESTION / MANY MANY MANY _ WALK ARROW_DOWN …`
2. **LOSTELLE lost in the wood**. She speaks of herself by name, so her name stays in the third page.
   `LOSTELLE: TEAR … MOUTH … EXCLAIM / HAND EXCLAIM | TIME_PAST _ DAEMON ARROW_DOWN / FROWN FROWN |
   DAEMON _ AGAIN AGAIN / NAME:LOSTELLE _ TEAR | ME WALK NO _ TEAR / HOME ARROW_RIGHT _ HEART …`
3. **The islander facing the bikers**, who answer him in words.
   `FROWN … YOU … / PEOPLE MANY _ STRONG / PERSON _ STRONG NO …`. Tough in a pack is drawn as the comparison itself.

### Engine note

For `port_t657.py` to write this batch:
- add a `("three_island", "THREE ISLAND", SPEECH3)` section;
- add the twelve THREE ISLAND `text.inc` files to `FILES` (`data/text/trainers.inc` is already there).

`emoji_with_spoon` needs SPOON in the vocabulary and the charmap (`genemojifont.py`) before it can replace `emoji`.

## Batch 4: FOUR ISLAND -- DRAFT, built 2026-12-04

*Drafted and built by the game lane on 2026-12-04 while the user was away, by the precedents the user set for batches 2
and 3 on 2026-12-01. No new glyph: the 76 suffice. One question went to the user (below).*

### Decided by precedent (the user's choices of 2026-12-01)

1. **Visitors**: AL (the rival, on his EGG) and the CORPUS grunt in STILLFALL CAVE keep their words, 7 lines.
2. **Mechanics stay words**: the DAY-CARE's no room for the EGG, money short, the party full, and the price before
   YES/NO (`DayCare_Text_ItWillCostX`). The two receipts (`ReceivedEgg`, `TookBackMon`) are narration.
3. **TULIKKO speaks in pictures**, as the GARDEN OF ECHOES' hare, magpie and mole do: an islander, and every person an
   animal. Its sparks are `FIRE ARROW_UP`; the conjugate light's two colours are `FIRE TOGETHER FIRE`.
4. **The DAY-CARE couple speak in pictures** (`data/text/day_care.inc`, printed only on FOUR ISLAND; Route 5's man
   has his own words). The DAY-CARE is `DAEMON HOME`; a wife or husband `HEART PERSON`; the species and levels the
   game fills in stay as printed. The one-daemon rule is drawn, as ONE ISLAND's MIK rule was.
5. **The BLOCK WRITE tutor speaks in pictures** (his words live in the centre's file): the move is
   `BIG ARROW_DOWN FIGHT`, a weight coming down; the party menu and YES/NO stay words, as TWO ISLAND's tutor.
6. **CORPUS is kept as a name** (`NAME:CORPUS`), as names stay letters.

### Asked (T-657, 2026-12-04) -- answered the same day: words, as a visitor

**PHLEGMATIC** was born on FOUR ISLAND and sits on the REVIEW BOARD. Her 8 lines (her house, STILLFALL CAVE) stay in
words until the user answers; `emoji_proposed` on each holds the pictures, ready to move into `emoji`. The
recommendation is words: she has lived on the mainland, and the islanders around her answer in pictures. **The user
chose "Words, as a visitor" (2026-12-04)**: her lines stay words, and `emoji_proposed` is kept as the draft not taken.

Built: FOUR ISLAND **40 lines in pictures** across 5 files (the town 9, the tutor's house 1 and his 4 in the
centre's file, the centre's 3 islanders, the mart 2, the DAY-CARE 21); **21 kept in words** (8 PHLEGMATIC's, asked;
7 visitors'; 6 mechanics and narration). The widest built line is 150px. `speech4.json` carries the decisions.

## Batch 5: FIVE ISLAND -- DRAFT, built 2026-12-04

*Drafted and built by the game lane on 2026-12-04 (the session's second loop), by the precedents the user set on
2026-11-30 and 2026-12-01. No new glyph: the 76 suffice. Nothing new was asked.*

### Decided by precedent

1. **Visitors keep their words** (35 lines): TEAM CORPUS in the MEADOW (three grunts) and in the WAREHOUSE (three
   grunts and two admins), GIDEON at the PRIVATE KEY, TY and SCORN. They are 9.40's own list (HOLT, the ROCKETs,
   GIOVANNI, TY) and batch 4's CORPUS grunt. The WAREHOUSE is the island's one place where nobody speaks in pictures.
2. **The three no-room lines stay words**: the EGG man's party full, the mourner's "I'll hold it for you", the butler's
   full POOL. Each carries its drafted pictures as the alternative.
3. **Narration stays words**: the sign, both passwords at the door, the receipts, the cairn, the LEMONADE offer, the
   pen and the report on the PORT monitor, ERMINE's ¥1000 and the hotel paper.
4. **Names stay letters**: TECTONIX, VERA, GILLIAN, SELPHY, SEBASTIAN; the species the game fills in
   (`{STR_VAR_1}`, `{STR_VAR_2}`) are kept, because SELPHY's and ERMINE's quests need them. The butler's `Butler:` tag
   is kept as the words had it (the tool keeps only capital tags, so his is written `NAME:Butler:`).
5. **JACKI** says she is visiting a friend's retreat, but no line says she is from the mainland, so she speaks in
   pictures.

Built: FIVE ISLAND **88 lines in pictures** across 12 files (the town 2, the two houses 2, the LOST CAVE 9, the
Center 2, the WATER LABYRINTH 8, the MEMORIAL PILLAR 16, RESORT GORGEOUS 27, SELPHY's house 11, and 11 rematch intros
in `data/text/trainers.inc`); **35 visitors' and 3 no-room lines in words**. The widest line is 104px. `speech5.json`
carries every line, its decision and its notes.

### New conventions

`HAND EYE` is drawing or painting (beside batch 2's HAND BOOK, writing). The MEADOW is `ISLAND SUN`, and the WAREHOUSE,
as the islanders see it, `HOME BIG QUESTION`. A ruin is `HOME BREAK`; a lady `PERSON GEM`; a friend `TOGETHER PERSON`;
a pool `WATER HOME` and a sun-room `SUN HOME`; a BREEDER `DAEMON EGG`; the BIRD BROTHERS' beak, wings and down
`BIRD MOUTH`, `BIRD ARROW_UP`, `BIRD SLEEP` (to fly is `BIRD ARROW_RIGHT`); buried `ROCK ROCK ROCK _ SLEEP`.

### Kept by the pictures

- **The LOST CAVE's two hints**: LAWSON's boulders are counted (`ROCK ROCK ROCK _ MANY?`), and LAURA's right tunnel
  goes on while the wrong one brings you round again.
- **FOUR ISLAND by flying** is four ISLAND, ONE ISLAND's counting.

### See these first

1. **The islander who drew the island** (House 1): `TIME_PAST _ ME HAND EYE _ ISLAND / HOME HOME HOME _ ROCK ROCK ROCK |
   PEOPLE _ EYE NO | ME HAND EYE / … _ ARROW_UP EYE | MOUTH MOUTH MOUTH _ AGAIN AGAIN / MOUTH _ ME`. The three words
   are three mouths, said again; the voice is ME.
2. **ERMINE's sea**: `ME GEM ARROW_RIGHT / PEOPLE HAND EYE _ SEA | SEA _ SEA _ SEA / ME MOUTH _ NO! NO!`. His BLUE
   cannot be drawn: a glyph has one ink, so the sea is only ever painted as the sea.
3. **SELPHY's thanks**: the resemblance is a mirror, `{STR_VAR_1} _ YOU / YOU _ {STR_VAR_1}`.

## Batch 6: SIX ISLAND -- DRAFT, built 2026-12-04

*Drafted and built by the game lane on 2026-12-04, by the user's precedents. No new glyph. One question went to the user.*

### Decided by precedent

1. **Visitors keep their words** (6 lines): AL in the Center, the CORPUS grunt on OUTCAST ISLAND, GIDEON at the PRIVATE KEY.
2. **The DRIVE girl's full POOL stays words.** Signs, the ruin door's dots and prompts, the WANTED notice, the blank chart and
   the PRIVATE KEY's receipt are narration.
3. **Names, types, moves and numbers the game fills in stay as printed**: MELANCHOLIC, MIA, YIELD, SWARM, DRIVE, and the
   DRIVE girl's measurements (`{STR_VAR_2}`, `{STR_VAR_3}`; port_t657.py now measures `{STR_VAR_3}` as twelve W). The word
   inches is gone. The neighbour's 67.0 inches cannot be drawn (no digits): what is left is the exactness and who measured it.
4. **The hints are kept**: HECTOR's drawn door, LAYTON's places where the grass will not grow, the trade-with-an-item tip
   (`DAEMON HAND GIFT / LINK _ BIG`).
5. **JONAH's pun** ("appeal": an orange peel, a ringing bell) cannot be drawn; it becomes a word turned over, FOOD? MUSIC?

### Asked (T-657, 2026-12-04) -- answered: words, as a visitor

**The doctrine's scientist** on GREEN PATH (bible 4.33) came to SIX ISLAND for somewhere with nobody to check him. His 8
steps stay in words *(the user, 2026-12-04: "Words, as a visitor")*; `emoji_proposed` keeps the pictures that were offered. *Recommended: words, as a visitor* -- he
is allowed to say the whole doctrine at length (4.33), and pictures would turn his overshoot into the island's own voice.

Built: SIX ISLAND **130 lines in pictures** across 12 files (the town 2, the house 1, the mart 2, the Center 2, GREEN PATH 3,
OUTCAST ISLAND 17, RUIN VALLEY 17, THE SAME BUSH 36, WATER PATH 23, its two houses 9, and 18 rematch intros in
`data/text/trainers.inc`); **14 in words** (6 visitors', 8 the doctrine's, asked) and 1 no-room line. The widest is 91px.

New conventions: no luck is `STAR NO`; townies `MANY HOME PEOPLE`; a flashy hat `CLOTHES STAR`; a little brother
`CHILD FAMILY`; evolving by trade `DAEMON LINK DAEMON _ BIG`; SIX ISLE PORT six ISLAND and a BOAT; JOANA's refrain
"Am I the only girl like that?" is `ME … PEOPLE NO?`, the same page each time.

## Batch 7: SEVEN ISLAND -- DRAFT, built 2026-12-04

*Drafted and built by the game lane on 2026-12-04, by the user's precedents. No new glyph. One question went to the user.
The last island: every island's people now speak in pictures.*

### Decided by precedent

1. **Mechanics stay words**: the host's save prompt before the hidden room's battle, the TIME ATTACK rules (no EXP. Points
   or money) and the time the game fills in. The dance's receipt ("{PLAYER} danced the UPTIME Dance!"), the far rumble at
   the TANOBY KEY and the draw in the hidden room are narration; the signs are signs.
2. **The tutor speaks in pictures** (FOUR ISLAND's BLOCK WRITE tutor): SPIN UP stays a name, and the party menu and YES/NO
   stay words.
3. **Names, moves and what the game fills in stay as printed**: THE MARGINS, SPIN UP, SPIKE, CHOLERIC, NYA, LEX, EVE, JON,
   CLIFFORD, UPTIME, and the visiting USER's name in the hidden room (`{STR_VAR_1}`).
4. **The rules are carried by the pictures**: three daemons a side, because the room below is not strong
   (`DAEMON DAEMON DAEMON / FIGHT / DAEMON DAEMON DAEMON _ YES?`); the two pairs' two-daemon rule, as ONE ISLAND's twins.
5. **The hints are kept**: the Center's connections (`ISLAND _ LINK LINK`), RODETTE's sleeping daemons, BENJAMIN's other
   ruins with other sleepers.
6. **UPTIME's hum** is pictures with its tag (`UPTIME: MUSIC! MUSIC!`), as the GARDEN's animals speak.

### Asked (T-657, 2026-12-04) -- answered: words, as a place built from the mainland

**USER TOWER's people** (the receptionist, the OWNER on the roof, two challengers in the lobby; 18 lines). The island's own
sign calls it "a tower somebody built later", where USERS gather from all over. They stay in words *(the user, 2026-12-04: "Words")*;
`emoji_proposed` keeps the pictures that were offered. *Recommended: words, as a place built from the mainland.* DARIO and RODETTE, the
trainers outside its door, are islanders and speak in pictures.

Built: SEVEN ISLAND **110 lines in pictures** across 10 files (the town 6, the house 8, the mart 3, the Center 3, LONG DROP 27,
its way in 20, its house 5, TANOBY RUINS 12, outside the tower 6, and 20 rematch intros in `data/text/trainers.inc`); **22 in
words** (18 the tower's, asked; 3 mechanics; 1 narration). The widest is 116px.

New conventions: THE MARGINS a name; USER TOWER `HOME ARROW_UP ARROW_UP`; a POKé BOX `DAEMON HOME`; a mystic daemon
`DAEMON STAR`; the stone chamber `ROCK HOME`; dancing `MUSIC WALK`; a fan club `HEART PEOPLE`; shoes `CLOTHES ARROW_DOWN`;
bravo `HAND HAND`; an argument with oneself `ME MOUTH FIGHT ME`; ten ferries ten BOAT; SEVEN ISLAND seven ISLAND.

### See these first

1. **Why THE MARGINS** (the old woman in the town): `THE MARGINS | ISLAND ISLAND _ BREAK … | … CHILD CHILD _ MIND YES |
   NO NO … | MANY HOME _ HAND BOOK / BOOK BOOK _ BOOK NO | ISLAND ISLAND ISLAND / ISLAND _ BOOK NO`. The mainland wrote
   until it ran out of paper, and there were still islands.
2. **CHOLERIC's worst argument** (the black belt in LONG DROP, a Fame Checker fact): `ME MOUTH FIGHT ME / WIN … FROWN FROWN`.
3. **DARIO's future**: `YOU TIME_FUTURE / PEOPLE PEOPLE PEOPLE | YOU _ PEOPLE / LINK STAR …`, linked to each other by a
   strange power.

## T-657 done, 2026-12-04

Every island's people speak in pictures: ONE to SEVEN ISLAND and the GARDEN OF ECHOES, 584 lines in all, every line
DRAFT. Kept in words by the user's answers: the mainland's visitors (HOLT, the ROCKETs and CORPUS, GIOVANNI and SCORN, TY,
AL, GIDEON, the bikers, PHLEGMATIC, the doctrine's scientist), USER TOWER's people, and the mechanics and narration.

## The S.S. ANNE, 2026-12-04 -- DRAFT

Bible 9.40: *the S.S. ANNE is where it is spoken of -- ports that seem to speak other languages and agree without
knowing it, language itself the living thing -- and nobody there says why.* Five lines that were vanilla filler now carry
it (engine f55205a61), none of them a story line: the 2F sailor (every port speaks its own way; one talks and talks, one
draws you a picture and waits; all of them told him the same thing and not one knows it), the mother in 1F room 2 (by the
third port her children stopped needing a word for hello), the passenger in 1F room 3 (one story told start to finish,
then drawn all at once: the same story), the deck hand (a word is a passenger, never quite the same as it got on), and
the sailor on the deck (every port a different tongue, and everyone laughs at the same moment). Nobody says islands,
pictures, sides or why (craft rule 1). Every word DRAFT; the widest line 199px.

## PARALLAX, 2026-12-05

The user picked, by multiple choice and the recommendation, **a new check** over renaming the picture printer, the
conjugate light or the mended book. `Parallax_Held()` (engineGba `src/field_message_box.c`) is true once the player
holds both ways of speaking: the field message box sets `FLAG_HEARD_WORDS` the first time it shows words alone and
`FLAG_HEARD_PICTURES` the first time it shows an island picture (`DAEMONS_FLAGS_START + 0x330`, `+ 0x331`). The string
is walked code by code, so a control code's argument is never read as a picture, and a quest log replay sets nothing.
**Nothing reads it yet and nothing is shown**: a later understanding or reward may (craft rule 1). With it, T-657 is
built.
