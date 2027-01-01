# DAEVO in the companion app Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A DAEVO card on the companion app's PLACES tab: each paired TV's sofa, who is watching, the household's people, and pairing a TV from the phone with a code that pairs only a TV.

**Architecture:** The hub gains one route (`POST /api/daevo/tvs/code`), a kind on pairing codes, and two small openings; everything else the card needs is already served. The card's decisions (who can be brought, where a daemon came from, what a refusal says, whether a TV has paired) are plain functions in `app/state/daevo.ts`, tested by the server's vitest as other app logic is; `app/screens/places/Daevo.tsx` only draws and asks.

**Tech Stack:** TypeScript. Hub: Node, vitest (`server/`). App: Expo, React Native, Tamagui (`app/`), checked with `npx tsc --noEmit` and `npx expo lint`.

**Spec:** `/Users/roverbyte/Projects/DAEMONS/docs/superpowers/specs/2027-01-01-daevo-companion-screen-design.md`

**Where:** the worktree `/Users/roverbyte/Projects/daemons-companion/.claude/worktrees/c870`, branch `lane/app/C-870`. Its `server/node_modules` and `app/node_modules` are links to the main checkout's: install nothing, and never run `npm ci` or `npm install`.

## Global Constraints

- The repository is public: nothing personal, no key, no real name of a person or a film. Test names are invented (Ada, Bea, Den).
- DAEMONS is said DAY-mons: never write the frightening word it is mistaken for, anywhere.
- Every word a person reads is a DRAFT: end its line with `// DRAFT`.
- No em dashes in any word a person reads. In code comments follow the file's own style.
- Code comments are short, cite `C-870`, and say only what a future reader needs.
- Put code where `LAYOUT.md` says; a new file named in a `LAYOUT.md` row is added to that row in the same commit (`server/test/layout.test.ts` checks).
- Files that reach the phone's bundle (`server/src/daevo/party.ts`, `tvs.ts`) import nothing from `node:`. `server/src/daevo/http.ts` is the hub's only.
- Never weaken a test to make it pass. The one test this plan reverses is named in Task 1.
- A code made by the new route pairs a TV and nothing else; the route answers at home (the home network and the tailnet) only, never through the relay or from outside.
- On this machine: at most six jobs at once, no installs, no servers left running, no launch agents.
- Commit by path, with the trailer `Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>`. Do not push.

## Review Focus

1. A TV-only code sent back as a phone's (no `only`, or `think`, `body`): refused with the wrong-code words, and the code still pairs a TV afterwards. (Task 1)
2. The code asked for through the relay or from outside with a paired phone's key: 403 in words, and no code made. (Task 1)
3. The same TV pairing again while its code is showing: the TV list grows no longer, and the card must still see it. (Task 2)
4. A daemon on another TV's sofa, or hosted by a device, brought over: the card says where it came from. (Task 2)
5. A save the hub cannot read: "Bring one" says so, and never says nobody is out of the game. (Tasks 1 and 2)

---

### Task 1: The hub: a TV-only code, asked for at home

