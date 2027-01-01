# DAEVO: the TV experience, at home on Apple TV -- design

*C-860. Written 2026-12-31 with the user, by multiple choice and in their own words. Approved by the user 2026-12-31 ("Go for it. Build it."). Every word a
person meets on a screen is DRAFT. DAEVO is said DAY-vo. Guesses are marked GUESS; things only a test can settle are
marked TO PROVE.*

## What it is for

Company on the couch. A household's daemons watch with the people who live there, know what is on, have opinions about
it, and remember what the household liked. Second, honesty about the picture: a person who cares how a film reaches the
screen can see what most apps hide. Third, it should be fun the way a good set-top box once was: it learns your taste
and it is pleased with itself when it gets one right.

DAEVO is one of two experiences DAEMONS has on a TV. The other is the DAEMICOM, the game side. Each has a home platform
and can be carried on the other.

## Goals

- A daemon is present while a household watches something DAEVO plays, and reacts to what is on.
- A readout that tells the truth about the picture and sound, in three rows: the file, the stream, the screen.
- A library of the household's own video, kept in THE HOARD, with each video's facts read once and kept.
- An index of TV shows and films, rated by the household, with suggestions made by the same mind that keeps the daemons.
- One mind. Ratings, requests and suggestions go through the hearth's mind over the mesh, usually answered by the Tiiny.
- The same library, ratings and suggestions on any TV the household uses, Apple TV first and the Pi 5 later.

## Not goals

- Drawing over other apps, or reading what they play. Apple TV allows neither (checked: see Constraints).
- A general media server for other clients. The hub serves DAEVO.
- Recording or downloading anything. DAEVO plays what the household already holds.
- The game door and the game system. They are later projects (see Order).

## What would make it a failure

- A readout that is wrong, or that guesses. If a number is not known it is not shown.
- A daemon that talks over the film, spoils it, or names its own feelings.
- Taking after another product's name, marks or look. The ratings and pictures are the house's own.
- Needing a second server, a second sign-in, or a second mind.

## Constraints

- **No web view on Apple TV.** The tvOS 27.3 toolkit on roverbyteseer has no WebKit. The phone's game page does not
  come along, and nothing in DAEVO may depend on one.
- **One app cannot see into another.** The readout and the daemon on screen cover only what DAEVO itself plays.
- **Apple's player opens only some files.** It does not open MKV, the usual container of a careful rip, and it shows
  true Dolby Vision only for some profiles. TO PROVE on a real Apple TV and a real TV: which files come through as what.
- **roverbyteseer's limits** (DAEMONS `CLAUDE.md`): no new always-on service without the user's word, little memory to
  spare. Rewrapping a file without re-encoding is light; re-encoding is not, and is never done there.
- **Public repositories.** Nothing personal, no key, nothing of Nintendo's.
- **A household's upload speed.** A member watching from another house gets the video over the first house's upload
  line. A full-quality 4K rip can need 60 to 80 megabits a second, more than most home lines send. (GUESS on the
  figures; the limit itself is certain.)

## Approaches considered

**How video is played**

| | What it is | Trade |
|---|---|---|
| **The hub rewraps, Apple's player plays** (chosen) | The hub or a HOARD node rewraps a file into a form Apple's player opens, without re-encoding. Apple's player shows it. | True HDR and Dolby Vision by the system's own path; the TV's mode is switched for you; live bit rate comes from the player. Needs the hub or a node beside the files. |
| An everything-player inside the app | The app opens any file from any network folder itself. | No hub needed. Correct HDR and Dolby Vision is the unsolved part in open engines, and one capable engine's licence may not fit the App Store (not verified). |

**What the app is written in**

| | Trade |
|---|---|
| **Swift** (chosen) | Apple's player has built-in places for an info panel and an overlay, where the readout and the daemon belong. A departure from the house: the kit's pieces are redrawn in Swift and its data comes over as files. |
| Expo, like every other house app | The kit and sign-in come along. Native parts are still needed under the player and the game, and Apple TV support there is community-run. |

**Where the library lives**

| | Trade |
|---|---|
| **On the hub, built on THE HOARD** (chosen) | One server, one sign-in, one ledger of who may see what. The library part is ours to write. |
| A known media server beside the hub (Jellyfin) | Indexing and rewrapping already written. A second server and sign-in, a new always-on service, and a different language and licence from the house's code. |
| No library: the app browses folders | Works with no hub. Nothing follows the household to another TV, and Apple TV may clear an app's stored files. |

