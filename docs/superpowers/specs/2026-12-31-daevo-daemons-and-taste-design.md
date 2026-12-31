# DAEVO: the daemons on the TV, and its taste -- design

*C-860. Written 2026-12-31 with the user. Approved by the user 2026-12-31 ("Approved, please make it"). It adds to `2026-12-31-daevo-design.md` (approved the same
day) and changes one line of it, named below. Every word a person meets on a screen is DRAFT; GUESS marks a guess.*

## What the user asked for

The life a well-loved set-top box had, all of it, in the house's own way: it learned what you liked from one press, it
went and got things for you while you were out, it answered every press with a sound, and it felt like a someone. Here
the someone is real: the household's own daemons, each with a mind, a voice and a song.

In the user's words: a caught daemon brought out to the TV "can now do things for you, like hunting for something
specific"; it works from how you feel and makes "your selections real"; "we'd respect the daemons' types and index";
the sounds "vary based on the daemons you have in the TV"; and "where other devices hold one daemon, the TV can hold
multiple".

## The daemons on the TV

- **The TV holds a party.** Other devices hold one daemon; the TV holds several, up to six (GUESS: the game's party
  size). A daemon comes to the TV by the companion's own SEND, as it goes to any device, and can be called back.
- **Each daemon on the TV has a job it can be given**, by a member, from the remote:
  - **HUNT**: go and find something specific. "Anything with her in it", a title, a mood, a kind of film. It looks in
    every source DAEVO has and brings back what it found, or says it found nothing.
  - **FOLLOW**: keep a show. Every new episode that reaches a source lands on the member's shelf.
  - **PICK**: fill its own shelf with what it thinks the member would like, unasked. Its picks never displace what a
    member chose, and are the first let go when room is short.
- **Its nature shapes its work.** A daemon's types, its INDEX entry and its nature (ONE MIND) decide what it leans
  toward, how bold its picks are and how it says so. Two daemons given the same member make different shelves. The
  mapping from types to leaning is to be written with the user; it follows the type chart and never contradicts it.
- **One mind does the thinking.** A HUNT, a PICK and a reason are requests to the hearth's mind over the mesh, usually
  the Tiiny, written in that daemon's own persona and dialect. The app never calls a model itself.
- **Its mood moves with its work.** A pick taken, a hunt that came home, an evening watched together: events for ONE
  MIND. A daemon that keeps getting a member wrong shows it, and one that knows them well shows that too.

## Sounds

Every press answers, and the answer is the daemons'. Each daemon already has three notes of its own, a voice, and its
ways of singing; DAEVO's sounds are made from those, not from one fixed set.

- **A small set of moments**: move, choose, back, rate up, rate down, cannot, a hunt sent, a hunt home, a pick arrived.
- **Each moment is a shape** (rising, falling, two quick, one held), **played in the notes and voice of whichever
  daemon is acting**, so the same press sounds different with a different party. With several on the TV, the lead
  daemon answers ordinary presses and each answers for its own work.
- **Made ahead, on the hub**, when a daemon arrives on the TV, and kept; nothing is made at the moment of a press.
- **Quiet is a setting**, and the sounds never play over a film's sound except the rate press, at low volume.

## Rating

One press while watching, seven steps, each member's own. Not thumbs. Drawn as the acting daemon's face moving from one
mood to another (the user to settle the picture). Every rating teaches every daemon on the TV, each in its own way.

## The taste map

A page a member can look at: what DAEVO believes they like, as a picture, with the evidence under each belief (the
ratings and evenings it came from), and a way to say "that is wrong". Each daemon keeps a record of how often its picks
were right. The record is plain to see, and is what the later game system is built on.

## What the box did, and where it goes

