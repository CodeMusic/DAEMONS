# DAEVO's people and ratings on PRAXIS Implementation Plan (C-863)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** DAEVO's named people and every rating live in a HOME space on PRAXIS, so THE VAULT's backup and a restore hold them.

**Architecture:** `People` and `Taste` (`server/src/daevo/`) keep their methods and read and write items in one HOME space of a form of its own, in the way `server/src/damagotchi/workingmemory.ts` and `server/src/lifemanagement/practice.ts` (`ensureSpace`, `spaceOf`) do. The two old tables' rows are moved once when the classes are made. Pairings, the sofa, who is watching, the TVs and the library stay in their tables.

**Tech Stack:** TypeScript on Node 22, `node:sqlite`, `@daemons/praxis` (pinned; do not change the pin), vitest.

**Spec:** `DAEMONS/docs/superpowers/specs/2027-01-01-daevo-backup-design.md`

## Global Constraints

- Work only in the worktree `~/Projects/daemons-companion/.claude/worktrees/c863`, branch `lane/app/C-863`. Its `server/node_modules` is a link to the main checkout's: never commit it, never run `npm install`.
- Read `LAYOUT.md` and `CLAUDE.md` of the companion first; keep `LAYOUT.md` true if a file is added.
- `People` and `Taste` keep every public method, what each returns, and every error word it throws (`full`, `name`, `taken`, `not here`, `step`, `unknown member`, `title`). `server/src/daevo/http.ts` and everything under `app/` do not change.
- A person's id stays `p` and twelve hex digits, kept as a field of its item. Existing ids survive the move.
- `PEOPLE_MOST = 12`, `NAME_MOST = 40`, steps -3 to 3, a title of 1 to 200 characters: unchanged.
- No key of any kind goes into the space. `daevo_people_keys`, `daevo_watching`, `daevo_tvs`, the party and `daevo_videos` stay tables.
- The repository is public: nothing personal, only invented names (Ada, Bea, Den) in tests, and never the frightening word DAEMONS is taken for.
- Code comments short, only what a later reader needs. Any word a person could read is marked `// DRAFT`.
- Checks: `cd server && npx tsc --noEmit` exits 0, and `npx vitest run` passes whole. Commit by path, message starting `C-863: `, ending with the line `Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>`.

## Review Focus

- A hub that already holds people and ratings starts on the new code: nothing is lost, ids and order hold, and starting it again changes nothing.
- The move stops half way (a throw inside it): the old tables and their rows are still there and no half-made items are read as people.
- A space that came back by restore or sync holds two items with one person id: the earlier is the person.
- A rating whose member is nobody known: kept, returned to nobody, breaks nothing.
- A removed person: out of `list()` and `known()`, its ratings still read by `history()`.

---

### Task 1: People and Taste on PRAXIS, and the move

**Files:**
- Create: `server/src/daevo/space.ts` (the form, and finding or making the space)
- Modify: `server/src/daevo/people.ts`, `server/src/daevo/taste.ts`
- Modify only if a constructor needs it: the places that make `People` and `Taste` (`server/src/api.ts`, tests)
- Test: `server/test/daevo_people.test.ts`, `server/test/daevo_taste.test.ts` (unchanged cases must still pass), new `server/test/daevo_move.test.ts`

**Interfaces:**
- Consumes: `store.life.px` (the hub's `Praxis`), `ensureSpace`/`spaceOf` from `server/src/lifemanagement/practice.ts`, `store.together`, `store.now`.
- Produces: `DAEVO_FORM` and `daevoSpace(px: Praxis, make: boolean): string | null` in `space.ts`; `People` and `Taste` with the same public methods as today. If a constructor must take more than `store`, say so in the report.

- [ ] **Step 1: Read how items are made, read, changed and archived** in `@daemons/praxis` as this repo uses it (`workingmemory.ts`, `practice.ts`, `lifemanagement/journal.ts`), and how a form declares fields. Decide the form: a person item (fields: the person id, added, gone) titled by its name; a rating item (fields: member, step, at, by) titled by the film's title. Two kinds in one space, told apart by a field.
- [ ] **Step 2: Write the failing move test** `daevo_move.test.ts`: make a store, create the two old tables by hand with rows (Ada and Bea, Bea removed; ratings for both, two for one title), then make `People` and `Taste`. Assert: `list()` is `[Ada]` with her old id; `known(Bea's id)` is false; `ratings(Ada)` and `history(Ada, title)` equal what the rows said, in order, `by` included; `history(Bea, title)` still has hers; the tables `daevo_people` and `daevo_ratings` no longer exist; making the classes again leaves the same answers and the same number of items.
- [ ] **Step 3: Write the failing read-as-it-is tests** in the same file: two person items with one id, the earlier is the person; a rating item naming nobody known is kept and `ratings()` of a known member does not return it; a move that throws half way (make one old row invalid in a way your move checks, or stub) leaves both tables with every row.
- [ ] **Step 4: Run them, see them fail.** `cd server && npx vitest run test/daevo_move.test.ts`
- [ ] **Step 5: Write `space.ts`, then `People` and `Taste` over it, and the move.** The move runs where the classes are made, inside `store.together`, checks the counts of items against rows, and only then drops the two tables. `daevo_people_keys` and `daevo_watching` stay as they are and keep their behaviour (`claim`, `mine`, `watching`, `setWatching`, `forget`, `forgetMember`).
- [ ] **Step 6: Run everything.** `npx vitest run test/daevo_` passes with the existing people, taste, http and pair tests unchanged; `npx tsc --noEmit` exits 0.
- [ ] **Step 7: Commit.**

### Task 2: the backup holds them, proven by a round trip

**Files:**
- Test: new `server/test/daevo_backup.test.ts` (reuse the harness in `server/test/backup.test.ts`: its vault, `Backup`, `restore`)
- Modify: `docs/DAEVO.md` (a short part: what the backup holds of DAEVO and what it does not), `LAYOUT.md` if Task 1 added a file it should list

**Interfaces:**
- Consumes: Task 1's `People` and `Taste`; `Backup`, `restore` from `server/src/backup.ts`.

- [ ] **Step 1: Write the round trip**: a hub with Ada and Bea (Bea removed), ratings for both, a TV paired, a daemon on its sofa and Ada watching. Turn the backup on and let it run as `backup.test.ts` does. `restore()` into a new database with the recovery code. On the restored store assert: `list()`, `known()`, `ratings()` and `history()` answer as on the first hub, same ids; there are no TVs, no sofa, nobody watching, and `mine(anyKey)` is null.
- [ ] **Step 2: Assert no key travelled**: nothing in the DAEVO space's items holds the TV's token or a phone's person key (search the items' titles and fields for both strings).
- [ ] **Step 3: Run it.** If it fails because the space is not of a reach the backup takes, fix Task 1's space, not the backup.
- [ ] **Step 4: Write the part in `docs/DAEVO.md`.**
- [ ] **Step 5: Run the whole suite and `tsc`, then commit.**

## After the tasks

- The phone's list of spaces: find how the app lists spaces and whether a hub-made space of this kind shows there. If it does and the app has a way to leave a form out of that list, use it (that is the one allowed change under `app/`); if it has none, leave it and report it.
- Start a scratch hub on a copy of nothing personal (a synthetic save, a free port), add people and ratings by the routes, stop it, start it again: the answers hold.
