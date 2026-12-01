# The Furious Mathematician and the Czar of Probability {.t-LEGACY}

*Seeing Sharp, 25 August 2025 · [the post](https://seeingsharpca.wordpress.com/2025/08/25/the-furious-mathematician-and-the-czar-of-probability/) · a history essay, "From God to Probability: how a Russian quarrel lit the fuse of modern AI", about 1,240 words*

> **In one line.** In 1906 a furious atheist mathematician set out to prove a pious rival wrong about chance. He counted the vowels and consonants in a poem and built the first chain that predicts the next symbol from the last: **a language model with a context of one letter**, the seed of every predictive text since.

**Rank 3 of 27 · add first.** The user asked where this belongs: "in the game, or in the companion, or once we build the game system we will need mini games". **All three, and the mini-game first.** It is the most playable idea in the collection, it teaches something true, and it never says the thesis.

## What it says

Russia, 1905: revolution in the streets, church against science. **Pavel Nekrasov**, the "Czar of Probability", read the stable yearly rates of crime, marriage and suicide as proof that each act was an *independent* free choice, and the stability of the totals as God's design. **Andrey Markov**, an atheist whose temper earned him the name *the Furious*, saw an assumption passed off as a proof. **Bernoulli's law of large numbers** (published 1713) says that averages settle in the long run, but it was proved for *independent* events: the silent auction, where no bid hears another, not the live one, where every bid sways the next. Nekrasov argued that because the law held, the events must be independent. Markov set out to show that the law holds for *dependent* events too. His tool was language, which is dependent by nature. He took **Pushkin's *Eugene Onegin***, reduced it to vowels and consonants, and counted the transitions: vowel to vowel, vowel to consonant, and so on. He built a chain of probabilities and let it run, and it settled back to the poem's own ratio every time. **The law of large numbers held without independence, and the Markov chain was born.** "Context size: one letter." From there the post climbs to bigram tables, perceptrons and today's large models, "a ghost of GPT in tsarist ink". Its moral: **"Nekrasov assumed. Markov tested."**

## In its own words

> "Every time your phone guesses your next word, you're echoing a Russian clash from a century ago."

> "What Markov had sketched was essentially the first language model. Context size: one letter."

> "Nekrasov assumed. Markov tested."

## The history, checked

Markov's paper extending the law of large numbers to dependent quantities appeared in **1906**, which puts the seed **120 years before 2026**, as the user says. The famous count came later, in **1913**: the first **20,000 letters** of *Eugene Onegin*, of which about **43 percent were vowels**. In his tally a vowel followed a vowel only about **13 percent** of the time, but followed a consonant about **66 percent** of the time. Letters are not coin flips, and the chain captured exactly that. Claude Shannon used the same kind of chain in 1948 to generate ever more English-like text, the next step on the road the post traces. *(Brian Hayes' "First Links in the Markov Chain", American Scientist, 2013, is the readable account of the quarrel and the count. The post's illustrative letter table, where "after A, B is most likely", is a teaching example, not Pushkin's or English statistics.)*

## Where it already lives

Nowhere yet. It is the corpus's one post about *history*, and the project has no Markov chain anywhere. That makes it the cleanest addition in the collection.

## Where it applies

| Surface | How |
|---|---|
| **The DAEMICOM (first)** | **THE COUNT, a mini-game in four short rounds.** (1) *Count*: a poem scrolls past and the player taps each letter V or C. Pairs drop into four jars (VV, VC, CV, CC). (2) *Table*: the jars become the chain. (3) *Run*: the chain writes its own string of V and C, the ratio drifts, and from any start it settles to the poem's own split. Two coloured bars meet and hold. *Order refuses to vanish*, shown and not said. (4) *Guess*: the player and the daemon each predict the next letter's kind; the daemon uses the table, and the player learns why it wins. A bonus round gives the chain real letters (two of context), and it starts babbling pronounceable nonsense in the game's own vocabulary. |
| **The game** | **A fable in a library**: a fierce little stoat who counts everything and a stately peacock who says the steady numbers prove a hand behind them. The stoat counts letters in a ballad, and the ballad's own pattern answers. Nobody wins the argument; the counting wins. No real names (the fable rule). |
| **The game: the GAME CORNER** | **A dependent reel.** The CASINO's slots want "odds that move with the world" (C-158). One machine whose next symbol depends on the last one shown, the live auction rather than the silent one, is a Markov chain players can feel and learn to read. The fixed machines beside it are the silent auction. |
| **The companion** | **A young daemon babbles in your bigrams.** Early in its life, before it speaks from its model, a daemon's "words" could be a Markov chain over the words *you* use: the journal's and the talk's. Its first babble is recognisably yours, garbled. As it grows it graduates to its real mind (C-572, "the words a daemon has learned"). A first language model, in miniature, as a stage of growing up. |
| **The Cardputer and the DAEMICOM** | **THE LITANY suggests the next command.** A bigram table over the board's own shell history: after `cd` you usually type `ls`, so it offers `ls`, faintly, to accept with TAB. It is a literal Markov chain in the DAEMONS version of the command line, the first language model in the first language you speak to the board. |
| **CALLOW SCHOOL** | A TEXTBOOK chapter, with real citations. |

## How to add it -- or not

**Build THE COUNT first.** It needs a text, a table, and two bars that converge. It fits a single screen and a minute of play, and it is honest mathematics. **Then the babbling daemon, then THE LITANY's suggestion** (an evening's work in the Pi program). **Keep God and free will out of the game.** Nekrasov's theology and Markov's atheism are the post's colour. The game's scientist overshoots and is never answered (4.33). The fable can keep the peacock's claim and let nobody refute it -- the counting simply happens.

## Eureka

1. **"Nekrasov assumed. Markov tested." is the project's own engineering creed, a century early.** CLAUDE.md is full of it: *compiling is not evidence on this machine*; *never filter a build for "error:", check the exit code*; *run every tool until it reports nothing*. The project's culture of checking is Markov's temperament. It deserves a line in the FRM's README.
2. **The 120-year arc ends in the companion.** Markov predicted the next letter from one letter. The companion's daemon talks through a model that predicts the next token from thousands. A daemon that *begins* as a Markov babbler and grows into a full mind replays the whole history of the field in one creature's childhood: counting, then chains, then networks. No exposition needed; players will feel it.
3. **The law of large numbers is the companion's honesty about streaks.** A goal kept for a week looks like a pattern; kept for a season, it *is* one. The companion could show a habit's rate settling, two bars converging, the way THE COUNT does. Encouragement drawn from mathematics rather than flattery.

## For the library

- ***The Stoat Who Counted*** -- the fable above as an illustrated book, for the game and the companion. It ends with the chain's string of letters running off the last page.
- ***Twenty Thousand Letters*** -- a companion book about the history itself, Bernoulli to Markov to Shannon, written for curious players: the TEXTBOOK's register, with real names and real dates, outside the game.
