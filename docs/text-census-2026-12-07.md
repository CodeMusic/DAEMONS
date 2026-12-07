# How much of FireRed's text is still FireRed's

*Written by `python3 tools/textcensus.py --write` (T-706), at engine `d315748f1`, beside pret's `c75f35230`. Never edited by hand.*

**same**: every byte pret's. **touched**: pret's sentence with our words in it. **ours**: rewritten, or new. *changed* is the share of the words a player can read that are not in a **same** block. 201 blocks nothing refers to are left out. Some of pret's lines were kept on purpose; this only counts.

| place | blocks | same | touched | ours | words | pret's words | changed |
|---|---|---|---|---|---|---|---|
| EVERYWHERE | 4951 | 1541 | 1072 | 2338 | 57822 | 11925 | 79% |
| (shared: help_system) | 368 | 127 | 138 | 103 | 5944 | 1090 | 82% |
| VERDIGRIS CITY | 206 | 87 | 70 | 49 | 2480 | 666 | 73% |
| DOLDRUM CITY | 115 | 39 | 35 | 41 | 1973 | 537 | 73% |
| ARDOR CITY | 98 | 37 | 30 | 31 | 1479 | 416 | 72% |
| (shared: cable_club) | 74 | 41 | 33 | 0 | 1280 | 410 | 68% |
| FOUR ISLAND | 52 | 21 | 8 | 23 | 782 | 409 | 48% |
| S.S. ANNE | 117 | 49 | 35 | 33 | 1435 | 382 | 73% |
| ROUTE 12 | 68 | 35 | 29 | 4 | 775 | 342 | 56% |
| ROUTE 16 | 54 | 36 | 14 | 4 | 542 | 283 | 48% |
| ROUTE 15 | 58 | 31 | 23 | 4 | 625 | 273 | 56% |
| BRAZEN CITY | 156 | 33 | 42 | 81 | 2029 | 265 | 87% |
| THREE ISLAND | 48 | 19 | 3 | 26 | 458 | 260 | 43% |
| ROUTE 19 | 51 | 34 | 16 | 1 | 480 | 248 | 48% |
| ROUTE 21 | 46 | 32 | 6 | 8 | 449 | 243 | 46% |
| ROUTE 8 | 59 | 35 | 21 | 3 | 496 | 240 | 52% |
| FOUNDRY CO. | 159 | 37 | 50 | 72 | 1423 | 233 | 84% |
| ROUTE 11 | 50 | 33 | 12 | 5 | 540 | 222 | 59% |
| MT. SMOULDER | 27 | 21 | 6 | 0 | 319 | 220 | 31% |
| ROUTE 14 | 51 | 31 | 19 | 1 | 441 | 209 | 53% |
| (shared: mystery_event_club) | 13 | 13 | 0 | 0 | 191 | 191 | 0% |
| ROUTE 24 | 30 | 25 | 3 | 2 | 275 | 181 | 34% |
| UMBRAL ASCENT | 45 | 29 | 11 | 5 | 353 | 171 | 52% |
| LURID CITY | 109 | 22 | 38 | 49 | 1506 | 170 | 89% |
| USER TOWER | 30 | 12 | 9 | 9 | 382 | 169 | 56% |
| THE BLACKOUT | 46 | 28 | 15 | 3 | 319 | 167 | 48% |
| (shared: flavor_text) | 29 | 19 | 5 | 5 | 246 | 166 | 33% |
| ROUTE 17 | 46 | 30 | 10 | 6 | 304 | 161 | 47% |
| DAEMON TOWER | 66 | 40 | 11 | 15 | 487 | 156 | 68% |
| ROUTE 6 | 29 | 23 | 6 | 0 | 245 | 153 | 38% |
| QUICKSILVER IS. | 79 | 20 | 26 | 33 | 1378 | 152 | 89% |
| DAEMON MANSION | 30 | 23 | 1 | 6 | 296 | 149 | 50% |
| DEADSTACK | 44 | 20 | 7 | 17 | 324 | 146 | 55% |
| TWO ISLAND | 45 | 10 | 3 | 32 | 448 | 142 | 68% |
| (shared: new_game_intro) | 73 | 52 | 4 | 17 | 385 | 135 | 65% |
| CORPUS HIDEOUT | 37 | 25 | 6 | 6 | 259 | 132 | 49% |
| ROUTE 20 | 43 | 22 | 13 | 8 | 317 | 128 | 60% |
| ROUTE 25 | 54 | 19 | 18 | 17 | 648 | 127 | 80% |
| ROUTE 9 | 37 | 22 | 10 | 5 | 262 | 125 | 52% |
| ROUTE 3 | 34 | 18 | 11 | 5 | 276 | 120 | 57% |
| (shared: fame_checker) | 334 | 74 | 25 | 235 | 3651 | 104 | 97% |
| (shared: ingame_trade) | 15 | 14 | 1 | 0 | 115 | 103 | 10% |
| ROUTE 4 | 27 | 7 | 14 | 6 | 418 | 102 | 76% |
| (shared: mystery_event_msg) | 16 | 6 | 10 | 0 | 429 | 101 | 76% |
| ROUTE 13 | 43 | 18 | 24 | 1 | 340 | 98 | 71% |
| ROUTE 5 | 20 | 11 | 9 | 0 | 213 | 97 | 54% |
| ONE ISLAND | 76 | 5 | 23 | 48 | 784 | 95 | 88% |
| ROUTE 10 | 34 | 14 | 12 | 8 | 369 | 95 | 74% |
| FIVE ISLE MEADOW | 13 | 10 | 2 | 1 | 140 | 88 | 37% |
| HALFTONE TOWN | 49 | 9 | 14 | 26 | 644 | 88 | 86% |
| (shared: event_scripts) | 28 | 14 | 7 | 7 | 249 | 81 | 67% |
| (shared: poke_mart) | 6 | 6 | 0 | 0 | 79 | 79 | 0% |
| ROUTE 18 | 19 | 12 | 5 | 2 | 148 | 79 | 47% |
| SOMEONE'S STONE | 24 | 5 | 0 | 19 | 167 | 75 | 55% |
| SCORN SOLUTIONS | 23 | 8 | 9 | 6 | 399 | 71 | 82% |
| (shared: day_care) | 28 | 6 | 1 | 21 | 136 | 44 | 68% |
| (shared: obtain_item) | 13 | 8 | 5 | 0 | 75 | 42 | 44% |
| (shared: route23) | 5 | 3 | 2 | 0 | 78 | 38 | 51% |
| CALLOW CITY | 171 | 4 | 3 | 164 | 2834 | 36 | 99% |
| CORPUS WAREHOUSE | 32 | 6 | 8 | 18 | 588 | 36 | 94% |
| (shared: save) | 5 | 4 | 1 | 0 | 70 | 29 | 59% |
| WHAT REMAINS | 26 | 4 | 0 | 22 | 100 | 29 | 71% |
| STILLFALL CAVE | 10 | 3 | 4 | 3 | 219 | 28 | 87% |
| BLANCHE TOWN | 184 | 7 | 6 | 171 | 2818 | 26 | 99% |
| SEVEN ISLAND | 25 | 3 | 0 | 22 | 192 | 26 | 86% |
| ROUTE 7 | 5 | 3 | 2 | 0 | 74 | 25 | 66% |
| TANGLEWATER | 11 | 2 | 0 | 9 | 73 | 25 | 66% |
| (shared: field_moves) | 19 | 3 | 16 | 0 | 197 | 19 | 90% |
| (shared: white_out) | 7 | 1 | 6 | 0 | 168 | 19 | 89% |
| GLAUCOUS ISLES | 6 | 2 | 2 | 2 | 81 | 17 | 79% |
| LONG WADE | 44 | 1 | 1 | 42 | 197 | 17 | 91% |
| (shared: trainers) | 3 | 1 | 2 | 0 | 44 | 15 | 66% |
| THE WALLED GARDEN | 31 | 2 | 6 | 23 | 388 | 15 | 96% |
| (shared: test) | 3 | 3 | 0 | 0 | 14 | 14 | 0% |
| (shared: aide) | 3 | 1 | 2 | 0 | 46 | 11 | 76% |
| UNDERGROUND PATH | 3 | 1 | 0 | 2 | 28 | 11 | 61% |
| (shared: itemfinder) | 1 | 1 | 0 | 0 | 10 | 10 | 0% |
| (shared: pokedude) | 20 | 1 | 2 | 17 | 334 | 10 | 97% |
| SLATE CITY | 68 | 1 | 3 | 64 | 1006 | 8 | 99% |
| THREE ISLE PORT | 5 | 1 | 1 | 3 | 45 | 8 | 82% |
| (shared: seagallop) | 1 | 1 | 0 | 0 | 7 | 7 | 0% |
| TANOBY KEY | 1 | 1 | 0 | 0 | 7 | 7 | 0% |
| (shared: pc_transfer) | 6 | 1 | 5 | 0 | 70 | 4 | 94% |
| RESORT SUBLIME | 48 | 1 | 1 | 46 | 219 | 2 | 99% |
| DOLDRUM CAVE | 11 | 1 | 0 | 10 | 106 | 1 | 99% |
| NOBODY'S ISLE | 25 | 1 | 2 | 22 | 119 | 1 | 99% |
| (shared: clerk_opus) | 1 | 0 | 0 | 1 | 47 | 0 | 100% |
| (shared: companion) | 2 | 0 | 0 | 2 | 76 | 0 | 100% |
| (shared: daemons_al) | 1 | 0 | 0 | 1 | 19 | 0 | 100% |
| (shared: daemons_house) | 3 | 0 | 0 | 3 | 91 | 0 | 100% |
| (shared: follower) | 36 | 0 | 0 | 36 | 285 | 0 | 100% |
| (shared: garden_of_echoes) | 11 | 0 | 0 | 11 | 39 | 0 | 100% |
| (shared: notebook) | 12 | 0 | 0 | 12 | 112 | 0 | 100% |
| (shared: pc) | 6 | 0 | 5 | 1 | 23 | 0 | 100% |
| (shared: pkmn_center_nurse) | 7 | 0 | 0 | 7 | 76 | 0 | 100% |
| (shared: plants) | 3 | 0 | 0 | 3 | 40 | 0 | 100% |
| (shared: play) | 10 | 0 | 0 | 10 | 69 | 0 | 100% |
| (shared: pokedex_rating) | 24 | 0 | 1 | 23 | 288 | 0 | 100% |
| (shared: repel) | 1 | 0 | 1 | 0 | 4 | 0 | 100% |
| (shared: safari_zone) | 4 | 0 | 1 | 3 | 42 | 0 | 100% |
| (shared: school) | 20 | 0 | 0 | 20 | 186 | 0 | 100% |
| (shared: stream) | 4 | 0 | 0 | 4 | 44 | 0 | 100% |
| (shared: surf) | 3 | 0 | 2 | 1 | 26 | 0 | 100% |
| (shared: tower_stones) | 6 | 0 | 0 | 6 | 58 | 0 | 100% |
| DAEMON LEAGUE | 27 | 0 | 2 | 25 | 856 | 0 | 100% |
| DENSE WOOD | 8 | 0 | 1 | 7 | 80 | 0 | 100% |
| ERRATA | 30 | 0 | 3 | 27 | 696 | 0 | 100% |
| FINDERS BEACH | 6 | 0 | 0 | 6 | 26 | 0 | 100% |
| FIVE ISLAND | 7 | 0 | 0 | 7 | 57 | 0 | 100% |
| KETTLE SPRING | 8 | 0 | 1 | 7 | 55 | 0 | 100% |
| LONG DROP | 42 | 0 | 1 | 41 | 171 | 0 | 100% |
| LONGCROSS | 32 | 0 | 2 | 30 | 108 | 0 | 100% |
| ROUTE 1 | 5 | 0 | 2 | 3 | 68 | 0 | 100% |
| ROUTE 2 | 15 | 0 | 9 | 6 | 241 | 0 | 100% |
| ROUTE 22 | 7 | 0 | 1 | 6 | 77 | 0 | 100% |
| ROUTE 23 | 1 | 0 | 0 | 1 | 10 | 0 | 100% |
| SIX ISLAND | 9 | 0 | 0 | 9 | 132 | 0 | 100% |
| SLOW WALK | 14 | 0 | 0 | 14 | 292 | 0 | 100% |
| SMOKE ROAD | 56 | 0 | 0 | 56 | 162 | 0 | 100% |
| TANOBY RUINS | 16 | 0 | 0 | 16 | 56 | 0 | 100% |
| TAPPOINT'S CAVE | 2 | 0 | 1 | 1 | 37 | 0 | 100% |
| THE ANNEX | 8 | 0 | 0 | 8 | 94 | 0 | 100% |
| THE DOTS | 3 | 0 | 1 | 2 | 106 | 0 | 100% |
| THE NEXUS | 56 | 0 | 0 | 56 | 759 | 0 | 100% |
| THE OVERLOOK | 9 | 0 | 0 | 9 | 55 | 0 | 100% |
| THE SAME BUSH | 36 | 0 | 0 | 36 | 119 | 0 | 100% |
| THE UNDERTONE | 25 | 0 | 1 | 24 | 283 | 0 | 100% |
| THE WAY IN | 27 | 0 | 0 | 27 | 123 | 0 | 100% |
| THE WRONG WAY | 9 | 0 | 0 | 9 | 43 | 0 | 100% |
| THREE ISLE PATH | 4 | 0 | 1 | 3 | 38 | 0 | 100% |
| UMBRA PLATEAU | 12 | 0 | 3 | 9 | 214 | 0 | 100% |
