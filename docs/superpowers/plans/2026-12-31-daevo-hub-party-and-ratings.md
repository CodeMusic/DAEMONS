# DAEVO on the hub: the TV's key, the party, who is watching, ratings -- Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** The hub can pair an Apple TV with a key that opens only DAEVO's routes, hold a party of up to six daemons on that TV, say who is watching, and keep each member's ratings.

**Architecture:** A new hub-only domain folder, `server/src/daevo/`, in daemons-companion, mounted from `api.ts` the way `aether/http.ts` is. Its records live in its own SQLite tables and one JSON setting. It does not touch the video library or rewrapping: those wait on the Apple TV test and on where the films' program runs.

**Tech Stack:** TypeScript on Node, SQLite through the hub's `Store`, vitest.

**Spec:** `docs/superpowers/specs/2026-12-31-daevo-design.md` and `docs/superpowers/specs/2026-12-31-daevo-daemons-and-taste-design.md` (DAEMONS). Ticket C-860.

## Global Constraints

- Work in a git worktree of daemons-companion on branch `lane/app/C-860`. Its main checkout on roverbyteseer is read by a service and has another session's uncommitted edits: never build or edit there.
- Read `companion/LAYOUT.md` first. `daevo/` gets its row there in the same commit that creates the folder; `test/layout.test.ts` enforces it.
- `daevo/` is the hub's only: never imported by `core.ts` or `routes.ts`. Every file in it starts with a `// BRAIN: none -- <reason>` line of at most 120 characters.
- The TV holds at most **6** daemons. A rating is one of **seven steps, -3 to 3**, whole numbers.
- A daemon is on one device or in one party, never both.
- Every word a person could read is DRAFT. Never write the frightening word DAEMONS is taken for. No em dashes in public text.
- Commit by path. Run `npm test` and `npm run typecheck` in `server/` before each commit; both must pass.

## Review Focus

- A seventh daemon sent to a full party: refused with a plain reason, the party unchanged.
- A daemon added to a party while a handheld carries it: it leaves the handheld. The reverse too.
- A TV's device id asking the old carry route: it must not be auto-given a daemon (`carriedFor` does that for any valid device id today).
- A rating of 4, 0.5, or for a member the hub does not know: refused, nothing stored.
- A TV key used on any route outside `/api/daevo/`: refused.

---

### Task 1: A key for a TV

**Files:**
- Modify: `server/src/api.ts` (the `/api/pair` handler and the place a key is turned into its door; follow the `only: "body"` pattern and `BODY_DOOR`)
- Test: `server/test/daevo_pair.test.ts`

**Interfaces:**
- Produces: `POST /api/pair {code, name, only: "tv", device}` answers `{token, name}`; the key is kept in table `daevo_tvs(token, device, name, added)`. A request with that key has `c.device` set to its device id and may reach only paths starting `/api/daevo/`. Exported `DAEVO_DOOR: (path: string) => boolean`.

