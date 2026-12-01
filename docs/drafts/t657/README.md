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
