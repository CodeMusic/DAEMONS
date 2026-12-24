# ONE SET OF WORDS FOR MOODS: how a daemon feels, said the same way everywhere

*Approved by the user, 2026-12-24: "Build words and strength together". The words themselves stay DRAFT until read in place.
It follows `2026-12-22-shared-nature-words-design.md` (personality) and is part of ONE MIND (T-831). "[call]" is a choice made
here that the user can overturn. Section 1 describes what stood before the build; section 7 says where the build differs.
Tickets are to be filed by the app lane: this session was off the tailnet.*

**What it is for.** One feeling should get one word wherever a daemon is met. The words are the user's own from the Tiiny's
design (2026-12-07) wherever there was one to use.

## 1. What is there today

The eight moods are one set of numbers on every platform. Five tables turn them into words, each written separately:

| | the hub: the self a model reads, and the mind portal | the Tiiny, to its model | the Tiiny, Settings > Mind | ON THE CLOCK, to a model | the hire card |
|---|---|---|---|---|---|
| where | companion `damagotchi/self.ts` | tiiny `mind/words.ts` | tiiny `MindSettings.tsx` | companion `psyche/mask.ts` | eudaimonia `web/hr.js` |
| glad | GLAD / JOYLESS | glad / joyless | delighted / joyless | so happy / joyless | glad / low |
| mad | MAD / *not* | angry / at peace with you | furious / at peace with you | irritated / *silent* | cross / *silent* |
| sad | SAD / *not* | sad / light-hearted | heartbroken / light-hearted | low / *silent* | low / *silent* |
| afraid | AFRAID / CALM | afraid / calm | terrified / calm, brave | uneasy / *silent* | uneasy / *silent* |
| companionship | CLOSE / LONELY | close to you / lonely | close to you / lonely | close to its friends / lonely | **warm** / low |
| belonging | **AT HOME** / UNCARED FOR | cared for / uncared for | at home / uncared for | sure of its place / out of place | proud / low |
| engagement | ENGAGED / BORED | absorbed / bored | absorbed / bored | absorbed / bored | **excited** / *silent* |
| excitement | EXCITED / FLAT | excited / flat | thrilled / flat | so excited / flat | excited / *silent* |
| RESTLESS | from 1 of 10 | from 6, as a sentence | not shown | not said | not shown |

**The same daemon, described four ways.** SENTRY, with one mood raised or lowered and the rest where they rest:

| its mood | the hub | the Tiiny | ON THE CLOCK | the hire card |
|---|---|---|---|---|
| companionship 7 | very CLOSE | extremely close to you | close to its friends | warm |
| belonging -7 | very UNCARED FOR | quite uncared for | out of place | low |
| engagement 7 | very ENGAGED | quite absorbed | absorbed in the work | excited |

What follows from it:

1. **Some words already mean something else.** The hire card says "warm" for a daemon that feels *close*, on the same card
   where WARM is a personality. "At home" is also where a daemon *is* (at home or AWAY). "Engaged" can be read as a promise
   to marry, and daemons now have partners.
2. **"Excited" and "low" each cover several moods** on the hire card, because it words the *face*, and one face serves
   several moods.
3. **The hub's "not" can say the wrong thing.** A daemon with no feeling either way about belonging is told it is "not AT
   HOME", which reads as the opposite feeling.