The user chose the first row of each on 2026-12-31. We do not fork a media server. We do use known tools for the parts
they do well: ffprobe to read a file's facts and ffmpeg to rewrap it (the mesh already runs ffmpeg), a public catalogue
for show and film data, and the common naming habits for files (`Show/Season 01/Show - S01E02.mkv`) so a library made
for another server is read as it stands.

## The parts

```
 Apple TV: daemons-DAEVO (Swift)            the hub: daemons-companion/server
 ┌──────────────────────────────┐          ┌─────────────────────────────────────┐
 │ front door  (DAEVO, later    │  HTTPS   │ library   facts of each video, shows │
 │              the DAEMICOM)   │ ───────▶ │ rewrap    a file, made playable      │
 │ library and index pages      │          │ index     catalogue, ratings         │
 │ player  = Apple's own        │ ◀─────── │ taste     suggestions, via the mind  │
 │   info panel: the READOUT    │  stream  │ watching  what is on, for the mind   │
 │   overlay:    the DAEMON     │          └──────┬──────────────┬───────────────┘
 └──────────────────────────────┘                 │              │
                                          THE HOARD (files,  the hearth's mind
                                          nodes, who may)    over the mesh (Tiiny)
                                                  │
                                          Home Assistant (what the TV is doing
                                          in other apps; buttons pressed)
```

### On the hub (new, in `server/src/`, placed by `companion/LAYOUT.md`)

- **library**: for each video THE HOARD holds, its facts, read once with ffprobe and kept: container, video codec and
  profile, resolution, frame rate, bit depth, chroma, colour primaries, transfer and matrix, the HDR kind and its
  mastering numbers, average and peak bit rate, each audio track, each subtitle track. It also says which show, season
  and episode, or which film, a file is, from its path and the catalogue.
- **rewrap**: given a video and a ticket from THE HOARD, a stream Apple's player opens. Video is copied untouched. Audio
  Apple's player cannot decode is changed to a lossless form it can; that is the only thing ever changed, and the
  readout says so. Text subtitles are passed as text. Picture subtitles are TO PROVE. Rewrapping runs on the node that
  holds the file, so a node in another house serves that house.
- **index**: the catalogue of shows and films (a public source; which one, and its terms, to settle before any public
  release), each household member's ratings, and what has been watched and how far.
- **taste**: suggestions. A request to the hearth's mind, as every other request is: the member's ratings and history
  in, a short list out with a reason each, said by a daemon. It follows the mesh's routing, so the Tiiny usually answers.
- **watching**: while something plays, the hub knows what and where in it. That feeds the daemon's mind as events
  (below) and lets a daemon on any device say something about it.

Who may see a video is THE HOARD's rule, unchanged: its owner, the household, or a friend while a share lasts.

### Home Assistant

A connection, not the library. Through it the hub can already press an Apple TV's buttons (C-256). DAEVO adds one use:
asking what the Apple TV is playing in another app, by title and app only, so a watched show can be offered for a
rating afterwards. No picture facts come that way.

### The app (daemons-DAEVO)

- **Front door**: DAEVO's pages now; a second door for the DAEMICOM when the game side arrives.
- **Sign-in**: the house's one sign-in, against the site's account, kept in the shared keychain group so a household
  already signed in on another Apple device is recognised. Typing on a TV is poor, so signing in by a code shown on the
  TV and entered on a phone is the first way offered. (My call.)
- **Library and index pages**: what the household holds, what it is watching, what a daemon suggests tonight.
- **Player**: Apple's own, full screen, with two additions in the places Apple provides.
  - **THE READOUT**, in the info panel:

    ```
    FILE     HEVC Main 10 · 3840x2160 · 23.976 · HDR10 (1000 / 0.005 nits) · BT.2020 / PQ · 62.4 Mb/s avg
             audio: TrueHD 7.1  ->  sent as lossless 7.1
    STREAM   video untouched · now 71.2 Mb/s · network 240 Mb/s · 0 stalls · 0 dropped frames
    SCREEN   3840x2160 · 23.976 Hz · HDR10        (the TV's own panel should agree)
    ```

    FILE is what the hub read. STREAM is what Apple's player reports. SCREEN is the mode the Apple TV is sending.
    Anything unknown is left out, never estimated. A small always-on line of it can be switched on in settings.
  - **THE DAEMON**, in the overlay: a household daemon in a corner, its sprite and mood face, quiet by default. It
    shows itself at a few moments, never over speech, and can be sent away with one press.

### The daemon watching

