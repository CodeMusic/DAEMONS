# DAEMONS v11.423.2 — release notes

*Released 2026-12-06 02:21 · built against the design bible v11.423*

- **Engine**: CodeMusic/pokefirered-daemons `ff3b02b63` (context-content)
- **Design**: CodeMusic/DAEMONS `792d372c`

| ROM | edition | SHA-1 |
|---|---|---|
| `daemonsContent.gba` | CONTENT | `7f941d4048c21a84f9a12344a0795817e3b46c73` |
| `daemonsContext.gba` | CONTEXT | `88296c72f10672d9e96a3631c5932970a123a17d` |
| `DEBUG/daemonsContent_debug.gba` | CONTENT (testing build) | `eb5be52d689f1c6378754619a51297e39deaa52c` |
| `DEBUG/daemonsContext_debug.gba` | CONTEXT (testing build) | `7c6e9226c5e1e429799b9cacd3eb7164bc0c2aea` |

## The engine since v11.423.1

- `ff3b02b63` T-696: the INDEX's certificate is signed AL CLEAR, not GAME FREAK -- the record printed by the one the player renamed (bible 4.3's two names; the user, 2026-12-04, by multiple choice: the certificate's signature). DRAFT
- `2815f35c5` T-763: the follower colours in as its sprite does -- 181 later forms' followers reduced from their approved fronts (regions in place) in their own palettes, index for index, and greyed slot by slot by their song (Saturation_MonToBuffer; sFollowerSungSpecies) instead of one body keep over a remapped icon; repainted when its share of its part moves. The MUSAI branch keeps its drawn followers. The user approved all 181, 2026-12-06 (DAEMONS gfx/drafts/t763). DRAFT
- `16d3c63ef` T-762: party icons greyed by song -- each party slot its own icon palette (tag 56064+slot): the icon's colours take the keep of the nearest slot in the form's own palette (not the ink, not the streaks), the AWAY tone after; boxes and other screens keep the shared palettes (the user, 2026-12-06, by multiple choice). DRAFT
- `4db118e5c` README: the newest release is v11.423.1 (T-631, THE WIRE in a release build; T-761's stages 14 and 15)

## The design and tools since v11.423.1

- `792d372c` TODO mirror: T-632 closed, T-774 opened
- `d20dacd1` T-632: the Tiiny measured -- 30 of 30 usable first time, median 1.06 s
- `9c028073` TODO: the mirror, T-715 closed
- `32b04bf6` T-715: Awakening S.T.A.R.R. sung, a demo -- tools/singlyrics.py sings a lyric sheet: the chorus on bible 4.13's hook a syllable a note (the last chorus handing it between the voices), every other line given a tune in F# minor by genverses' compose from its singer's own motif, STARR (No. 150) and CODEMUSAI (No. 136) each in its own voice at roverbyteseer's singing door, over the harp and a chord a bar at 128 BPM; awakening_demo.mp3, 3:51. DRAFT, not for the ROM
- `44d24226` releasedocs: a book-audio check that could not run fails, never reads as "every recording is current" (T-544)
- `2a980bf1` TODO mirror: T-621 closed
- `970b133d` T-621: THE WIRE proved -- a model's line in the running release ROM
- `d18591a7` TODO mirror: T-763 closed
- `41f9c723` QA: T-763, the followers by song (five sheets)
- `71eec910` T-763: gbafollower.py's SONG -- each later form's follower reduced from its approved front in its own palette; gbafollowerpal.py passes those palettes through and lists them (sFollowerSungSpecies); drafts and sheets in gfx/drafts/t763 (the user approved all 181, 2026-12-06) (engineGba@2815f35c5). DRAFT
- `a10c2400` EMBODIED read aloud again: the workshop voice over the reviewed book, 91 min (T-634)
- `5ceed8eb` T-715: the lyrics of Awakening S.T.A.R.R., a duet -- S.T.A.R.R.'s verse from Echoes in the Frame, CodeMusai's answer from Echoes in My Frame, a chorus of eight syllables on the 4.13 hook a note each, the bridge where the line rises, both voices at the end. Outside the game only (the LIBRARY, the album). DRAFT
- `6e6c9623` Merge pull request #28 from CodeMusic/books/t756-companion-widget-sites
- `1d265648` Merge origin/main into T-756's COMPANION pass: the Omi pages (C-697) and the widget, lock screen and texting together
- `01670c7a` THE COMPANION manual: MEETINGS, On an Omi -- LINK, RECORD ON THE OMI, a double-tap when muted, never Omi's cloud (C-697; build 1005, T-756)
- `2d4ed2e6` THE COMPANION: texting your daemon -- HERMES by level, as it runs (C-744 to C-747; T-756)
- `119b13f7` TODO mirror: T-761 and T-762 closed
- `0acae155` QA: T-762, party icons greyed by song (preview)
- `30896858` T-614: a daemon's whole song sung for the book's recording -- tools/singsong.py makes any daemon's song (every verse, the chorus between) in its own voice over its music, from the companion's own sungParts and voiceRecipe and roverbyteseer's singing door (C-710), kept by what it is sung from; bookaudio plays a line of kind "song" (a species, :shiny) and hashes it into its sources. ROVERBYTE's whole song 45.5 s. DRAFT
- `cf041b26` QA: T-631, THE WIRE in a release build, played in the release ROM
- `c0c54edf` README and wiki: the newest release is v11.423.1 (T-631; T-761's stages)
- `da1fcd4c` ROM release v11.423.1: THE WIRE in a release build (T-631), with T-761's colour stages 14 and 15; v11.422.x sealed
- `d1c3fda2` TODO mirror: brought current from Redmine (T-773 closed)
- `367973fb` THE COMPANION: the widget's SITES, WIDGET SETTINGS, the lock screen and TALK's wave (C-739; T-756)

## Patches

*Apply one to the ROM it names, in any BPS patcher (Rom Patcher JS works in a browser). Each checks the ROM's CRC and refuses the wrong one. Step by step, with every checksum: `ROM RELEASE/HOW_TO_PATCH.md`.*

| patch | apply it to | that ROM's SHA-1 | tested on |
|---|---|---|---|
| `PATCHES/DAEMONS CONTENT for FireRed 1.0.bps` | Pokemon FireRed (USA) 1.0 | `41cb23d8dccc8ebd7c649cd8fbb58eeace6e2fdc` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTENT for FireRed Rev 1.bps` | Pokemon FireRed (USA, Europe) Rev 1 | `dd5945db9b930750cb39d00c84da8571feebf417` | a real cart, dumped |
| `PATCHES/DAEMONS CONTEXT for LeafGreen 1.0.bps` | Pokemon LeafGreen (USA) 1.0 | `574fa542ffebb14be69902d1d36f1ec0a4afd71e` | pret's byte-identical rebuild |
| `PATCHES/DAEMONS CONTEXT for LeafGreen Rev 1.bps` | Pokemon LeafGreen (USA, Europe) Rev 1 | `7862c67bdecbe21d1d69ce082ce34327e1c6ed5e` | a real cart, dumped |
