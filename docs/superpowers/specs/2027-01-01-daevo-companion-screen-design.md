# DAEVO in the companion app: the sofa, the people, and pairing a TV -- design

*C-870. 2027-01-01. DRAFT: every word a person reads in it is a draft. DAEVO is said DAY-vo.*

## What it is for

DAEVO's app on the TV shows the daemons on the sofa and who is watching, but nothing a person holds can change either.
Today a daemon is brought to a TV, and the people of the house are named, by calling the hub's routes by hand
(`companion/docs/DAEVO.md`). This gives the companion app a place to do it, so a household can use DAEVO without a
terminal.

## Goals

- From the phone: see each paired TV's sofa, bring a daemon to it, call one back, and choose who leads.
- Name the people of the house, rename and remove them, and say which one this phone is.
- Say who is watching a TV.
- Pair a new TV from the phone, at home, without going to the hub's own screen.
- Forget a TV.

## Not in this

- Ratings and the taste map on the phone. They come with rating on the TV.
- Anything on the TV app. It already refreshes the sofa and the people when it comes to the front (C-868).
- The library, and offering a folder of films.

## It would be a failure if

- A daemon were moved off a device without the person seeing that it happened and where it came from.
- A code shown on a phone could pair anything but a TV, or could be asked for away from home.
- The card made PLACES slower: it must not poll while nothing on it is open.
- The two cards about TVs could be mistaken for each other.

## What is there today

- **The hub has every route but one.** `GET tvs`, `POST tvs/forget`, `GET party?tv=`, `POST party {op: add | remove |
  lead, personality}`, `GET members?tv=`, `POST members {op: add | rename | remove | me}`, `POST watching {members}`.
  A paired phone may call all of them.
- **A daemon is in one party or on one device, never both.** Adding it to a TV's party takes it off the device that
  hosted it (`server/src/daevo/party.ts`). Only a daemon that is out of the game can join, and a sofa holds six.
- **A pairing code is made only for the hub's own machine** (`POST /api/pair/code` is in `LOCAL_ONLY`), and one code
  pairs whatever asks with it: a phone, a thinker, a body or a TV.
- **PLACES is one page of cards** (`app/screens/places/Places.tsx`): the games in play, YOUR DEVICES, the glass, the
  home, and a card headed TV. That TV card is the watch's remote (C-256), and is nothing to do with DAEVO.
- **The app already knows the daemons that are out of the game** and which device hosts each: `/api/devices` answers
  `away` and each device's `daemon` (YOUR DEVICES draws its choices from them).

## Approaches

1. **A DAEVO card of its own on PLACES** (chosen by the user, 2027-01-01). Each paired TV with its sofa and who is
   watching, and the household's people below. It has room for all of it and sits beside the devices it takes daemons
   from.
2. **Each TV as a row in YOUR DEVICES**, a device that hosts up to six. Fewer cards, but people and watching have no
   home there, and that card is already the longest on the page.
3. **From a daemon's own page**, "send to the TV". Natural for one daemon, but the whole sofa cannot be seen there and
   people cannot be named, so a second place would still be needed.

## The card

On PLACES, between the devices' cards and the glass (in `Places.tsx`, after `DeviceScreen` and before `GlassCard`). It is
always open, like the other cards there, and asks the hub once when PLACES is shown. The old TV card's heading becomes
**TV REMOTE**; nothing else about it changes.

```
DAEVO
The daemons you bring to a TV watch with you.

LIVING ROOM                                   paired 1 Jan
 On the sofa   [EMBER, leads] [MOSS] [PIP]        3 of 6
 Bring one     [QUILL] [ROOK, in the Cardputer]
 Watching      [Ada, yes] [Bea, yes] [Cy]
 Forget this TV

Pair a TV

THE HOUSEHOLD
 Ada   Bea   Cy                    Add a person
 This phone is   [Ada] [Bea] [Cy] [Nobody]
```

- **On the sofa**: the party in the hub's order, lead first, each by its name and picture as the hub's `shown` gives
  them. Tapping one opens two choices under it: make it lead (not offered for the lead), and call it back.