- **What it knows**: the title, its place in the series, the catalogue's short description, how far in you are, and the
  subtitle text when the file has it. The subtitles are the whole script, available before playback, so reactions are
  prepared ahead by the mind and timed to moments, with no delay and no model listening to the room.
- **What it does**: a look, a mood face, now and then a short line. It never tells what comes next, and never names a
  feeling of its own (craft rule 1). Afterwards it may ask what you thought, which is how a rating is offered.
- **Its mind**: DAEVO is one more adapter of ONE MIND (`2026-12-09-mind-adapters-design.md`). It does not run the core;
  the hub does. Events in, all DRAFT: watching together (companionship), a show finished together (engagement,
  belonging), a suggestion taken (glad), a suggestion refused several times running (a little sad), left on pause a
  long while (RESTLESS builds). It shows the mood face and the one thought.

### Ratings

Not thumbs: those are another company's marks for exactly this use. The rating is the house's own, seven steps from
strongly against to strongly for, and how it is drawn is open for the user (see Open). Each household member rates for
themselves. A daemon's suggestion carries its reason, and whether it was right is kept, so a daemon can be seen getting
better at knowing someone. That record is what the later game system builds on.

### A household member in another house

They use the same app and sign in to the same household. Nothing more is needed for the index, ratings, suggestions and
daemons. For video, the files have to be near them: THE HOARD already lets a household keep a node elsewhere that holds
copies, and rewrapping runs on the node, so a node in their house plays at full quality. Without one, video comes over
the first house's upload line and only smaller files play well.

## Calls made after a builder's read (mine, 2026-12-31; each can be overturned)

- **Files are read where they lie.** THE HOARD today keeps files it took in, named by their hash, in its own folder. A
  film library is too large to take in twice, so a node gains one new thing: a folder it OFFERS IN PLACE, read only,
  entered in the ledger by path. Nothing is copied or moved. This is the largest piece of new hub work in step 2.
- **Rewrap is live, per play, never kept.** No second copy of any film. One light process per viewer while they watch.
  Seeking, and what it costs, is TO PROVE in step 1.
- **In step 2 rewrap runs only in the hub's own program, on the machine that holds the folder.** The standalone node
  (kept byte for byte in two repositories, with no dependencies) is not changed until a second house needs it.
- **Step 2 is home network only**, plain to the hub as the phone reaches it at home. Away from home, and a member in
  another house, come with the node work above.
- **Step 2 signs in by pairing with the hub**, by a code shown on the TV, the way the handhelds link. The site's
  account and the shared keychain come when the index needs each member's own ratings (step 3); a code sign-in on the
  site would be new work there, for its own lane.
- **Step 2's daemon is its sprite and mood face, with lines drawn only from the catalogue's description.** Reactions
  prepared from subtitles and timed to gaps between lines are step 3, with their own record (time, look, face, line),
  made when a film is first indexed, and absent for a film with no text subtitles.
- **Which daemon, and who is watching**: a WHO IS WATCHING page picks the member or members; the daemon is the first
  member's own companion. ONE MIND's adapter design gains an eighth row and its new event kinds at step 3, as an
  amendment the user approves.
- **The hub's new folder is `server/src/daevo/`**, since `library/` is the books. Its row goes into
  `companion/LAYOUT.md` in the same commit.
- **Code is pinned by tag; data is copied by a tool with a check.** Both rules hold, for different things.
- **If the test shows Dolby Vision or lossless sound does not come through**, the readout says exactly what was lost
  and the user decides whether that is good enough before step 2 starts. The everything-player stays rejected unless
  they reopen it.

## Order

1. **A throwaway test** on a real Apple TV and TV: three known files (plain HDR10, Dolby Vision, a rip in MKV with
   lossless audio and picture subtitles) through a rewrap by hand into Apple's player, with the raw numbers printed.
   It settles every TO PROVE here. Nothing from it is kept.
2. **The player slice**: library and rewrap on the hub; sign-in, library page, player, THE READOUT and a daemon beside
   it in the app. On TestFlight to the household.
3. **The index**: catalogue, ratings, suggestions through the mind, the daemon's part in them, what was watched in
   other apps offered for a rating.
4. **The DAEMICOM's door** (C-772): the game on a native core.
5. **The game system**, designed with the user.

Each of 2 to 5 gets its own plan. Steps 4 and 5 get their own design first.

## Who builds where

The app is built on the laptop, which already sends the house's TestFlight builds. The hub's side is built on
roverbyteseer, in a worktree, never in a checkout a service reads. Shared facts (the cast, the mood faces) reach the
app as files copied by a tool with a check, as the kit copies them from the game; never by hand.

