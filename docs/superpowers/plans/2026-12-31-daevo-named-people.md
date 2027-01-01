# DAEVO Named People Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A person who watches and rates on DAEVO is someone the family named, not a paired phone's key.

**Architecture:** A new hub-only file keeps the family's named people in its own table and lets a paired phone say which of them it is. DAEVO's routes, watching and ratings take a person's id where they took a phone's key. Nothing else in the hub changes.

**Tech Stack:** TypeScript on Node 22, SQLite through the companion's `Store`, vitest.

**Spec:** `docs/superpowers/specs/2026-12-31-daevo-design.md` (DAEMONS repository), sections "The kinds of hearth, and the household" and "Answered by the user after the hub's first plan".

**Ticket:** C-860. **Repository:** `daemons-companion`. **Base:** branch `lane/app/C-860` (draft pull request 114), or `main` once that has merged. Work in a worktree; never in the checkout the services read.

## Global Constraints

- A profile is a named person. Browsers, nodes and boards never appear as people.
- Ratings survive a phone's re-pairing: a rating's `member` is a person's id, never a key.
- Any TV or phone of the family may rate as any person and read anyone's ratings. Do not add a check that stops this.
- Removing a person never deletes a rating.
- `server/src/daevo/party.ts` and `tvs.ts` reach the phone's bundle: they import nothing from `node:` and nothing from `people.ts`, `taste.ts` or `http.ts`.
- Every new file in `server/src` starts with the `// BRAIN: none -- <reason>` line the layout test asks for, as `taste.ts` does. `LAYOUT.md`'s `src/daevo/` row names each new file, in the same commit.
- Every word a person could read is DRAFT, marked `// DRAFT` on its line as the folder does.
- Never write the frightening word DAEMONS is mistaken for. Nothing personal, no key.
- Tests: `cd server && npx vitest run test/<file>`; types: `npm run typecheck`. A full `npm test` needs `app/node_modules`: link `/Users/roverbyte/Projects/daemons-companion/app/node_modules` into the worktree's `app/`, run, remove the link.
- Commit by path, title starting `C-860: `, trailer `Co-Authored-By: Claude <noreply@anthropic.com>`. No push.

## Review Focus

- Two names that differ only in case or outer spaces ("Ada", " ada ") are one name: the second is refused.
- A removed person still stored in a TV's watching list is not answered as watching, and cannot be rated for.
- A name that is empty, only spaces, not a string, or 41 characters long is refused; 40 is taken.
- A TV's key that tries to add, rename or remove a person, or to say who it is, gets 403.
- Removing a person and adding the same name again makes a new person: the old ratings stay under the old id and are not handed to the new one.

---

### Task 1: The family's people

**Files:**
- Create: `server/src/daevo/people.ts`
- Test: `server/test/daevo_people.test.ts`
- Modify: `LAYOUT.md` (the `src/daevo/` row)

**Interfaces:**
- Consumes: `Store` from `server/src/shared/store.js` (`db`, `now()`, `together(fn)` which cannot nest).
- Produces:

```ts
export const PEOPLE_MOST = 12, NAME_MOST = 40;
export type Person = { id: string; name: string };
export class People {
  constructor(store: Store);
  list(): Person[];                              // those not removed, in the order they were added
  known(id: unknown): boolean;                   // a string id of someone not removed
  add(name: unknown): Person;                    // throws "name", "taken", "full"
  rename(id: unknown, name: unknown): Person;    // throws "not here", "name", "taken"
  remove(id: unknown): void;                     // throws "not here"; marks removed, keeps the row
  claim(personKey: string, id: string | null): void;   // throws "not here"; null lets go
  mine(personKey: string): string | null;        // null when none, or when the one claimed was removed
}
```

An id is `p` followed by 12 lowercase hex characters from `randomBytes`. Tables: `daevo_people(id TEXT PRIMARY KEY, name TEXT NOT NULL, added INTEGER NOT NULL, gone INTEGER)` and `daevo_people_keys(person_key TEXT PRIMARY KEY, id TEXT NOT NULL)`, made in the constructor with `CREATE TABLE IF NOT EXISTS`. A name is trimmed before it is kept. "taken" compares trimmed names without case, among people not removed; renaming someone to their own name in another case is allowed.

- [ ] **Step 1: Write the failing tests**