- [ ] **Step 1: Write the failing tests** in `daevo_pair.test.ts`, modelled on `test/aether.test.ts` (`new Store(":memory:")`, `makeServer`, `listen(0)`):
  - `pairs a TV with a code`: a code from `POST /api/pair/code` (asked with a phone's key), then `POST /api/pair {code, name: "Den", only: "tv", device: "tv-1"}` answers 200 with a `token`.
  - `a TV key opens only DAEVO`: with that token, `GET /api/daevo/party` is not 403; `GET /api/hoard/files` is 403.
  - `a used code is refused`: the same code a second time answers 4xx.
- [ ] **Step 2: Run** `npx vitest run test/daevo_pair.test.ts`. Expected: FAIL (unknown `only`, or 404).
- [ ] **Step 3: Implement** the `"tv"` kind beside `"body"`: the table, the lookup of a key, `DAEVO_DOOR`. Until Task 4, `/api/daevo/party` may answer `{party: []}` from a stub in `api.ts`.
- [ ] **Step 4: Run** the test file, then `npm test` and `npm run typecheck`. Expected: PASS.
- [ ] **Step 5: Commit** `git commit -m "C-860: a key for a TV, which opens only DAEVO" -- server/src/api.ts server/test/daevo_pair.test.ts`

### Task 2: The party

**Files:**
- Create: `server/src/daevo/party.ts`
- Modify: `server/src/damagotchi/carry.ts` (`assign`, `carriedFor`), `companion/LAYOUT.md`
- Test: `server/test/daevo_party.test.ts`

**Interfaces:**
- Consumes: `assign(store, deviceId, personality|null)` and `carriedFor` from `damagotchi/carry.ts`; `Store.getSetting/setSetting/together`.
- Produces:
  ```ts
  export const PARTY_MOST = 6;
  export type Party = { lead: string | null; daemons: string[] };          // personalities, in the order they came
  export function partyOf(store: Store, tv: string): Party;
  export function partyAdd(store: Store, tv: string, personality: string): Party;    // throws Error("full") at 6
  export function partyRemove(store: Store, tv: string, personality: string): Party; // a new lead is the next in order
  export function partyLead(store: Store, tv: string, personality: string): Party;   // throws Error("not here")
  export function partyHolding(store: Store, personality: string): string | null;    // the TV that has it
  ```
  Kept as JSON in the setting `daevo.party`, a `Record<tv, Party>`.

- [ ] **Step 1: Write the failing tests:**
  - `the first daemon leads`: `partyAdd(s, "tv-1", "a")` gives `{lead: "a", daemons: ["a"]}`.
  - `six, and no seventh`: six adds succeed; the seventh throws `"full"` and `partyOf` still has six.
  - `adding twice changes nothing`.
  - `a daemon leaves a handheld for the party`: after `assign(s, "watch-1", "a")` then `partyAdd(s, "tv-1", "a")`, `carriedFor` for `watch-1` no longer gives `"a"`.
  - `a daemon leaves the party for a handheld`: after `partyAdd` then `assign(s, "watch-1", "a")`, `partyOf(s, "tv-1").daemons` is empty and `lead` is `null`.
  - `removing the lead passes it on`: party `[a, b]`, remove `a`, lead is `b`.
  - `a TV is not handed a daemon by the old way`: `carriedFor(s, "tv-1", ...)` for a device id present in `daevo_tvs` gives none.
- [ ] **Step 2: Run** `npx vitest run test/daevo_party.test.ts`. Expected: FAIL, module not found.
- [ ] **Step 3: Implement** `party.ts`; in `carry.ts`, `assign` calls `partyRemove` for whichever TV holds that daemon, and `carriedFor` returns none for a TV's id. `partyAdd` calls `assign(store, holder, null)` for a handheld that carries it. Each change inside `store.together`.
- [ ] **Step 4: Add `daevo/`'s row to `LAYOUT.md`**: "DAEVO on the hub (C-860): the TV's party, who is watching and ratings; the hub's only".
- [ ] **Step 5: Run** `npm test` and `npm run typecheck`. Expected: PASS, `layout.test.ts` included.
- [ ] **Step 6: Commit** by path: `party.ts`, `carry.ts`, the test, `LAYOUT.md`.

### Task 3: Who is watching, and ratings

**Files:**
- Create: `server/src/daevo/taste.ts`
- Test: `server/test/daevo_taste.test.ts`

**Interfaces:**
- Consumes: `Store.db`, `Store.now()`.
- Produces:
  ```ts
  export type Step = -3 | -2 | -1 | 0 | 1 | 2 | 3;
  export type Rating = { member: string; title: string; step: Step; at: number; by: string | null };  // by: the daemon that asked
  export class Taste {
    constructor(store: Store);                       // CREATE TABLE IF NOT EXISTS daevo_ratings, daevo_watching
    watching(tv: string): string[];                  // members' keys
    setWatching(tv: string, members: string[], known: (m: string) => boolean): string[];   // throws Error("unknown member")
    rate(member: string, title: string, step: number, by: string | null, known: (m: string) => boolean): Rating;  // throws Error("step"), Error("unknown member")
    ratings(member: string): Rating[];               // newest first; one row a title, the latest
    history(member: string, title: string): Rating[]; // every rating ever given, oldest first
  }
  ```
  `title` is an opaque string; the library will give `hoard:<file id>`. Every rating is kept: a new one for the same title adds a row, it does not overwrite, because the taste map later shows the evidence.

- [ ] **Step 1: Write the failing tests:** `seven steps and no others` (-3 and 3 accepted; 4, -4, 0.5 and `"2"` throw `"step"` and store nothing); `an unknown member is refused`; `the latest rating wins in ratings(), and history() keeps both`; `watching is per TV` (two TVs, different members); `setWatching with an unknown member changes nothing`.
- [ ] **Step 2: Run** the file. Expected: FAIL, module not found.
- [ ] **Step 3: Implement** `Taste`.
- [ ] **Step 4: Run** `npm test` and `npm run typecheck`. Expected: PASS.
- [ ] **Step 5: Commit** by path.

### Task 4: DAEVO's routes

**Files:**
- Create: `server/src/daevo/http.ts`
- Modify: `server/src/api.ts` (mount it where `aetherApi` is mounted; remove Task 1's stub)
- Test: `server/test/daevo_http.test.ts`

**Interfaces:**
- Consumes: `Ctx` from `hoard/http.ts`; Task 2's functions; Task 3's `Taste`; `Hoard.who()` and its persons, to list members and to answer `known`.
- Produces: `isDaevoApi(path: string): boolean` and `daevoApi(D: {store: Store; taste: Taste; members: () => {key: string; name: string}[]}, req, res, c: Ctx): Promise<boolean>`, with:

  | Route | Body | Answers |
  |---|---|---|
  | `GET /api/daevo/party` | | `{party: Party, most: 6}` for `c.device` |
  | `POST /api/daevo/party` | `{op: "add"\|"remove"\|"lead", personality}` | `{party}`; `409 {error: "full"}`; `404 {error: "not here"}` |
  | `GET /api/daevo/members` | | `{members: [{key, name}], watching: string[]}` |
  | `POST /api/daevo/watching` | `{members: string[]}` | `{watching}`; `400 {error: "unknown member"}` |
  | `POST /api/daevo/rate` | `{member, title, step, by?}` | `{rating}`; `400 {error: "step"}` or `"unknown member"` |
  | `GET /api/daevo/ratings?member=` | | `{ratings: Rating[]}` |

  A phone's key may call the party routes with `?tv=<device id>`, so the companion can send a daemon to the TV. A TV's key uses its own device id and may not name another.

- [ ] **Step 1: Write the failing tests**, one a row above plus: `a TV cannot name another TV` (403); `a phone sends a daemon to the TV` (`POST /api/daevo/party?tv=tv-1` with a phone's key, then the TV's `GET` shows it); `a seventh is 409 and the party is unchanged`.
- [ ] **Step 2: Run** the file. Expected: FAIL.
- [ ] **Step 3: Implement** `http.ts` and mount it.
- [ ] **Step 4: Run** `npm test` and `npm run typecheck`. Expected: PASS.
- [ ] **Step 5: Commit** by path, then push the branch and open a draft pull request titled "C-860: DAEVO on the hub: the TV's key, the party, who is watching, ratings".

## Not in this plan

The video library, films read where they lie, rewrapping, the sounds, PICK, FOLLOW and HUNT, and all of the app. Each gets its own plan. The library and rewrap wait on two things: the Apple TV test, and where rewrapping runs. The code reader reported the hub is a small board; that is not checked yet. If it is so, rewrapping needs a program on the machine that holds the films, and an always-on program on roverbyteseer needs the user's word.