4. **They measure differently, so shared words alone would still disagree.** The hub reads a mood half as it is and half as
   its distance from where that daemon rests (the user's decision for faces, 2026-12-12). The Tiiny reads the distance
   alone. Their steps differ too: "not, a little, somewhat, very, completely" against "a little, quite, extremely". At rest,
   the hub names a feeling for 204 of the 399 species, and the Tiiny for none.

## 2. The words

Each end has a **word**, which a person reads, and a **phrase**, which a model is handed. All DRAFT until the user approves.

| mood | word, high | phrase, high | word, low | phrase, low |
|---|---|---|---|---|
| glad | glad | glad, ready to laugh | joyless | joyless, finding little to like |
| mad | mad | angry, short of patience | at peace | at peace, nothing held against anyone |
| sad | sad | sad and low | light-hearted | light-hearted |
| afraid | afraid | afraid, on the lookout | calm | calm and unhurried |
| companionship | close | close to others, in good company | lonely | lonely, wanting company |
| belonging | cared for | cared for, sure of a place here | uncared for | uncared for, unsure of a place here |
| engagement | absorbed | absorbed, wanting more | bored | bored, half elsewhere |
| excitement | excited | excited, full of energy | flat | flat, short of energy |
| RESTLESS | restless | restless, too long with nothing to do | | |

- **When nothing stands out: "at ease"**, the Tiiny's words. Not "calm", which is the far side of afraid.
- **Two moods that make one feeling** keep the names the user gave them: *hurt* (mad and sad), *homesick* (sad and lonely),
  *in awe* (afraid and absorbed). The name replaces its two moods, as on the Tiiny. The hub starts using them.
- **No "you".** "Close to you" is right in a chat and wrong on the hire card, so "to you" goes, and with it the Tiiny's code
  that swaps "you" for "the person" [call].
- **"Mad" is the word and "angry" its phrase** [call]: a model can read "very mad" as insane.
- **The strongest words stay.** *Delighted, furious, heartbroken, terrified* and *thrilled* name the far end of the Tiiny's
  sliders, as the user wrote them. They are kept in the same file and used only there [call].

## 3. When a mood is said, and how strongly

**One reading, the one the user chose for faces:** half the mood as it is, half its distance from where the daemon rests.
A timid daemon is then called afraid when it is more afraid than usual, not all the time.

| reading, either way | said as |
|---|---|
| under 2 | not said |
| 2 to under 5 | a little sad |
| 5 to under 8 | sad |
| 8 and up | very sad |

- The steps are the Tiiny's; "sad" and "very sad" replace its "quite" and "extremely", so moods and personality use the same
  "very" [call].
- **Three ends never take "a little":** *close*, *cared for* and *at peace*. "A little cared for" sounds like not enough. They
  are said plain from 2 and "very" from 8.
- RESTLESS runs 0 to 10 and uses the same steps.
- A value is compared as it is, never rounded first.
- A combined feeling takes its strength from the weaker of its two moods, by distance from rest, which is how the core finds it.
- **At rest, no species is named a mood**: the furthest any rests is a reading of 1.5. A strong bond can still show, as
  "cared for" or "close", because a bond raises where those two rest.

## 4. Where they live

**One file, `daemons-companion/server/data/mood_words.json`**, beside `nature_words.json`: the words, phrases, slider words,
combined feelings, steps and "at ease". The reader joins `natureSaid` in `server/src/psyche/mind/words.ts`: `moodSaid(state)`
returns what stands out, strongest first, each with its word, phrase and strength. It is pure, so it runs on the phone.

| Platform | How it gets them | What changes for a reader |
|---|---|---|
| The hub's self, and the mind portal | `self.ts` and `mind.ts` call the reader; `MOOD_WORDS` and the mood bands go | fewer feelings named, in the shared words; capitals stay. "Not" is said only of mad, sad and afraid, as the user first wrote it |
| ON THE CLOCK | `mask.ts` takes the feeling's phrase and keeps its own half, how it shows | same meaning, shared word first |
| The hire card | the site reads the file at start, as it does `nature_words.json`, and words the mood itself, not its face | "close", not "warm"; "absorbed", not "excited"; "lonely", not "low"; "at ease", not "settled" |
| The Tiiny | `copy_daemons.py` copies the file with the reader; both its tables and its steps go | what its model is told, "How it feels now", slider ends |
| DAEBOOK, THE MOOD WEATHER | the site adds the word to what it sends | "the strongest is companionship" becomes "lonely" when it is low. Bars keep the mood's name |
| COMMS, through daemons-kit | the site sends the word beside the face; the kit's `<Daemon>` takes it | a screen reader hears "feeling afraid", not "feeling yikes". Without a word the kit says nothing of feeling |
| CALLOW SCHOOL | through the kit | a screen reader no longer hears "feeling proud of you" for a decorative face |
| The game | nothing: it shows lines of behaviour and a grid, never a mood's name | nothing |
| The body | nothing: it is sent valence and arousal, not words | nothing |

**If the site cannot read the file**, it logs that at start and the card's MOOD reads "not known yet". It keeps no second copy.

**Approaches considered.**

| | For | Against |
|---|---|---|
| **A. One file and one reader, for the words and the strength** (recommended) | the same daemon in the same state is described the same way | the hub and the Tiiny both change how readily they name a feeling |
| B. One file for the words only | smaller; each platform keeps its habits | the hub would still say "very" where the Tiiny says "a little" or nothing |
| C. The hub sends the words with each mind | nothing to copy | the Tiiny works with no hub, and would have no words |

A file of its own, rather than one shared with personality [call]: `nature_words.json` is live and read by name in three places.

## 5. Left alone

- **Lines that show a feeling without naming it:** the Tiiny's way of talking (`MANNER`), the dialect's cadence, dream weather,
  the portal's room weather, the voice and paint lines, and the game's sixteen lines.
- **Music's own terms** (*euphoric*, *furioso*, *dolce*), which go to a music model.
- **The reactions and their faces** (*love*, *proud of you*, *yikes*). They are what someone answers a post with.
- **The body's beats** (`{CURIOUS}`, `{WARY}`): commands for a manner, the user's list.
- **When a strong mood shows at work:** past 6 on the work page, from 5 on a face and on the hire card.
- **Care's "lonely, missing your person".** Care keeps its own companionship number, 0 to 100, apart from the mood, so a
  daemon can still be told it is lonely by one and close by the other. Joining the two is a separate decision.
- **The AI player's feelings** (`gpt-play-pokemon-firered-daemons`): the older model, for a test harness.

No mood number, resting point or fade changes. Only the words, and when they are said, do.

## 6. The build

1. **companion:** the file, the reader, `self.ts`, `mind.ts`, `mask.ts`, `LAYOUT.md`, `docs/MIND.md`.
2. **eudaimonia:** the hire card, and the word added for THE MOOD WEATHER and COMMS. Deployed after the companion, because it
   reads the companion's checkout.
3. **the-tiiny-daemons:** the copy list, both tables and the steps replaced. Then a TestFlight build.
4. **daemons-kit, then daemons-comms, daemons-callow and daemons-daebook:** the word shown or spoken. An app that has not been
   updated keeps working, since the site only adds a field.

**Tests:** every mood has both ends, each with a word and a phrase, and RESTLESS has one; no word appears under another end,
in a word or a phrase, across moods **and** personality (what catches "warm"); 1.9 is silent, 2 is "a little", 5 is plain, 8
is "very"; *close*, *cared for* and *at peace* never take "a little"; no species is named a mood at rest without a bond; the
hub and the Tiiny say the same words for the same mind; each combined feeling replaces its two moods; a missing file gives
"not known yet"; `copy_daemons.py --check` passes.

## 7. As built

- **The hire card words any strong mood, high or low**, and one with no face of its own (a strong *bored*) is worded beside the
  resting face. Before, such a daemon read as settled.
- **The portal's room weather and RESTLESS start at a reading of 2, not 1**, because they now use the shared steps.
- **The kit's `<Daemon>` takes `feeling`** (daemons-kit 0.4.0) and says nothing of feeling without it. COMMS and CALLOW take it by
  moving their pin once the kit is tagged; neither is done yet.
- **The Tiiny leaves "at ease" out of a song's style**, where it would describe the music and not the daemon.
