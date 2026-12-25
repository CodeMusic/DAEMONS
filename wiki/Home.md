# DAEMONS: CONTEXT / CONTENT

**A total conversion of *Pokémon FireRed* and *LeafGreen* where the creatures are daemons (said *DAY-mons*) and the type chart is an
argument about consciousness.**

Machines evolved into creatures. This is a game about what happened next, and it makes its argument in damage
numbers rather than dialogue. Nothing in the game explains it; that is the rule the whole project runs on.

**Never played anything like it? Start small.** [MICRO-START](https://github.com/CodeMusic/DAEMONS/blob/main/docs/DAEMONS-microstart.pdf) is five pages: what DAEMONS is,
getting it going, the buttons and playing. [QUICK-START](https://github.com/CodeMusic/DAEMONS/blob/main/docs/DAEMONS-quickstart.pdf) is the same in 25 pages of large type, a
step at a time.

**Then [the player's manual](https://github.com/CodeMusic/DAEMONS/blob/main/docs/DAEMONS-manual.pdf)**: every way to play, getting started,
the world, the daemons and the types, the BENCHMARKS, the INDEX, the NOTEBOOK, PLAY, the GAME CORNER and the companion,
and a glossary, in one PDF. Like this wiki, it says how things work, never where.
**Playing with others? [PLAYING TOGETHER](https://github.com/CodeMusic/DAEMONS/blob/main/docs/DAEMONS-social-manual.pdf)** (29 pages):
trading, lending and giving daemons, evolving by trade, OUT TOGETHER meetings, friends and shared dreams, and friends'
homes through THE COMMONS.

**Carrying your daemons AWAY? [THE COMPANION](https://github.com/CodeMusic/DAEMONS/blob/main/docs/DAEMONS-companion-manual.pdf)** (101 pages) is the companion app's own manual -- TODAY, your daemon's care, talk and nights, MEETINGS, JOURNEY, the LIBRARY, the house's mind, the devices and every setting.
**On a device of its own?** [THE WATCH](https://github.com/CodeMusic/DAEMONS/blob/main/docs/DAEMONS-watch-manual.pdf) (28 pages), [THE GLASSES](https://github.com/CodeMusic/DAEMONS/blob/main/docs/DAEMONS-glass-manual.pdf) (12) and [THE CARDPUTERS](https://github.com/CodeMusic/DAEMONS/blob/main/docs/DAEMONS-cardputer-manual.pdf) (24) -- the T-Watch, the T-Glass, and M5Stack's Cardputer, ADV and Zero, the last of which plays the game itself; and [THE KODE DOT](https://github.com/CodeMusic/DAEMONS/blob/main/docs/DAEMONS-kodedot-manual.pdf) (16), Kode's pocket device, with every routine in one, LODESTONE's 125 kHz among them. **On an Android handheld?** [DAEMONS FOR RETROID POCKET 5+](https://github.com/CodeMusic/DAEMONS/blob/main/docs/DAEMONS-retroid-manual.pdf) (21) -- the game and the companion in one app, played with its buttons, and told by Father Christmas.
**Working on the project, or following it?** [THE SITE](https://github.com/CodeMusic/DAEMONS/blob/main/docs/DAEMONS-eudaimonia-site-manual.pdf) (34 pages) is the manual of EUDAIMONIA, the web site where the work is kept -- THE DASHBOARD, THE SPACES, PRAXIS, ARETE, each channel's working memory, and THE TRIAL before the cut-over from Redmine. A manual for the site, not a book of the game.
**Why the name? [THE OLD WORD](https://github.com/CodeMusic/DAEMONS/blob/main/docs/DAEMONS-etymology.pdf)** (19 pages) tells how the Greek *daimon* branched, and why it is said *DAY-mons*.
**From CALLOW SCHOOL: [PRINCIPLES OF MIND](https://github.com/CodeMusic/DAEMONS/blob/main/docs/DAEMONS-textbook.pdf)** (82 pages), its TEXTBOOK written out as a university textbook -- seven floors, Language to Error, each taught from the research.
**From the STREAM: [THE STREAM](https://github.com/CodeMusic/DAEMONS/blob/main/docs/DAEMONS-stream.pdf)** (80 pages), the lectures of the MARKS and the ROOTS, each quoted word for word and then taught in full, as a sibling volume to the TEXTBOOK.
**Every daemon's song: [SUNG INTO BEING](https://github.com/CodeMusic/DAEMONS/blob/main/docs/DAEMONS-sung-into-being.pdf)** (271 pages), a book of enchantments: 400 songs by key, each with its words, its notes in their colours, and what the song does. In its recording every daemon sings its own verse.

> **Your daemons can leave the game.** The [companion](The-companion) lets your phone, a watch -- or most LilyGO and
> M5Stack boards -- **host** a daemon you **SEND** away from your party. It lives there, you look after it, it helps
> you get one thing done at a time, it sleeps and dreams when you do, and it comes home to your save with what it
> learned -- and whatever it won or lost at the companion's CASINO, which plays with your game's own money. See
> [CodeMusic/daemons-companion](https://github.com/CodeMusic/daemons-companion).
>
> **The game and the companion in one app.** On an iPhone or iPad, the companion's app takes your own *FireRed* or
> *LeafGreen*, patches it on the device and plays it beside the companion ([The one app](https://github.com/CodeMusic/daemons-companion/wiki/The-one-app);
> internal and in testing, a Mac version coming). In a browser,
> the playground in [daemons-eudaimonia](https://github.com/CodeMusic/daemons-eudaimonia) does the same for the people
> on your own network.

## Two editions

The slash in the title is literal: **CONTEXT** and **CONTENT** are two editions built from one source tree, the way
Red and Blue (and FireRed and LeafGreen) always were.

| You patch | You get |
|---|---|
| *FireRed* | **DAEMONS: CONTENT** |
| *LeafGreen* | **DAEMONS: CONTEXT** |

Both play the same story. They differ in which daemons you meet, and in what the INDEX says about some of them. The
type chart is byte-identical in both, because it is the argument, and an argument that changes by cartridge is not
one. More on [Editions](Editions).

## A few words you will meet

| You knew | Here it is |
|---|---|
| Pokémon | **DAEMON** |
| Pokédex | **THE INDEX** |
| Trainer | **USER** |
| Wild | **UNBOUND** |
| Catching | **BINDING**, with a **USERBOX** up to a **ROOTBOX** |
| Moves | **ROUTINES** |
| Gym, Badge | **BENCHMARK**, **MARK** |
| Fainted | **HALTED** |
| Evolution | **RECOMPILE** |
| Pokémon Center | **CHECKPOINT** |
| PC storage | **COLD STORAGE** |

The types are the vocabulary of thinking machines: CONTENT and CONTEXT, LOGIC and LATENT, ENTROPY, FLOW, GROWTH,
SWARM and the rest. The one-sheet chart is [`docs/type-chart.pdf`](https://github.com/CodeMusic/DAEMONS/blob/main/docs/type-chart.pdf).

## Where it stands

**Design is ahead of implementation, and the game is playable.** DAEMONS was built first on the Game Boy
([pret/pokered](https://github.com/pret/pokered)) and moved to the GBA
([pret/pokefirered](https://github.com/pret/pokefirered)) in September 2026. **The GBA build is the game**; the Game
Boy build still compiles and runs its vertical slice, and is kept as a reference.

**The whole game is playable**, both editions, start to finish. Every daemon carries a DAEMONS name and a DAEMONS
INDEX entry; the world keeps time, turns through the seasons in two hemispheres, has weather that follows them, and
follows the real calendar's holidays, and gives each edition an instrument to play ([The world](The-world)). The
daemons have all been drawn again, in a style of their own.

Releases come often, each one named for the version of the design bible it was built against
(see [Releases](Releases)); the newest is **v11.425.1**, from 2026-12-07, and
the newest thing in it that can be told about: the old console in your bedroom opens four books to read, a book lies in the grass on ROUTE 23, SUBSTITUTE's doll is a rubber duck, and the INDEX's certificate, the ferry's crossing and the link rooms are drawn our own (DRAFT). Before it, the daemons in the party menu and the one walking behind you colour in as their songs are learned, as each does in battle, and the INDEX's certificate is signed AL CLEAR (DRAFT). Before it, a released game can be listened to now, and the man by the road in the first town answers in a listener's words while the WIRE is on, with the colours of fifteen more later forms lifted to their songs (DRAFT). Before it, a telephone sits on the table at home: with the WIRE on, it plays any messages that came while you were away and lets you call out down the line, and on its own the line is quiet (DRAFT). Before it, a wire runs out of the first town: a crow on a pole offers to connect it, and OPTIONS has a WIRE row to turn it on or off; where something outside the game is listening, some people can answer in their own words, and nothing in a released game listens yet (DRAFT). Before it, on the islands people answer in pictures now, grouped as ideas and never put back into words, while visitors from the mainland keep their words, and a line is carved at each island grove's fir in letters that will not hold still (all seven islands now, and on the S.S. ANNE they speak of it, though nobody says why; DRAFT). Before it, every daemon's song is set to its own quotation now, and a daemon summoned by its song shows those words as it sings them; a note it has not learned yet sounds as a chord slightly out of tune. Before it, MUSAI grew into seven forms, SONGMUSAI and LANGMUSAI joining
the five, and both of them change with the seasons as the others do. Before it, after a trial of new drawings, six daemons went back to the art
they had (LODESTAR, REFLECTION and BASTET their painted look, CANOPY its old tree, WIRETAP's and MONOLITH's backs)
and twenty-two kept the new. Before it, every song a player hears became ours, the GAME CORNER's reels
and the UPTIME dance among the last; before that, our own songs came to play on our own instruments, sixteen made
for them; THE MARGINS had their music, in the two keys the spectrum leaves without a colour; the story had its music, from CRYSTAL CLEAR's first entrance to credits made of
the game's own songs; before that, every battle had its music, our harp and flute over the
cartridge. Before that, THE WALLED
GARDEN's rooms became a glasshouse -- light comes in, and nothing is seen out. Before that, the SAFARI ZONE became THE
WALLED GARDEN, and its WARDEN its GATEKEEPER. What is done and what is not is kept honestly in the
[design bible](https://github.com/CodeMusic/DAEMONS/blob/main/docs/vision.md) and the
[TODO list](https://github.com/CodeMusic/DAEMONS/blob/main/docs/TODO.md).

**No ROM is ever distributed.** DAEMONS is published as BPS patches you apply to a cartridge you own
([why](https://github.com/CodeMusic/DAEMONS/blob/main/ROM%20RELEASE/WHERES_THE_ROMS.md)).

## Pages

- [Playing](Playing) -- patch your own cartridge's ROM and play, on an emulator, an iPhone or a real GBA
- [The world](The-world) -- the clock, the seasons, the weather, the holidays, the instruments, the NOTEBOOK
- [Editions](Editions) -- CONTENT and CONTEXT: what differs, and what never does
- [Books](Books) -- THE GUIDE and THE SUBTLE LAYER, the two books to find, and [a rumour of a third](The-Hermetic-Layer)
- [The companion](The-companion) -- a daemon hosted on your phone, a watch or a board; the one app; the hub
- [Building](Building) -- build both editions from source
- [Releases](Releases) -- how a release is named and what it holds
- [Contributing](Contributing) -- the documents, the tools, and the rules they keep

## The repositories

| | |
|---|---|
| [CodeMusic/DAEMONS](https://github.com/CodeMusic/DAEMONS) | the design: the bible, the changelog, the tools. Neither engine |
| [CodeMusic/pokefirered-daemons](https://github.com/CodeMusic/pokefirered-daemons) | the GBA engine, **where the work is** ([its wiki](https://github.com/CodeMusic/pokefirered-daemons/wiki): building, the debug build, the tree) |
| [CodeMusic/pokered-daemons](https://github.com/CodeMusic/pokered-daemons) | the Game Boy build, a reference |
| [CodeMusic/gpt-play-pokemon-firered-daemons](https://github.com/CodeMusic/gpt-play-pokemon-firered-daemons) | the harness that lets a model play it |
| [CodeMusic/daemons-companion](https://github.com/CodeMusic/daemons-companion) | the companion: app, server and firmware ([its wiki](https://github.com/CodeMusic/daemons-companion/wiki)) |
| [CodeMusic/daemons-eudaimonia](https://github.com/CodeMusic/daemons-eudaimonia) | EUDAIMONIA to come; today the playground, the game in a browser, for demos and beta tests ([its wiki](https://github.com/CodeMusic/daemons-eudaimonia/wiki)) |
| [CodeMusic/daemons-embodied](https://github.com/CodeMusic/daemons-embodied) | DAEMONS EMBODIED: a daemon in a robot body, the PiDog first. Its program runs on a simulated body; no robot has moved yet ([its wiki](https://github.com/CodeMusic/daemons-embodied/wiki); [the design, a PDF](https://github.com/CodeMusic/DAEMONS/blob/main/docs/DAEMONS-embodied.pdf)) |
| [CodeMusic/daemons-site](https://github.com/CodeMusic/daemons-site) | the front door, [daemons.codemusic.ca](https://daemons.codemusic.ca/) |
| [CodeMusic/daemons-blog](https://github.com/CodeMusic/daemons-blog) | THE BLOG, [blog.daemons.codemusic.ca](https://blog.daemons.codemusic.ca/), with the archive of three earlier blogs |

*DAEMONS is a fan project, unaffiliated with and unendorsed by Nintendo, Creatures Inc. or GAME FREAK Inc. Pokémon is
their trademark. Enormous thanks to [pret](https://github.com/pret), whose decompilations make it possible.*
