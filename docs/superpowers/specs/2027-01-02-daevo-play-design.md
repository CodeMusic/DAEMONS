# DAEVO plays a film: design

*DRAFT, 2027-01-02 (C-874). Every word a person reads on a screen is a draft.*

## What it is for

DAEVO's TV app lists the household's videos and cannot play one. Its film page says so. This is the first slice that
plays: a person picks a film on the TV and watches it, with THE READOUT telling the truth about the picture and sound.

It is the player slice of the first design (`2026-12-31-daevo-design.md`, step 2), cut down to what can be built and
checked without a real Apple TV.

## Decided by the user (2027-01-02)

- **The video goes straight from the machine that holds it to the TV.** The hub hands out a ticket and never carries
  video.
- **Native formats first.** A file Apple's player opens as it is plays. Any other says it cannot be played yet. Rewrap
  (MKV and the rest) is the next slice.

## Goals

- From a film's page on the TV, PLAY starts it in Apple's own player, full screen, with its usual remote moves.
- THE READOUT is in the player's info panel: FILE from the hub's facts, STREAM from what the player reports.
- A film stopped part way starts there again on that TV.
- A film that cannot be played says why before anyone presses PLAY.
- The hub carries no video, and a node serves a file only to a holder of a ticket the hub made for that file.

## Not in this

- Rewrap, MKV, picture subtitles, lossless sound that Apple's player does not take.
- The daemon beside the picture, its lines, the sounds, rating from the TV, PICK, FOLLOW, HUNT, the remote's three moves.
- The READOUT's SCREEN row. Nothing in this slice reads the mode the Apple TV is sending, and a row that guesses is
  worse than none.
- Where a person stopped, kept on the hub or shared between TVs. It is kept on the TV only.
- Playing from outside the home network other than over the tailnet.
- Switching a folder on for the household. That is the user's word, as before.

## Would make it a failure

- A node that serves any file to anyone who can reach its port.
- A ticket or a key in a log.
- A READOUT number that is guessed.
- PLAY shown for a film that then fails to open, where the hub could have known.

## Approaches

How the video reaches the TV:

| | What it costs | |
|---|---|---|
| **Straight from the node** | The node listens on a port, which it never did. The other house shares that machine over the tailnet as well as the hub. | chosen |
| Through the hub | Every film flows through the hub's small machine, up the node's own connection. Nothing new listens. | not chosen: the user had already said video work stays off the hub |

How a node knows a ticket is good:

| | | |
|---|---|---|
| **It asks the hub** | The hub makes a random ticket and remembers it. The node, meeting a ticket it has not seen, asks the hub with its own key, and asks again every ten minutes while the film plays. No shared secret, no signing, and a ticket the hub ends stops within ten minutes. | chosen (mine) |
| A signed ticket | The hub signs with a secret it shares with the node; the node checks alone. No round trip, but a new secret to hand out, keep and rotate, and no way to end a ticket early. | not chosen |

## The hub

In `server/src/daevo/`.

