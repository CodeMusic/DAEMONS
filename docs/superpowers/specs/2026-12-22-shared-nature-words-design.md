# ONE SET OF WORDS: a daemon's personality, said the same way everywhere

*Approved by the user, 2026-12-22 ("Build both together": the words, and section 4's numbers), and built the same day as
draft pull requests in daemons-companion, daemons-eudaimonia and the-tiiny-daemons. Section 1 is how it stood before. The
phrases are DRAFT. It is part of ONE MIND (T-831,
`2026-12-09-one-mind-design.md`). "[call]" is a choice made here that the user can overturn. Tickets are to be filed by the app lane: this session was off the tailnet.*

**What it is for.** The five word pairs the user chose for the hire card (2026-12-22, daemons-eudaimonia PR 120) should be
the words every platform uses, so that a daemon called WARM in one place is not described some other way in the next.

## 1. What is there today

Personality is five numbers, -10 to 10. Four tables turn them into words, each written separately:

| | hire card and CALLOW teacher card | the hub, ON THE CLOCK | the Tiiny, to its model | the Tiiny, Settings > Mind |
|---|---|---|---|---|
| where | eudaimonia `src/faculty.ts` | companion `psyche/mask.ts` | tiiny `app/src/mind/words.ts` | tiiny `MindSettings.tsx` |
| read by | a person | a model | a model | a person |
| O high | CURIOUS | reaches for new ideas | curious and imaginative | curious |
| O low | CONVENTIONAL | sticks to what is known | conventional, keeping to what it knows | keeps to what it knows |
| C high | CAREFUL | careful, exact and dependable | careful and dependable | careful |
| C low | IMPULSIVE | loose and spontaneous | loose and impulsive | impulsive |
| E high | OUTGOING | outgoing and **warm** in company | outgoing and talkative | outgoing |
| E low | QUIET | quiet and brief | quiet and inward | quiet, inward |
| A high | WARM | generous and considerate | warm and trusting | warm, trusting |
| A low | BLUNT | blunt and direct | blunt and critical | blunt |
| N high | WORRIED | anxious and quick to worry | easily upset and prone to worry | easily upset |
| N low | STEADY | steady and unruffled | steady | steady |
| says a trait from | 3 | 3 | 4 | always (sliders) |

Three things follow from it:

1. **One word means two traits.** The hub says "warm" for an *outgoing* daemon; the card says WARM for an *agreeable* one.
   Twelve species are outgoing and blunt at once (SCRAPER, SENTRY, PHOENIX).
2. **The cut-off differs.** A trait at exactly 3 is named on the card and left out on the Tiiny. 237 of the 399 species
   have at least one.
3. **The Tiiny's numbers differ too, and shared words cannot fix that.** Its personalities are still the placeholder worked
   out from types alone (`tools/copy_daemons.py`, `TYPE_TRAITS`, marked "T-821's export replaces it"). The hub, the site and
   the game use the reviewed table, `docs/ocean.csv`. **No species has the same five numbers in both.** Given identical
   words and an identical cut-off, only 46 of the 399 would be described the same way, and 11 would get opposite words for
   some trait.

| | the house's numbers | the Tiiny's numbers |
|---|---|---|
| PERIHELION | curious, impulsive, outgoing, worried | outgoing, worried |
| SCRAPER | impulsive, outgoing, blunt, worried | outgoing, worried |
| PERMAFROST | conventional, quiet | conventional |

## 2. The words

Each end of a trait has a **word**, which a person reads, and a **phrase**, which a model is handed. The words are the
user's. The phrases are the Tiiny's, which those words came from, changed only so that each opens with its word [call].

| trait | word, high | phrase, high | word, low | phrase, low |
|---|---|---|---|---|
| O | curious | curious and imaginative | conventional | conventional, keeping to what it knows |
| C | careful | careful and dependable | impulsive | impulsive and loose |
| E | outgoing | outgoing and talkative | quiet | quiet and inward |
| A | warm | warm and trusting | blunt | blunt and critical |
| N | worried | prone to worry and easily upset | steady | steady |

- **"Prone to worry" is the one exception.** A model told a daemon is "very worried" would write it as worried now, which is
  a mood. The phrase keeps it a habit.
- **When a trait is said:** from 3 either way. This is what the approved hire card does. From 7 it is "very" to a model, as
  both the hub and the Tiiny already have it. The Tiiny's "rather", below 7, stays its own.
- A value is compared as it is, not rounded first, so THE MASK's halves (2.5) stay silent as they are now.

## 3. Where they live

**One file, `daemons-companion/server/data/nature_words.json`**: the table above and the two cut-offs. A small reader beside
the mind core, `server/src/psyche/mind/words.ts`, returns the traits that stand out, each with its word, phrase, value and
whether it is "very". It is pure, so it runs on the phone.

| Platform | How it gets them | What changes for a reader |
|---|---|---|
| The hub | `mask.ts` calls the reader; its own table goes | work posts are written from the new phrases |
| The site | reads the file from the companion checkout at start, as it already reads `index_cards.json`; keeps its pips and capitals | nothing: same words |
| CALLOW SCHOOL's app | the site sends it the words already | nothing |
| The Tiiny | `copy_daemons.py` copies both files, as it copies the core; both its tables go | slider ends and what its model is told |
| The game | nothing: it shows no personality words. If it ever does, `mind_port.py` can write them from the same file | nothing |
| COMMS, DAEBOOK, the body | nothing: they show no personality words today | nothing |

**If the site cannot read the file**, it says so in its log at start, and the card's NATURE line reads "not known". It must
not fall back to a second copy of the words, nor to "even, without a strong lean", which would be untrue.

**Approaches considered.**

| | For | Against |
|---|---|---|
| **A. One data file beside the core** (recommended) | every platform can read JSON; uses the two routes that exist | the Tiiny is as current as its last copy, like the core itself |
| B. The hub sends the words with each mind | nothing to copy | the Tiiny works with no hub, and would have no words |
| C. Keep the tables and add a check that they agree | smallest change | the check needs all the repositories side by side, and four places to edit remain |

## 4. The Tiiny's numbers

**Decided by the user, 2026-12-22: move the Tiiny to the house's numbers in the same build.** `copy_daemons.py` takes each species' `nature`
from the companion's `species.json`, and `TYPE_TRAITS` goes. Without this the words match and the daemons still do not.

It is visible: on the Tiiny, every daemon's resting personality shifts, some of them a lot. The app already handles a changed
nature (`app/src/mind/minds.ts`, `brought`): the daemon moves to the new numbers, and what a person set by hand, what life
has changed in it and its thoughts are kept. Its moods ease to the new resting point.

No number in `docs/ocean.csv` changes.

## 5. Left alone

- **Lines that describe behaviour, not personality:** how it teaches (`characterOf`), how it talks (the dialect's cadence),
  how it dreams (`TRAIT_DREAM`), why it voted (THE COMMONS). They say what a trait *does*, and they keep their own cut-off
  of 4 or their own sums.
- **THE MASK's arithmetic**, and its opening line about work manners.
- **The Tiiny's slider titles** (Openness, Neuroticism). They name the trait, not an end of it.
- **The mood words.** Moods have separate tables in the same way (the Tiiny has two, the hub one). The same file could hold
  them later, as its own design.

## 6. The build, once approved

1. **companion:** the file, the reader, `mask.ts` on it, `LAYOUT.md`.
2. **eudaimonia:** `faculty.ts` reads the file. Deployed after the companion, because it reads the companion's checkout.
3. **the-tiiny-daemons:** the copy list, both tables replaced, and the numbers. Then a TestFlight build.

**Tests:** every trait has both ends, each with a word and a phrase; no word appears under a second trait, in a word or a
phrase (what would have caught "warm"); 2 is silent, 3 is said, 7 is "very", 2.5 is silent; the site's cards come out as they
do today; a missing file gives "not known"; `copy_daemons.py --check` passes; and all 399 species read the
same on the Tiiny as in the house. A mind kept on the phone before the change keeps what was set by hand.