```ts
import { describe, expect, it } from "vitest";
import { NAME_MOST, PEOPLE_MOST, People } from "../src/daevo/people.js";
import { Store } from "../src/shared/db.js";

const fresh = () => new People(new Store(":memory:"));

describe("DAEVO's people", () => {
  it("names a person and lists them in the order added", () => {
    const P = fresh(), ada = P.add("  Ada "), bea = P.add("Bea");
    expect(ada).toEqual({ id: expect.stringMatching(/^p[0-9a-f]{12}$/), name: "Ada" });
    expect(P.list()).toEqual([ada, bea]);
    expect(P.known(ada.id)).toBe(true);
    expect(P.known("k0123456789ab")).toBe(false);
    expect(P.known(7)).toBe(false);
  });
  it("refuses a name that is not one, and one already taken", () => {
    const P = fresh(); P.add("Ada");
    for (const bad of ["", "   ", 7, null, "x".repeat(NAME_MOST + 1)]) expect(() => P.add(bad)).toThrow("name");
    expect(P.add("x".repeat(NAME_MOST)).name).toHaveLength(NAME_MOST);
    expect(() => P.add(" ada ")).toThrow("taken");
  });
  it("is full at twelve", () => {
    const P = fresh();
    for (let i = 0; i < PEOPLE_MOST; i++) P.add(`P${i}`);
    expect(() => P.add("one more")).toThrow("full");
  });
  it("renames, and lets a person keep their own name in another case", () => {
    const P = fresh(), ada = P.add("Ada"); P.add("Bea");
    expect(P.rename(ada.id, "ADA")).toEqual({ id: ada.id, name: "ADA" });
    expect(() => P.rename(ada.id, "bea")).toThrow("taken");
    expect(() => P.rename("p000000000000", "Cy")).toThrow("not here");
  });
  it("removes a person without reusing them, and frees the name", () => {
    const P = fresh(), ada = P.add("Ada");
    P.remove(ada.id);
    expect(P.list()).toEqual([]);
    expect(P.known(ada.id)).toBe(false);
    expect(() => P.remove(ada.id)).toThrow("not here");
    expect(P.add("Ada").id).not.toBe(ada.id);
  });
  it("lets a phone say which person it is", () => {
    const P = fresh(), ada = P.add("Ada"), bea = P.add("Bea");
    expect(P.mine("k0123456789ab")).toBeNull();
    P.claim("k0123456789ab", ada.id);
    P.claim("k0123456789ab", bea.id);
    expect(P.mine("k0123456789ab")).toBe(bea.id);
    expect(() => P.claim("k0123456789ab", "p000000000000")).toThrow("not here");
    P.remove(bea.id);
    expect(P.mine("k0123456789ab")).toBeNull();
    P.claim("k0123456789ab", ada.id); P.claim("k0123456789ab", null);
    expect(P.mine("k0123456789ab")).toBeNull();
  });
  it("keeps its people across a second People on the same store", () => {
    const store = new Store(":memory:"), ada = new People(store).add("Ada");
    expect(new People(store).list()).toEqual([ada]);
  });
});
```

- [ ] **Step 2: Run them and see them fail**

Run: `cd server && npx vitest run test/daevo_people.test.ts`
Expected: FAIL, the module is not found.

- [ ] **Step 3: Write `server/src/daevo/people.ts`** to the interface above. Hub only; its header says so, as `taste.ts`'s does.

- [ ] **Step 4: Run the tests and the layout test**

Run: `cd server && npx vitest run test/daevo_people.test.ts test/layout.test.ts && npm run typecheck`
Expected: PASS, and no type errors. Add `people.ts` to `LAYOUT.md`'s `src/daevo/` row if the layout test or the row's wording asks.

- [ ] **Step 5: Commit**

```bash
git add -- server/src/daevo/people.ts server/test/daevo_people.test.ts LAYOUT.md
git commit -m "C-860: the family's named people" -- server/src/daevo/people.ts server/test/daevo_people.test.ts LAYOUT.md
```

---

### Task 2: DAEVO's routes take named people

**Files:**
- Modify: `server/src/daevo/http.ts`, `server/src/daevo/taste.ts`, `server/src/api.ts` (where the `DAEVO` object is built), `server/src/hoard/hoard.ts` (remove `members()` if nothing else calls it)
- Test: `server/test/daevo_http.test.ts`, `server/test/daevo_taste.test.ts`

**Interfaces:**
- Consumes: `People`, `Person` from Task 1.
- Produces: in `http.ts`, `Daevo.members` is replaced by `people: People`. In `taste.ts`, `forgetMember(id: string): void` removes that person from every TV's watching list and keeps every rating.

Routes, all under the gates `daevoApi` already has:

| Request | Who | Answer |
|---|---|---|
| `GET /api/daevo/members` | a TV, a phone, the hub's own machine | `{ members: Person[], watching: string[], me: string \| null }`. `watching` holds only ids that are known. `me` is the asking phone's person (`people.mine(c.who.key)`), and `null` for a TV or the hub's own machine. |
| `POST /api/daevo/members {op: "add", name}` | a phone, the hub's own machine | `{ member: Person }` |
| `POST /api/daevo/members {op: "rename", id, name}` | a phone, the hub's own machine | `{ member: Person }` |
| `POST /api/daevo/members {op: "remove", id}` | a phone, the hub's own machine | `{ ok: true }`; the person and their place in every watching list go in one `together` |
| `POST /api/daevo/members {op: "me", id}` (`id` a string or `null`) | a paired phone only | `{ me: string \| null }` |