- **Bring one**: every daemon that is out of the game and not on this sofa. One hosted by a device says which device,
  and one on another TV's sofa says which TV. Tapping seats it. When the move took it from a device or another sofa, a
  line under the row says so ("ROOK left the Cardputer for the sofa."), and stays until another change is made or
  PLACES is left. There is no confirm step: calling it back is one tap.
- **A full sofa**: "Bring one" is dimmed and says that six is the most.
- **A save the hub cannot read**: the sofa shows its daemons without names, and "Bring one" says the hub cannot read
  the game just now, instead of saying nobody is out.
- **Nobody out of the game**: the row says how a daemon gets out (SEND from the party in the game, then SYNC), in the
  words YOUR DEVICES already uses.
- **Watching**: one chip a person; a tap changes it and the whole list is posted. Hidden while nobody is named.
- **Forget this TV**: asks once more in place ("Tap again to forget it"), as the TV REMOTE card's Remove does.
- **THE HOUSEHOLD**: each person with rename and remove in place; Add a person. Removing asks once more. "This phone
  is" is one choice among the people, with Nobody.
- **No TV paired**: the card shows its one line, Pair a TV, and THE HOUSEHOLD.
- **Several TVs**: one block each, in the order the hub lists them.
- **Away from home**: the sofa, people and watching still work, since a paired phone reaches those routes from
  anywhere. Pair a TV is dimmed and says it is done at home.
- **When it asks the hub**: when the card comes on screen, after each change (the hub's answer redraws it), and on a
  Refresh line at its foot. It does not poll.
- **A failure** (the hub away, a refusal) is said under the row it belongs to, and what was shown before stays. The
  hub answers some refusals with a bare word (`full`, `home`, `taken`, `name`, `not here`): the card's words table
  gives each its sentence, and anything else is shown as the hub said it.
- **On the hub's own site**, which has no phone's key: the card works the same, "This phone is" is left out, and Pair
  a TV uses the code the hub's own machine may already make. For that, `GET tvs` and `POST tvs/forget` open to the
  hub's own machine as the other DAEVO routes already do.
- **On a phone hosting alone**, with no hub: the card is not shown.

## Pairing a TV from the phone

The user's ruling, 2027-01-01: a paired phone may show a TV's pairing code, **at home only, and for a TV only**.

- **A new route**, `POST /api/daevo/tvs/code`, for a paired phone's key only. It answers `{code, minutes, lan}` as
  `POST /api/pair/code` does.
- **At home** means where a TV's own key is accepted today: the home network and the tailnet, never through the relay
  or from outside. Asked from anywhere else, the route answers 403 in words.
- **The code pairs a TV and nothing else.** A code made by this route is refused by `POST /api/pair` unless the
  request says `only: "tv"`, with the same words a wrong code gets. A code made on the hub's own machine pairs
  anything, as now.
- **On the card**, Pair a TV shows the six figures large, the address to type on the TV, and how long the code lasts.
  While a code is showing, and only then, the card asks for the TV list every few seconds. When a TV in it was added
  after the code was shown, the code goes and that TV's block is there; this holds for a TV pairing again, whose
  `added` moves although the list grows no longer.
- **What the TV's key opens does not change**: DAEVO's routes, at home.

## Decided by the author of this design, for the user to correct

- The order of the blocks: TVs, then Pair a TV, then THE HOUSEHOLD.
- No confirm before a daemon leaves a device for the sofa; the card says it afterwards.
- "This phone is" lives in THE HOUSEHOLD, not on the YOU tab.
- The hub's own site gets the whole card, which opens two routes to the hub's own machine (above).
- A daemon may be taken from another TV's sofa in one tap, as from a device, and the card says so afterwards.
- A TV cannot be renamed from the phone in this cut (the hub has no route for it). Its name is the one it paired with.

## Left to the builder

- The card's file and its pieces, following `companion/LAYOUT.md` (a page one tab opens goes in that tab's folder) and
  the words table the TV REMOTE card uses.
- How the hub tells a TV-only code from any other, and how it tells home from away, using what `server/src/api.ts`
  already has for both.
- Whether the card asks `/api/devices` for the daemons out of the game, or takes them from what YOUR DEVICES already
  holds.
- Tests: the new route and the narrowed code on the hub; on the app, whatever the project's own checks ask of a new
  card and its words.