| It did | In DAEVO | When |
|---|---|---|
| One-press rating that taught it | Seven steps, one press, the daemon's face | MVP |
| Its own suggestions, fetched unasked | PICK: a daemon's shelf, from the household's library | MVP |
| A sound for every press, a character | The daemons' own notes and voices; the party on screen | MVP |
| Small perfect remote moves | Back eight seconds, skip ahead, quick play with voices kept natural | MVP |
| Every episode of a show, in your order | FOLLOW, across the library | MVP |
| Follow a person or a word | HUNT, across the library | MVP |
| Room kept tidy by its own rules | THE HOARD's rules; a daemon says what it will let go | MVP (say only; nothing deleted without a yes) |
| Recording broadcasts by itself | A network tuner as a second source: PICK, FOLLOW and HUNT then record | Map |
| Pausing and rewinding live TV | With the tuner | Map |
| One list across sources | What other apps played, offered for a rating; hand-off to them | Map |
| Hidden remote codes | Hidden sequences a daemon answers; understandings to find | Map |
| A picture of your taste | THE TASTE MAP page | Map (its record is kept from the MVP's first day) |

## The immediate MVP

What a household gets first, in the order it is built. Each is small enough to see working on its own.

1. **The test** (written; waits on a real Apple TV and three films).
2. **Play a film from the library with THE READOUT** (the first design's step 2).
3. **Bring daemons to the TV**: the party, by the companion's SEND; who leads; WHO IS WATCHING.
4. **The sounds**: the moments above, in the party's notes and voices.
5. **Rate with one press**, and the record of every rating and every evening.
6. **PICK**: each daemon's shelf from the library, with its reason, by the hearth's mind.
7. **FOLLOW and HUNT**, across the library.
8. **The remote's three moves.**

## The map, after the MVP

In no fixed order; each gets its own design when it is taken up.

- The network tuner: recording, live TV, and PICK, FOLLOW and HUNT across broadcasts. To check then: which tuner, which
  channels reach the house, and what the guide data's terms allow.
- Reactions prepared from subtitles and timed to the film.
- THE TASTE MAP page, and the game system built on the daemons' records.
- Hidden sequences.
- Other apps: what they played, offered for a rating; hand-off.
- A node in another house, so a member there plays at full quality.
- The DAEMICOM's door (C-772), and DAEVO on the Pi 5.

## What this changes in the first design

Its Not goals said "Recording or downloading anything." That now reads: **nothing in the MVP records or downloads;
recording from a household's own tuner is on the map.** DAEVO never fetches a film or show from anywhere else.

## What would make it a failure

- A daemon's pick that cannot say why.
- Sounds that tire a household in a week. Fewer and quieter beats more.
- A daemon doing something on its own that cannot be undone: nothing is deleted, and nothing is recorded over a
  member's own choice, without a yes.
- Copying the old box's marks, names, sounds or look. The spirit is taken; nothing else is.

## Left to the builder

- How a party is kept on the hub and shown in the app.
- The exact shapes of the sounds, within the moments named, and how they are rendered from a daemon's notes and voice.
- The records' form, following the hub's event log.

## Answered by the user, 2026-12-31

- **The TV holds six daemons.**
- **A rating is the acting daemon's face**, moving across seven steps.
- **Which singing makes which sound**, to be tested: short sounds are SUNG INTO BEING, so they are the daemon's own
  voice; ambient, background, styled or themed music is made by the night-time flow; a song asked for on the spot is
  made by the daytime flow.

## How a type leans: a first draft, for the user to correct

Drafted from the types' names and what each stands for in the game, not yet checked line by line against the bible's
account of each type; that check is part of building PICK. A daemon of two types blends both rows, the first type
weighing more. "Bold" is how far from a member's known taste its picks reach. Every word DRAFT.

| Type | Leans toward | How it hunts | Bold |
|---|---|---|---|
| CONTENT | The thing itself: plain stories well told, what most people loved | Takes the request at its word | Low |
| CONTEXT | What a film meant in its time; the one that explains another you liked | Asks what you watched before and why | Middle |
| LOGIC | Puzzles, procedurals, plots that hold together | Narrows by rules: year, length, maker | Low |
| VECTOR | Journeys, chases, anything with direction and pace | Follows a line from one title to the next | Middle |
| CORRUPT | The flawed, the cult, the so-bad-it-is-good | Looks where the ratings say not to | High |
| STRATUM | Slow, layered, long: epics and sagas | Digs through a whole series before answering | Low |
| LEGACY | Old films, the classics, what the others were built on | Goes back to the source | Low |
| SWARM | Ensembles, anthologies, many small things | Brings back several where one was asked | Middle |
| LATENT | The overlooked, the not-yet-seen, what is implied | Finds what you hold and never played | High |
| HARDENED | The dependable: a favourite again, the comfort shelf | Checks your own history first | Low |
| ORACLE | A guess about tomorrow: what you will want before you do | Answers a question you did not ask | High |
| ENTROPY | Chaos, spectacle, things falling apart | Picks fast and does not look back | High |
| FLOW | Easy evenings, the next episode, what follows naturally | Keeps the run going | Low |
| GROWTH | Coming of age, change, a series that gets better | Prefers what rewards patience | Middle |
| SIGNAL | The new and the talked-about | Watches what just arrived | Middle |
| FROZEN | Stillness, restraint, the unhurried | Waits, and brings one thing | Low |
| EMERGENT | What no one type would find: the surprising pair | Joins two of your likes that never met | High |
| OPAQUE | Mystery, the withheld, endings not explained | Will not say why until after | High |

## Open, for the user

- The type table above, line by line.