A TV's key on any `POST /api/daevo/members` is 403. `op: "me"` without a paired phone's key (`c.key`) is 403. An `op` that is not one of the four, read with `Object.hasOwn`, is 400 `"op"`. Refusals: `"name"` 400, `"taken"` 409, `"full"` 409 (already there), `"not here"` 404 (already there). `known` for `/api/daevo/watching` and `/api/daevo/rate` becomes `(m) => D.people.known(m)`.

- [ ] **Step 1: Change the tests that exist, and add the new ones**

In `daevo_http.test.ts` the members are today `ADA = Hoard.keyOf(PHONE)` and `BEA`. Make them people: in `beforeAll`, after the server listens, `ADA = (await call("POST", "/api/daevo/members", PHONE, { op: "add", name: "Ada" })).body.member.id`, and `BEA` the same with `"Bea"`. Every existing assertion on `members` compares `{ id, name }`. Then add:

```ts
it("names people, and a phone says which it is", async () => {
  const cy = (await call("POST", "/api/daevo/members", PHONE, { op: "add", name: "Cy" })).body.member;
  expect((await call("POST", "/api/daevo/members", PHONE, { op: "add", name: " cy " })).status).toBe(409);
  expect((await call("POST", "/api/daevo/members", PHONE, { op: "rename", id: cy.id, name: "Cyd" })).body.member).toEqual({ id: cy.id, name: "Cyd" });
  expect((await call("POST", "/api/daevo/members", PHONE, { op: "me", id: cy.id })).body).toEqual({ me: cy.id });
  expect((await call("GET", "/api/daevo/members", PHONE)).body.me).toBe(cy.id);
  expect((await call("GET", "/api/daevo/members", OTHER)).body.me).toBeNull();
  expect((await call("POST", "/api/daevo/members", PHONE, { op: "constructor" })).status).toBe(400);
});
it("keeps a removed person's ratings, and no longer has them watching", async () => {
  const dee = (await call("POST", "/api/daevo/members", PHONE, { op: "add", name: "Dee" })).body.member;
  await call("POST", `/api/daevo/watching?tv=${tv}`, PHONE, { members: [ADA, dee.id] });
  await call("POST", "/api/daevo/rate", PHONE, { member: dee.id, title: "A Film", step: 2 });
  expect((await call("POST", "/api/daevo/members", PHONE, { op: "remove", id: dee.id })).body).toEqual({ ok: true });
  expect((await call("GET", `/api/daevo/members?tv=${tv}`, PHONE)).body.watching).toEqual([ADA]);
  expect((await call("POST", "/api/daevo/rate", PHONE, { member: dee.id, title: "A Film", step: 1 })).status).toBe(400);
  expect((await call("GET", `/api/daevo/ratings?member=${dee.id}`, PHONE)).body.ratings).toHaveLength(1);
});
it("a paired key is not a person", async () => {
  expect((await call("POST", "/api/daevo/rate", PHONE, { member: Hoard.keyOf(PHONE), title: "A Film", step: 1 })).status).toBe(400);
});
it("refuses a TV's key on every change to the people", async () => {
  const key = await pairTv("tv-people");
  for (const b of [{ op: "add", name: "Eve" }, { op: "rename", id: ADA, name: "Eve" }, { op: "remove", id: ADA }, { op: "me", id: ADA }])
    expect((await fromHome(() => call("POST", "/api/daevo/members", key, b))).status).toBe(403);
});
```

In `daevo_taste.test.ts` add:

```ts
it("takes a removed person out of every watching list and keeps their ratings", () => {
  const store = new Store(":memory:"), T = new Taste(store), all = () => true;
  T.setWatching("tv-1", ["a", "b"], all); T.setWatching("tv-2", ["b"], all);
  T.rate("b", "A Film", 3, null, all);
  T.forgetMember("b");
  expect(T.watching("tv-1")).toEqual(["a"]);
  expect(T.watching("tv-2")).toEqual([]);
  expect(T.ratings("b")).toHaveLength(1);
});
```

- [ ] **Step 2: Run them and see them fail**

Run: `cd server && npx vitest run test/daevo_http.test.ts test/daevo_taste.test.ts`
Expected: FAIL: `/api/daevo/members` has no POST, and `forgetMember` is not a function.

- [ ] **Step 3: Make the changes** in `taste.ts`, `http.ts` and `api.ts` to the table above; update `http.ts`'s header list of routes. If `Hoard.members()` now has no caller, remove it and any test of it.

- [ ] **Step 4: Run every DAEVO test, the layout test and the types**

Run: `cd server && npx vitest run test/daevo_pair.test.ts test/daevo_party.test.ts test/daevo_taste.test.ts test/daevo_http.test.ts test/daevo_people.test.ts test/layout.test.ts && npm run typecheck`
Expected: PASS, no type errors. Then the full `npm test` once (see Global Constraints).

- [ ] **Step 5: Commit**

```bash
git commit -m "C-860: DAEVO's people are the ones the family named" -- server/src/daevo/http.ts server/src/daevo/taste.ts server/src/api.ts server/src/hoard/hoard.ts server/test/daevo_http.test.ts server/test/daevo_taste.test.ts
```