**Files:**
- Modify: `server/src/api.ts` (class `Pairing`, about line 1319; `POST /api/pair/code` and `POST /api/pair`, about line 3079; the `daevoApi` call, about line 3029)
- Modify: `server/src/daevo/http.ts`
- Modify: `docs/DAEVO.md` (the routes' list)
- Test: `server/test/pairing.test.ts`, `server/test/daevo_pair.test.ts`, `server/test/daevo_http.test.ts`

**Interfaces:**
- Produces, in `api.ts`: `Pairing.start(now = Date.now(), only: "tv" | null = null): string` and `Pairing.take(code: unknown, who = "", now = Date.now(), as: "tv" | null = null): boolean`. A code started with `only: "tv"` is taken only with `as: "tv"`; taken any other way it answers false, counts as a wrong try for `who`, and stays alive. A code started with `only: null` is taken by anything, as today.
- Produces, in `http.ts`: `Daevo` gains `home: boolean` (the request is neither relayed nor from outside) and `tvCode: () => { code: string; minutes: number; lan: unknown }`.
- Produces, over HTTP:
  - `POST /api/daevo/tvs/code` answers 200 `{ code, minutes, lan }`, the same shape `POST /api/pair/code` answers. 403 `"a TV's key shows no code"` for a TV's key; 403 `"a TV is paired at home, on the home network or the tailnet"` when `!D.home`. Both `// DRAFT`.
  - `GET /api/daevo/tvs` and `POST /api/daevo/tvs/forget` are refused only to a TV's key: the hub's own machine, with no key, is now answered.
  - `GET /api/daevo/party` adds `readable: boolean`: false when the save cannot be read (`D.away()` is null).

- [ ] **Step 1: Write the failing tests**

In `pairing.test.ts`:

```ts
it("a TV's code pairs only a TV, and a wrong kind of try does not spend it (C-870)", () => {
  const p = new Pairing(), code = p.start(0, "tv");
  expect(p.take(code, "10.0.0.5", 1000)).toBe(false);
  expect(p.take(code, "10.0.0.5", 2000, "tv")).toBe(true);
  expect(p.take(code, "10.0.0.5", 3000, "tv")).toBe(false);   // used once
});
it("counts a wrong kind of try as a wrong try (C-870)", () => {
  const p = new Pairing(), code = p.start(0, "tv");
  for (let i = 0; i < 5; i++) expect(p.take(code, "10.0.0.9", 1000 + i)).toBe(false);
  expect(p.take(code, "10.0.0.9", 2000, "tv")).toBe(false);   // that address is paused
  expect(p.take(code, "10.0.0.7", 3000, "tv")).toBe(true);    // another is not
});
it("a code of no kind still pairs a TV (C-870)", () => {
  const p = new Pairing();
  expect(p.take(p.start(0), "x", 1000, "tv")).toBe(true);
});
```

In `daevo_pair.test.ts`, using its own `call`, `PHONE`, `relaySecret` and outside helper (give the outside helper a method and a body if it has none):

```ts
describe("a TV's code, asked for by a phone (C-870)", () => {
  const tvCode = async () => (await call("POST", "/api/daevo/tvs/code", PHONE)).body;
  it("answers a code, its minutes and the address", async () => {
    const b = await tvCode();
    expect(b.code).toMatch(/^\d{6}$/);
    expect(b.minutes).toBe(10);
    expect(b.lan).toHaveProperty("port");
  });
  it("pairs a TV, and nothing else", async () => {
    const { code } = await tvCode();
    const asPhone = await call("POST", "/api/pair", null, { code, name: "Not a TV" });
    expect(asPhone.status).toBe(403);
    expect(asPhone.body.error).toBe("that code is not right, or has run out -- show a new one on the site");
    expect((await call("POST", "/api/pair", null, { code, name: "Thinker", only: "think" })).status).toBe(403);
    expect((await call("POST", "/api/pair", null, { code, name: "Den", only: "tv", device: "tv-870" })).status).toBe(200);
  });
  it("is not given to a TV's key, through the relay, or outside", async () => {
    const tvKey = await pairTv("tv-871");
    expect((await call("POST", "/api/daevo/tvs/code", tvKey)).status).toBe(403);
    const relayed = await call("POST", "/api/daevo/tvs/code", PHONE, {}, { "x-companion-relay": relaySecret(store) });
    expect(relayed.status).toBe(403);
    expect(relayed.body.code).toBeUndefined();
    expect(await postFromOutside("/api/daevo/tvs/code", PHONE)).toBe(403);   // the outside helper, as a POST
  });
});
```

In `daevo_http.test.ts`: the existing assertion that `GET /api/daevo/tvs` with no key answers 403 is **reversed** (the user's ruling in the spec: the hub's own machine gets the whole card). Replace it with:

```ts
const own = await call("GET", "/api/daevo/tvs", null);      // C-870: the hub's own machine
expect(own.status).toBe(200);
expect(own.body.tvs.map((t: any) => t.device)).toContain("tv-1");
```

and add, beside the tests of `GET /api/daevo/party`:

```ts
it("says whether the save could be read (C-870)", async () => {
  expect((await call("GET", "/api/daevo/party?tv=tv-1", PHONE)).body.readable).toBe(true);
});
```

plus one test in the style of that file's existing unreadable-save test (it has one: find it by "cannot be read" or by a save path that does not exist) asserting `readable` is `false` there.

- [ ] **Step 2: Run them and see them fail**

Run: `cd server && npx vitest run test/pairing.test.ts test/daevo_pair.test.ts test/daevo_http.test.ts`
Expected: the new tests FAIL (no such route, `take` ignores a kind, `readable` undefined); every older test passes.

- [ ] **Step 3: Give a code its kind**

In `Pairing`, keep each code's kind beside its time (`Map<string, { until: number; only: "tv" | null }>`), and the two signatures above. The wrong-kind branch records a miss for `who` (when `who` is not this machine) and leaves the code in the map.

- [ ] **Step 4: Pair with the kind, and serve the code**

In `api.ts`: one local function makes the answer both code routes send, `pairCode(only: "tv" | null)`, so the shape is written once. `POST /api/pair` passes `b.only === "tv" ? "tv" : null` as `take`'s fourth argument, changing nothing else. The `daevoApi` call passes `home: !outside && !relayed` and `tvCode: () => pairCode("tv")`.

In `http.ts`: the new route inside the existing `tvs` block; that block's refusal becomes `if (D.tv)`; `readable: away !== null` in `GET party`'s answer. Update the file's head comment and `docs/DAEVO.md` to say who may ask for what.

- [ ] **Step 5: Run the hub's whole suite**

Run: `cd server && npx vitest run && npx tsc --noEmit`
Expected: all pass, exit 0.

- [ ] **Step 6: Commit**

```bash
git add -- server/src/api.ts server/src/daevo/http.ts docs/DAEVO.md server/test/pairing.test.ts server/test/daevo_pair.test.ts server/test/daevo_http.test.ts
git commit -m "C-870: a TV's own pairing code, asked for at home" -- server/src/api.ts server/src/daevo/http.ts docs/DAEVO.md server/test/pairing.test.ts server/test/daevo_pair.test.ts server/test/daevo_http.test.ts
```

---

### Task 2: The card's decisions, as plain code

**Files:**
- Create: `app/state/daevo.ts`
- Modify: `LAYOUT.md` (the `state/` row names the new file)
- Test: `server/test/daevo_card.test.ts`

`app/state/daevo.ts` imports types only (`Carried`, `DeviceRow` from `./types`), and nothing from React, React Native or `../platform`, so vitest can load it. Other tests in `server/test/` already import files under `app/state/` (for example `chatroom.test.ts`): import it the same way.

**Interfaces:**
- Consumes: the hub's answers from Task 1 and `docs/DAEVO.md`.
- Produces (exact names, used by Task 3):

```ts
export type DaevoTv = { device: string; name: string; added: number };
export type Shown = { personality: number; name: string | null; species: number | null; art: string | null };
export type Sofa = { party: { lead: number | null; daemons: number[] }; most: number; shown: Shown[]; readable: boolean };
export type Person = { id: string; name: string };
export type Bring = { personality: number; name: string; from: string | null; label: string };

/** every daemon out of the game that is not on this TV's sofa, in `away`'s order */
export function bringable(tv: string, away: Carried[], devices: DeviceRow[], tvs: DaevoTv[], sofas: Record<string, Sofa>,
                          deviceName: (d: DeviceRow) => string): Bring[];
/** what the card says after a move that took a daemon from somewhere; null when it came from nowhere */
export function movedLine(name: string, from: string | null): string | null;
/** the sentence for one of the hub's bare refusals; any other text comes back as it was */
export function refusalWords(error: string): string;
/** the TV that paired since `before` was read: one not in it, or one whose `added` moved */
export function pairedSince(before: DaevoTv[], now: DaevoTv[]): DaevoTv | null;
export const DAEVO_WORDS: { ... };   // every word the card shows, each line // DRAFT
```

- `Bring.name` is the daemon's nickname, or its name when it has none. `from` is the hosting device's name as `deviceName` gives it, or another TV's name followed by `'s sofa` (for example `Den's sofa`), or null. A daemon both hosted and on another sofa cannot happen (the hub keeps it in one place); if the data says both, the sofa wins.
- `label` is `name` alone when `from` is null, `"ROOK, in the Cardputer"` for a device, `"ROOK, on Den's sofa"` for another TV. // DRAFT
- `movedLine("ROOK", "the Cardputer")` is `"ROOK left the Cardputer for the sofa."`; for another TV, `"ROOK left Den's sofa for this one."`. // DRAFT
- `refusalWords` knows `full`, `home`, `taken`, `name`, `not here`, `tv`:
  - `full`: "The sofa holds six. Call one back first."
  - `home`: "That daemon is in the game. SEND it from the party, then SYNC."
  - `taken`: "Someone in the house already has that name."
  - `name`: "A name needs a letter or a figure."
  - `not here`: "That is not here any more. Refresh, and look again."
  - `tv`: "That TV is not paired with this hub any more."
- `DAEVO_WORDS` holds at least: `head: "DAEVO"`, `about: "The daemons you bring to a TV watch with you."`, `sofa: "On the sofa"`, `leads: "leads"`, `count: (n, most) => \`${n} of ${most}\``, `bring: "Bring one"`, `full: "Six is the most a sofa holds."`, `unread: "The hub cannot read the game just now, so nobody can be brought."`, `noneOut`: the sentence YOUR DEVICES uses for one device (`"SEND a daemon from the party in the game and SYNC: it can come to the sofa."`), `makeLead: "Make it lead"`, `callBack: "Call it back"`, `watching: "Watching"`, `forget: "Forget this TV"`, `forgetSure: "Tap again to forget it"`, `pair: "Pair a TV"`, `pairHow: (address) => ...` (open DAEVO on the TV, type this address and this code), `pairMinutes: (m) => ...`, `pairAway: "A TV is paired at home."`, `pairNone: "No TV is paired yet."`, `household: "THE HOUSEHOLD"`, `addPerson: "Add a person"`, `personHint: "Their name"`, `rename: "Rename"`, `save: "Save"`, `remove: "Remove"`, `removeSure: "Tap again to remove them"`, `thisPhone: "This phone is"`, `nobody: "Nobody"`, `refresh: "Refresh"`, `paired: (when) => ...`. Each `// DRAFT`.

- [ ] **Step 1: Write the failing tests** in `server/test/daevo_card.test.ts`

```ts
const away = [
  { personality: 101, slot: 0, species: 1, nickname: "EMBER", name: "EMBERLING", level: 5 },
  { personality: 102, slot: 1, species: 2, nickname: "", name: "MOSSBACK", level: 5 },
  { personality: 103, slot: 2, species: 3, nickname: "ROOK", name: "ROOKLET", level: 5 },
  { personality: 104, slot: 3, species: 4, nickname: "PIP", name: "PIPKIN", level: 5 },
];
const device = (id: string, daemon: any) => ({ id, kind: "cardputer", via: "wifi", lastSeen: "", here: true, firmware: null, battery: null, daemon }) as any;
const tvs = [{ device: "tv-1", name: "Living room", added: 10 }, { device: "tv-2", name: "Den", added: 20 }];
const sofa = (daemons: number[], readable = true) => ({ party: { lead: daemons[0] ?? null, daemons }, most: 6, shown: [], readable });
const sofas = { "tv-1": sofa([101]), "tv-2": sofa([104]) };
const nameOf = () => "the Cardputer";

it("offers every daemon out of the game that is not on this sofa, saying where each is", () => {
  expect(bringable("tv-1", away, [device("card-1", away[2])], tvs, sofas, nameOf)).toEqual([
    { personality: 102, name: "MOSSBACK", from: null, label: "MOSSBACK" },
    { personality: 103, name: "ROOK", from: "the Cardputer", label: "ROOK, in the Cardputer" },
    { personality: 104, name: "PIP", from: "Den's sofa", label: "PIP, on Den's sofa" },
  ]);
});
it("offers nobody when all are on this sofa, or none is out", () => {
  expect(bringable("tv-1", away.slice(0, 1), [], tvs, sofas, nameOf)).toEqual([]);
  expect(bringable("tv-1", [], [], tvs, sofas, nameOf)).toEqual([]);
});
it("reads a TV with no sofa yet as an empty one", () => {
  expect(bringable("tv-3", away, [], tvs, {}, nameOf)).toHaveLength(4);
});
it("says where a daemon came from, and nothing when it came from nowhere", () => {
  expect(movedLine("ROOK", "the Cardputer")).toBe("ROOK left the Cardputer for the sofa.");
  expect(movedLine("PIP", "Den's sofa")).toBe("PIP left Den's sofa for this one.");
  expect(movedLine("MOSSBACK", null)).toBeNull();
});
it("gives each of the hub's bare refusals a sentence, and leaves other words alone", () => {
  for (const bare of ["full", "home", "taken", "name", "not here", "tv"]) {
    expect(refusalWords(bare)).not.toBe(bare);
    expect(refusalWords(bare)).toMatch(/[.]$/);
  }
  expect(refusalWords("only a phone or the hub names people")).toBe("only a phone or the hub names people");
  expect(refusalWords("toString")).toBe("toString");
});
it("sees a new TV, and the same TV pairing again", () => {
  expect(pairedSince(tvs, tvs)).toBeNull();
  expect(pairedSince(tvs, [...tvs, { device: "tv-3", name: "Attic", added: 30 }])?.device).toBe("tv-3");
  expect(pairedSince(tvs, [tvs[0], { ...tvs[1], added: 99 }])?.device).toBe("tv-2");
  expect(pairedSince(tvs, [tvs[0]])).toBeNull();            // one forgotten meanwhile is not a pairing
  expect(pairedSince([], [])).toBeNull();
});
it("keeps its words free of the long dash", () => {
  const all = JSON.stringify(DAEVO_WORDS, (_k, v) => typeof v === "function" ? v("x", "y") : v);
  expect(all).not.toContain("\u2014");
});
```

- [ ] **Step 2: Run and see them fail**

Run: `cd server && npx vitest run test/daevo_card.test.ts`
Expected: FAIL, the module does not exist.

- [ ] **Step 3: Write `app/state/daevo.ts`** to the interfaces above. `refusalWords` looks its table up with `Object.hasOwn`.

- [ ] **Step 4: Run, and the layout test**

Run: `cd server && npx vitest run test/daevo_card.test.ts test/layout.test.ts && cd ../app && npx tsc --noEmit`
Expected: all pass, exit 0.

- [ ] **Step 5: Commit**

```bash
git add -- app/state/daevo.ts server/test/daevo_card.test.ts LAYOUT.md
git commit -m "C-870: what the DAEVO card decides, as plain code" -- app/state/daevo.ts server/test/daevo_card.test.ts LAYOUT.md
```

---

### Task 3: The card on PLACES

**Files:**
- Create: `app/screens/places/Daevo.tsx`
- Modify: `app/screens/places/Places.tsx` (the card goes after `<DeviceScreen/>` and before `<GlassCard/>`)
- Modify: `app/screens/places/Tv.tsx` (`TV_WORDS.head` becomes `"TV REMOTE"`, nothing else)
- Modify: `LAYOUT.md` if its `screens/` row names the pages of `places/`; `docs/DAEVO.md` gains a short section, "In the companion app", saying what the card does

**Interfaces:**
- Consumes from Task 2: everything `app/state/daevo.ts` exports, by the names there.
- Consumes from the app: `apiLive<T>(path, body?)` (a body makes it a POST), `ALONE`, `SITE_HOME`, `KEYED`, `isAway()` from `app/platform/net`; `Action`, `Card`, `Choice`, `Eyebrow`, `Small` from `app/shared/ui/ui`; `Input`, `Text`, `XStack`, `YStack` from `app/shared/pad/controls`. `Tv.tsx` in the same folder is the pattern for a card that loads, shows an error with a retry, names things in place and asks twice before removing.
- Consumes from the hub: `GET /api/daevo/tvs`; `GET /api/daevo/party?tv=`; `POST /api/daevo/party?tv=` `{op, personality}` answering `{party}`; `GET /api/daevo/members?tv=` answering `{members, watching, me}`; `POST /api/daevo/members` `{op: add|rename|remove|me, ...}`; `POST /api/daevo/watching?tv=` `{members}`; `POST /api/daevo/tvs/forget` `{device}`; `POST /api/daevo/tvs/code`; `GET /api/devices` answering `{devices, away}`.
- Produces: `export function DaevoCard({ ink }: { ink: string })`.

What it does (the spec's "The card" and "Pairing a TV from the phone" are the requirements; these are the decisions the spec leaves):

- It draws nothing when `ALONE` (a phone hosting alone has no hub).
- On mount it reads the TVs, `/api/devices`, each TV's party and members, together. It reads again after every change and when Refresh is pressed. It never polls, except below.
- After any change that posts, it re-reads that TV's party and `/api/devices`, since the move may have emptied a device or another sofa.
- A bring remembers `Bring.from` before it posts; on success it shows `movedLine(...)` under that TV's "Bring one" row, and clears it on the next change on the card.
- A tapped daemon on the sofa shows `makeLead` (not for the lead) and `callBack` under the row; tapping it again closes them.
- "Bring one" shows `unread` when `sofa.readable` is false, `full` when the sofa has `most`, `noneOut` when `bringable(...)` is empty, and otherwise one chip a `Bring`, by its `label`.
- Watching is hidden while no person is named; a tap posts the whole new list.
- `thisPhone` is shown only when `KEYED` (the hub's own site has no phone's key), with `nobody` posting `{op: "me", id: null}`.
- Pair a TV: dimmed with `pairAway` when `isAway()`. Otherwise it posts for a code, keeps the TV list as it was then, shows the code at a large size with the address from `lan` (its tailnet name when there is one, else its address and port) and the minutes, and reads the TV list every 4 seconds until `pairedSince(before, now)` answers a TV or the minutes run out; either way it stops asking, and it stops when the card leaves the screen.
- Every failure is shown under the row it came from, through `refusalWords((e as Error).message)`, and what was shown stays.
- Names are at most 24 characters in the box; the hub has the last word.

- [ ] **Step 1: Write `Daevo.tsx`**, with small row components in the same file (one TV's block, the household), as `Tv.tsx` keeps `TvRow`. Every word comes from `DAEVO_WORDS`; a word the card needs that is not there is added there with `// DRAFT`.

- [ ] **Step 2: Put it on PLACES and rename the old card's heading**

- [ ] **Step 3: Check it**

Run: `cd app && npx tsc --noEmit && npx expo lint`
Expected: exit 0, and no new lint warning in the files this task touched.

Run: `cd server && npx vitest run test/layout.test.ts test/daevo_card.test.ts`
Expected: pass.

- [ ] **Step 4: Commit**

```bash
git add -- app/screens/places/Daevo.tsx app/screens/places/Places.tsx app/screens/places/Tv.tsx app/state/daevo.ts LAYOUT.md docs/DAEVO.md
git commit -m "C-870: the DAEVO card on PLACES" -- app/screens/places/Daevo.tsx app/screens/places/Places.tsx app/screens/places/Tv.tsx app/state/daevo.ts LAYOUT.md docs/DAEVO.md
```

---

## After the tasks

The controller, not a task: run the hub's whole suite once more; start a scratch hub from the worktree on a spare port with a copy of a synthetic save, open the app's site against it, pair a made-up TV by the code the card shows, bring a daemon, name two people, and take pictures at phone and desktop widths; stop what was started, by PID.