## Left to the builder

- The Swift app's inner layout, and how it is tested (unit tests for everything that is not a screen; a simulator run
  for the screens).
- The exact stream form the rewrap makes, after the test.
- The routes' names on the hub, following the hub's habits.
- How the kit's cast data is brought into Swift.

## Answered by the user, 2026-12-31

- **Where the video is**: on a connected server; personal media inside THE HOARD, other libraries linked as it grows.
  So both ways are wanted: what THE HOARD holds, and a folder offered in place.
- **Who it is for now**: TestFlight, the household, extended to one member in another house, while the experience is
  developed.
- **The test's TVs**: the user's own Apple TV first, on a smart TV much like the other; then the other house's new TV,
  by an Apple TV planned there. The user will give each TV's model.

## Open, for the user

- **How a rating is drawn.** Seven steps is my proposal; the picture is yours. One idea: the daemon's own face moving
  from one mood to another as you press up or down.
- **Which catalogue**, before anything is public. Free ones ask for credit and limit commercial use.
- **A name for the readout and for the suggestions**, if THE READOUT is not it.

## The kinds of hearth, and the household (the user, 2026-12-31, after the hub's first plan)

Said by the user once the hub's side was built; it places the library and the rewrap, and it is wider than DAEVO.

- **A hearth** is a daemon-server. **The hub is the smallest one**, the base hearth. It may hold a little storage and offer "some lite functionality if someone has it set up that way".
- **A storage hearth** holds THE HOARD's files. **A media hearth is a layer on top of a storage hearth**, on hardware that can do it: the library, the rewrap, the stream. So the video work never runs on the base hub.
- **A processing hearth** has an NPU, a GPU, or the memory for it. **A hearth mind** is a processing hearth that connects and extends the mind, in tiers (the Tiiny, an AX630 board, others).
- One machine may be several of these at once.
- The app needs more than a base hub for anything past the minimum, and says so.
- **A household is a family**: a layer above a person. It need not be one house, and it does not reach to friends. Each person in it has their own profile and taste; two people with two TVs are two profiles.
- **One phone may link to one companion or to many.** One is usual in a household; it is not the rule.

### Answered by the user after the hub's first plan (2026-12-31)

- **A profile is a named person.** The family names its people once; phones and TVs pick from that list. Browsers, nodes and boards never appear, and ratings survive a phone's re-pairing. (Built today: a paired phone's key is the person. This is the next change on the hub.)
- **The daemon chosen as YOURS may also sit in a TV's party.** YOURS says who the daemon is, not where it is; only handhelds and TVs are places.
- **Any TV or phone of the family may rate as any person and read anyone's ratings**, for now: the TV believes who you say is watching. To be looked at again when accounts arrive.
- **A family TV in another house reaches DAEVO over the tailnet for the first tests.** Checked in the hub's code: a request is "outside" only when it comes through the relay or through a proxy under a public name, so a TV on the tailnet already counts as home and the TV key's rule needs no change. Open: the user said on 2026-11-23 that the house is moving away from Tailscale (C-499), so this is for testing, and a hearth in the other house stays on the map.

### Calls made for the media hearth's library (mine, 2026-12-31; each can be overturned)

Made while planning, after reading the hub's code. They change two of the calls above.

- **The media hearth's first duty rides in the mesh worker that already runs.** Given a folder, it reads each video's facts and offers them to the hub over the connection it already dials. No new program, nothing new listening. (Earlier call, now changed: "rewrap runs only in the hub's own program". The hub is a small board.)
- **The library is a table of DAEVO's own on the hub, not rows in THE HOARD's ledger.** THE HOARD names a file by its hash and takes it in; a film library is read where it lies and is too large to hash for this. A folder a household member offers is offered to the household: everyone in it may see every title. (Earlier call, now changed: "entered in the ledger by path". Joining the two is for the day THE HOARD is designed around media, as the user said it would be.)
- **An unreadable or empty folder never empties the library.** An unmounted drive looks empty. Cost: taking the very last film out of a folder is not noticed until another is put in.
- **A title comes from the file's path for now** (show, season and episode, or a film and its year). The catalogue is step 3.
- **Making a film playable has its own plan, after the playback test.** How seeking works decides its shape, and only the test shows that.
- **A person is a row of DAEVO's own** (`daevo_people`), and a phone may say which person it is. It is not THE HOARD's "person" (keys joined together), which stays as it is. Accounts (step 3) are where the two meet.
- **Removing a person keeps their ratings** and frees their name; a new person of the same name starts with none.
