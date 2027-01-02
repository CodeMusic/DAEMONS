# DAEVO from away: the public API's first slice (C-880)

*Design, 2027-01-02. Every in-app and on-page word here is DRAFT.*

## Intent

A TV in another house pairs with the household's hub and plays its films with nothing installed but DAEVO: no
Tailscale, no VPN to clash with one already on the TV. It is also the first feature to leave the tailnet. The house
keeps using Tailscale for everything else; later features move to the same public name one at a time until Tailscale
can be retired.

The user, 2027-01-02: Tailscale "is a pain", a family member in another house sometimes runs a VPN on the TV, and
"the first use case for the api is for DaeVo -- then we gradually move more functionality to the api".

## Goals

1. A TV anywhere types one public name and a one-time code, and is paired.
2. That TV browses the library and plays a film over https, through the household's public entry point.
3. A keeper decides, per TV, whether it may watch from away. Off unless chosen.
4. The public name opens DAEVO's TV doors and nothing else.
5. A household's public side is three settings and any reverse proxy with a certificate, so it stays simple when
   daemons-server later serves films ("install it, choose what to serve").

## Non-goals

- Moving any other feature off the tailnet (the phone app, THE MESH, the hub's other sites).
- Accounts, sign-up or the public exchange (C-278).
- Installing anything on the public entry machine beyond a proxy rule. In this house it is an older Intel Mac mini that
  only proxies; it stays that way.
- Moving film serving from the mesh node (`hub/mesh.sh`, `server/src/machine/mesh_worker_main.ts`) into daemons-server.
- Re-encoding, HLS or MKV. What plays at home is what plays away.
- A TV that roams between home and away addresses on its own.

## Anti-goals

- Anything on the public name that answers without a TV's key, other than redeeming a pairing code and the daemons'
  pictures (`/art/`, which hold no household data and are already open on THE ENGINE ROOM's name).
- A film, its title or the library visible to an unpaired visitor.
- Film bytes passing through the hub (one core).
- A keeper's action (make a code, forget a TV, offer a folder) possible from outside.

## Constraints

- The public entry point is the Mac mini's Apache, which already serves `*.daemons.codemusic.ca` under one Let's
  Encrypt certificate and proxies into the house (C-408). DNS is at WHC; the user adds the CNAME.
- From inside the house the public names do not answer (no NAT loopback, C-709). A TV at home keeps its home address.
- Measured 2027-01-02: home upload about 167 Mb/s; the Mac mini reaches the film machine's port in 15 ms.
- The hub already treats a request that names a public host and carries `X-Forwarded-For` as THE OUTSIDE WORLD
  (`PUBLIC_ADMIN_HOSTS`, `PUBLIC_HOARD_HOSTS` in `server/src/api.ts`). This follows that pattern.
- Public repositories: nothing personal, no key. Tests and samples use invented names only.
- Apple refuses plain http to a numbered address unless arbitrary loads are allowed (C-877). An https name needs no
  exception.

## Approaches

| | How | Why / why not |
|---|---|---|
| **A. The proxy does both (chosen, the user 2027-01-02)** | One public name. The proxy sends `/api/daevo/` to the hub and `/v/<machine>/` to the machine holding the film, over the home network. | The pattern every public name here uses; film bytes never touch the hub; nothing new installed. Cost: one proxy line per media machine. |
| B. Everything through the hub | The proxy knows only the hub, which relays film bytes. | No proxy change for a new machine, but the heaviest traffic lands on the weakest machine. |
| C. Tailscale Funnel | A public address from Tailscale. | Keeps the dependency this work starts to remove, and caps speed. |

## The design

### The name

`api.daemons.codemusic.ca`, one name for the API and for film bytes. The hub learns its public names from
`DAEVO_PUBLIC_HOSTS` (comma list; default that name, as the other two public-host settings default theirs).

### The hub: what the public name opens

A request is *away* when its Host is one of `DAEVO_PUBLIC_HOSTS` and it carries `X-Forwarded-For`. The rule only
narrows, as `publicAdminHost`'s does: a forged header gains nothing.

An away request gets:

| Door | Away |
|---|---|
| Redeem a TV pairing code: `POST /api/pair` with `only: "tv"`, the path the TV uses today. Any other pairing is refused | yes, under the limits below |
| `GET /art/...`, the daemons' pictures on the sofa | yes, no key, as today |
| `GET /api/daevo/library`, `POST /api/daevo/play`, and every other route the TV app calls today (the builder lists them from `DaevoCore`'s `Hub.swift`; party, members, ratings, watching and rate among them) | only with a TV's key, and only if that TV may watch from away |
| Keeper doors: `tvs`, `tvs/code`, `tvs/forget`, `tvs/away`, `library/offer`, `library/forget`, `library/held` | never |
| Every other path on the hub | 404 |

A phone's or a board's key opens nothing here. Only a TV's key does.

### Pairing from away

- A keeper makes a TV code at home as today. `POST /api/daevo/tvs/code` takes `away: true`; the PLACES card's DAEVO
  section gets a second button, **CODE FOR A TV AWAY FROM HOME**. A code is one use and keeps its present life.
- Redeemed through the public name, only an away code works. A home code typed from outside is refused as a wrong
  code is: the answer never says which.
- A TV paired with an away code starts with MAY WATCH FROM AWAY on. That is the keeper's choice, made when they chose
  the button.
- A TV that pairs again takes its switch from the code it used: an away code turns it on, a home code turns it off.
  That is also how a TV moves house.
- Limits: ten wrong tries an hour from one client address (the first address in `X-Forwarded-For`) and that address
  is refused pairing for the rest of the hour, 429 with no detail. The hub's present pause after misses (`PAIR_MISSES`)
  stays as it is, on top. No limit is counted against a code: a wrong guess names no code, and a count there would let
  a stranger cancel a keeper's code.

### MAY WATCH FROM AWAY

- A flag on each TV, default off, shown as a switch beside the TV on the PLACES card. `POST /api/daevo/tvs/away`
  `{ device, away }`, a keeper's door, home only. `GET /api/daevo/tvs` carries it.
- A TV without it, asking from away, gets 403 `{ error: "home only" }` on every door. The TV says:
  *"This TV may watch only at home. A keeper can change that on PLACES."*
- Turning it off stops new away tickets at once and ends the ones it holds. A film already playing may run up to ten
  minutes more, because a film's machine trusts a good ticket that long before asking the hub again.

### Films from away

- `POST /api/daevo/play` from away returns `https://<public host>/v/<machine>/<ticket>`, one URL. `<machine>` is the
  holding node's mesh name, lower case, letters digits and hyphens.
- The hub knows which machines the proxy fronts from `DAEVO_PUBLIC_MEDIA` (comma list of mesh names). A film held only
  on a machine not in the list is marked, in an away library, `plays: false, why: "home only"`; the TV says
  *"This one plays only at home."*
- The proxy strips `/<machine>` and passes `/v/<ticket>` to that machine's media port. The node still asks the hub
  what a ticket opens (`/api/mesh/ticket`). **One change on the node**: it asks the hub about only 30 unknown tickets
  a minute in all, so a stranger sending random tickets through the public name could make real films answer busy.
  Inside that total, one client address (the first in `X-Forwarded-For` when present, else the caller's own) gets at
  most 6 unknown tickets a minute.
- A ticket made for an away TV is marked away. It is the same 12 hours and eight a TV.

### Budgets on the public name

Per TV key: 120 API requests a minute. Per client address with no key: 30 a minute. Over it, 429. Film bytes are not
counted; the ticket is their gate.

### The TV app

- The address field takes a name. At pairing, a dotted name with no scheme is tried over https on 443 first and then
  today's http and port; the one that answered is what the TV keeps. A bare name, a numbered address, and any address
  a TV already holds stay on today's http and port, so an update breaks no paired TV.
- A ticket URL over https is accepted (today only http is).
- `home only` is its own case: today any 403 with a key reads as forgotten and sends the TV back to pairing.
- The two refusals above get their lines. Nothing else on the TV changes.
- `NSAllowsArbitraryLoads` stays for now, because a home TV still reaches numbered addresses over http. C-878 keeps
  that for later.

### The proxy (this house: the Mac mini's Apache)

A new `daemons-api.conf`, in the shape of `daemons-engine.conf` with these differences:

- No Basic password. A TV cannot carry it beside its key (C-709's loop).
- Only `/api/daevo/`, `/api/pair`, `/art/` (to the hub, Host preserved) and `/v/<machine>/` (to each media machine) are proxied. Everything
  else is 404 at the proxy, before the hub is asked.
- A film answer is passed through as it comes: no buffering, ranges untouched, a timeout long enough that a paused
  film's next range request is a new request and not a dropped one.
- The certificate lineage is expanded to the name (a dry run first).
- `site/status/sites.json` gets its row in the same change (T-885).

The Mac mini only copies encrypted bytes; nothing is decoded or re-encoded there. Whether a 2012 Intel machine carries
a 60 to 80 Mb/s stream over TLS without stalls is **not known** and is measured before this is called done (below).

### For any household

The DAEVO wiki gets one page, *Watching from away*: a public name, `DAEVO_PUBLIC_HOSTS`, `DAEVO_PUBLIC_MEDIA`, and two
proxy rules, shown for Apache and for Caddy. When daemons-server later serves films, only where the `/v/` rule points
changes.

## How it is proven

- Hub tests: the away rule; each door's row of the table; away and home codes; both pairing limits; the switch, and
  its turning off ending tickets; the away URL's shape; `home only` for an unfronted machine; the budgets.
- TV app tests: the address rule (name, bare name, numbered address, a name with a scheme already, a name with a port,
  a `.local` name that answers only on http, an address kept from before the update); an https ticket URL; `home only`.
- Through the real proxy, from inside the house with the name resolved to the Mac mini by hand (`curl --resolve`):
  an unpaired visitor gets 404 or 401 everywhere; a TV key with the switch off gets `home only`; with it on, the
  library, a ticket, and a film's first megabytes and a range from its middle.
- Throughput through the Mac mini: the largest sample clip fetched whole through the public name, its rate recorded
  beside the same fetch straight from the node. Under 50 Mb/s is reported to the user as a limit, with the fix (a
  lighter TLS path or a stronger entry machine) left as a question, not built.
- **Not provable from here**: a real TV on another network. The user's check, on cellular or at the other house.

## The user's part

- CNAME `api.daemons` to `codemusic.ca` at WHC.
- A yes before the Apache change on the Mac mini and before the hub is deployed.
- A TestFlight build with the app's half, and the away check.

## Left to the builder

- Where the limits' counters live and how they are forgotten (memory is enough; a restart may forget them).
- The smallest change that tells an away code from a home one.
- Whether `X-Forwarded-For`'s first address is trustworthy as written by this proxy, or the last hop must be used.
- The PLACES card's layout for the second button and the switch.
- Test names and file layout, following `server/src/daevo/` and the app's present tests.