- **What plays.** One pure function over a video's facts says `plays: true`, or `plays: false` with a reason from a
  short fixed list. It plays when all of these hold:
  - the container is MP4 or MOV (ffprobe names the family `mov,mp4,m4a,3gp,3g2,mj2`);
  - the video is H.264 at 8 bits, or HEVC at 8 or 10 bits, in 4:2:0;
  - an HEVC track is tagged `hvc1` or `dvh1` (Apple's player generally refuses `hev1`). The tag is a new fact, read
    from ffprobe's `codec_tag_string`, so `FACTS_VERSION` goes up and every file is read again at its node's next scan;
  - there is no audio, or at least one audio track is AAC, AC-3, E-AC-3, ALAC or MP3.
  A fact the hub does not hold counts as not playing, with the reason "not read yet". `GET library` and
  `GET library/<id>` carry `plays` and the reason on each video. The list is what Apple's player is documented to open,
  not a promise: the player's own failure is still shown (below).
- **`POST /api/daevo/play {id}`**, for a paired TV only (a phone has no use for it in this slice). It answers
  `{ticket, urls, until}` or refuses with one of: `not here` (no such video), `cannot play` (with the reason),
  `away` (its node has told the hub no port). Each is a 404 or a 409 with `{error, reason}`, never a 401 or 403, which
  the app reads as its key being forgotten. Whether the node can be reached is found out by the TV, which is the one
  that has to reach it: a node busy with a long job stops calling the hub for a while and is still there.
  - The ticket is 32 random bytes, in the URL-safe alphabet. The hub keeps only its hash, with the video's id, node and
    path, the TV that asked, and when it ends: 12 hours on. Tickets are kept in memory; a hub restart ends them, and the
    TV asks again (below). A TV holds eight at most; a ninth ends its oldest.
  - `urls` are `http://<address>:<port>/v/<ticket>`, one for each address the node last reported. A TV
    that reached the hub from a tailnet address is given the node's tailnet addresses only; any other is given the
    home addresses first. So a ticket is not sent to a home address from another house, where that address may be
    someone else's machine.
- **`POST /api/mesh/ticket {ticket, node}`**, for a paired node by its key. It answers `{path, size, until}` only when
  the ticket is live and is for a video on the node named; anything else is one plain refusal that does not say which
  was wrong.
- **A node's port and addresses** arrive with what it already sends when it takes work (`/api/mesh/take`): `media:
  {port, addresses}` or nothing. The hub keeps the latest, and takes it only if the port is 1024 to 65535 and there
  are at most eight addresses, each a host name or a private or tailnet IPv4 address.
- **Who a node is.** A node's key is an ordinary paired key and its id is what it says, as everywhere in THE MESH
  today. So a paired phone could say it is a node. What that gets it here: with a ticket it could learn one file's
  path, and it could have a TV send it a ticket, which opens one film the household already lists. That is left as it
  is; tying a key to a node id is THE MESH's to do, for all its work at once.
- Forgetting a TV ends its tickets.

## The node

In `server/src/machine/mesh_worker_main.ts` and a new file beside the scan.

- With `MESH_MEDIA_DIR` set, the node listens on `MESH_MEDIA_PORT` (default 4761; 4760 is THE VAULT's), on every interface. Without the
  folder it listens on nothing, as today. If the port cannot be taken it logs that and offers no port; the scan goes on.
- It answers exactly one thing: `GET` or `HEAD /v/<ticket>`, whole or the byte range asked, with the file's type by its
  ending. Everything else is 404 with no body.
- A ticket of the wrong shape is refused without asking anyone. One it has not seen is asked of the hub. A good answer
  is kept ten minutes and then asked again; if the hub cannot be reached then, the film goes on until the ticket's own
  end. A refused ticket is remembered for a minute. Good and refused are kept apart (200 and 1,000 at most), so wrong
  ones cannot push a playing film's out, and the node asks the hub about unknown tickets at most 30 times a minute.
- The path the hub answers is joined to the offered folder, and the file is served only if it ends as a video does,
  its real path (links followed) is inside the folder's real path, it is a plain file and its size is the one the hub
  holds. The file is opened first and those checks and the reading are done on what was opened, so a link swapped in
  afterwards is not followed. Otherwise 404.
- At most 16 requests are answered at once. A read that gives nothing for 30 seconds ends its answer, and while the
  scan has found the folder not answering, nothing is served from it.
- `hub/mesh.sh install` keeps `MESH_MEDIA_PORT` beside the other two.
- Its addresses, reported to the hub: its local host name, each IPv4 address of an interface that is up and not
  loopback, tailnet addresses (100.64.0.0/10) last.
- The log says a film was asked for and by which ticket's first six characters, never the ticket.
- Nothing is written to the folder, as before.

The node's first line used to say nothing new listens here. It will say what does, and why.

## The TV app

In `daemons-DAEVO`.

- **DaevoCore**: `Video` reads `plays` and its reason (a hub that does not send them reads as "not yet", so an old hub
  never shows PLAY). `Hub.play(id)` returns the ticket's URLs. `Readout.stream(...)` makes the STREAM row from numbers
  handed to it, leaving out any that are not known.
- **The film page**: PLAY where the film plays; where it does not, the reason in plain words in its place. "Playing is
  not built yet" goes.
- **Playing**: the app asks for a ticket, tries each URL in turn with a small request (two seconds each), and gives the
  first that answers with the film's exact size to Apple's player (`AVPlayerViewController`). If none answers it says the machine that holds the
  film cannot be reached from this TV, and names the machine.
- **THE READOUT** is a panel in the player's info view, two rows:
  - FILE: as the film page shows it today.
  - STREAM: from the player's own access log: the network's measured rate, stalls, dropped frames, and the bit rate
    where the player states one (for a plain file it may not). What it does not state is left out.
- **Stopping and starting again**: the place is kept on the TV, by video id, every ten seconds and on leaving. A film
  with under a minute gone or under a minute left starts from the beginning. At most 200 places are kept.
- **When it fails**: the player's own error is shown in plain words with the film's name. If a film that was playing
  stops because its ticket ended or the hub restarted, the app asks for a new ticket once and carries on from the same
  place; a second failure is shown.

## Security

- The node's port is open to whoever can reach the machine: the home network and the tailnet. It gives nothing without
  a ticket, and a ticket is 256 bits, made by the hub for one file, for a paired TV, for 12 hours.
- The ticket travels in a URL over plain http, as the TV's key already does to the hub. On the home network and the
  tailnet that is the house's standing choice; it is not safe on an open network, and this slice does not change that.
- A ticket is not a key: it opens one file and nothing else on the node or the hub.

## To prove, on a real Apple TV

None of this can be checked in the simulator:

- That Apple TV lets the app and the player open plain http to a tailnet address. The app allows local networking;
  whether that covers a 100.x address is not known. If it does not, the other house cannot play until that is
  answered, and how is a decision for then.
- HDR10 and Dolby Vision in MP4 arriving as themselves.
- macOS asking, on the node's machine, whether to allow incoming connections.

## How it is checked

- Hub and node: tests beside the code, with invented files. The ticket's whole life; a node asking for another node's
  ticket; a path that climbs out of the folder; a link that points out of it; ranges at both ends; a thousand different
  wrong tickets while a film plays.
- DaevoCore: tests for `plays`, the URLs, the STREAM row, the kept place.
- By hand: a scratch hub and a scratch node on this machine, offering the sample clips, and the app in the simulator
  playing one, stopped and started again, with the READOUT open. Pictures filed.

## Left to the builder

- The names of files, functions and tests.
- How the player's panel is laid out, within the app's present look.
- The exact plain words, all DRAFT.

## After it

- The user names the folder and says when to switch it on; the node on roverbyteseer is restarted then, not before.
- TestFlight build 2.
- Rewrap is the next slice, after the test on a real Apple TV.
