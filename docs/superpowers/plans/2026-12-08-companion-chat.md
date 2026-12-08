# Companion CHAT Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** DAEMON › CHAT in the companion app: a written conversation with each daemon out of the game, thought by the hub as that daemon.

**Architecture:** The hub gains a whole self for *any* daemon out (today only the carried one gets it) and a small conversation API over the
existing `texts` table. The app gains a chat client over THE MIND's existing arms, and the Tiiny app's chat look rebuilt on it.

**Tech Stack:** companion `server/` (Node 22, TypeScript, vitest) and `app/` (Expo 57, Tamagui); Swift for one small module.

**Spec:** `docs/superpowers/specs/2026-12-08-companion-chat-design.md`. **Ticket:** C-795. **Read from:** `~/Projects/the-tiiny-daemons` (`app/src/screens`,
`app/src/theme`, `tools/copy_daemons.py`, `app/modules/photo-pick`).

Line numbers are companion `origin/main` at 7716e733; find by name if they moved.

## Global Constraints

- Public repo: nothing personal, no key, no machine name or house path. Commits cite `(C-795)`.
- `server/src/psyche`, `damagotchi`, `lifemanagement` import nothing from `server/src/machine` and call no model (`server/test/layout.test.ts`). New folders go in `LAYOUT.md` in the same commit.
- DAEMONS is said DAY-mons: spoken text through `sayable()`. Every new word a player reads is marked `// DRAFT`.
- A conversation is the rows with sender `"app"` and chat `"app"` only: the app never reads any other sender's texts.
- The hub answers a chat by the Tiiny, else the house's boards; never n8n, never a cloud.
- A turn has an id (UUID) made on the phone. The same id arriving twice is kept once.
- `npm test` and `npm run typecheck` in `server/`, `npx tsc --noEmit` in `app/`, all clean before each commit.

## Review Focus

- **A daemon with no device, beside the carried one:** its answer carries *its* feelings and memory, never the carried one's (Task 1).
- **A daemon that goes home mid-conversation:** the words typed are refused plainly, stay in the box, and its history stays readable (Tasks 2, 6).
- **The same turn sent twice** (a retry after a lost reply, the offline queue): one row, the first answer returned (Task 2).
- **The app offline, then home:** the turns answered by the iPhone reach the hub in order, dated when they were said (Task 4).
- **An older hub:** CHAT says the hub needs an update; nothing else on the DAEMON tab changes (Tasks 4, 6).

---

### Task 1: The whole self of any daemon out

**Files:** Modify `server/src/api.ts` (`selfFacts` near 560, `textFacts` near 2063, `voiceFor`). Create `server/src/damagotchi/ownself.ts`. Test `server/test/ownself.test.ts`.

**Interfaces:** Produces `factsOfDaemon(cfg: Config, store: Store, d: Textable, rec: PartyDaemon | undefined, now?: Date): SelfFacts` in `api.ts`, and the pure
`ownFacts(base: SelfFacts, own: OwnLife): SelfFacts` in `ownself.ts`, `OwnLife = { life, feelings, dream, friendship, yesterday, month, kept }` typed from `SelfFacts`.

`textFacts` today gives an AWAY daemon its whole self only when a device carries it; otherwise it has no care, feelings or dream. Use what is already kept by
personality: `core.daemonLife(store, now, who)`, `core.daemonFeelings(store, now, null, who)` with `who = core.caresFor(store, d.personality)`, `core.ownLife(...)?.dream`, `memoryOf`.

- [ ] Failing tests: two daemons away, one carried and fed, one not. `"an uncarried daemon's facts are its own"`: feelings, life, dream and memory come from its personality, and none equals the carried one's. `"a carried daemon's facts are unchanged"`: equal to `selfFacts(cfg, store, device)`. `"nothing of its own yet"`: `dream` null, no throw.
- [ ] Run: fail. Implement; `textFacts` calls `factsOfDaemon` for `kind === "away"`, so iMessage texting gains it too. Run: pass. Full suite, commit.

### Task 2: The conversation on the hub

**Files:** Modify `server/src/shared/texts.ts`, `server/src/api.ts`. Create `server/src/damagotchi/chat.ts`. Test `server/test/chat.test.ts`.

**Interfaces:** Consumes `factsOfDaemon`. Produces:
- `Texts.keep(..., at?, turn?: string): boolean` (false when that turn is already kept); `Texts.turn(id)`; `Texts.page(daemon, sender, chat, before?: number, n = 40): { id, turn, said, answer, at }[]`, oldest first; `Texts.forgetChat(daemon, sender, chat)`. Column `turn TEXT`, unique index where not null, added to an existing table by migration.
- `GET /api/chats` → `{ chats: { daemon: number, nickname, species, level, out: boolean, last: { said, answer, at } | null }[] }`: every daemon out, and any other held one with a conversation; newest said first.
- `GET /api/chat?daemon=N&before=ID` → `{ daemon, nickname, species, out, turns, more: boolean }`
- `POST /api/chat/say {daemon, text, turn}` → `{ answer, at, by }`; `404 {error, code: "gone"}` not held, `409 {code: "home"}` not out, `503 {code: "quiet"}` no mind. Supports `?async=1` like `/api/ai/talk`.
- `POST /api/chat/keep {daemon, turn, said, answer, at}` → `{ kept: boolean }`: a turn answered elsewhere. `at` in the future or over 30 days old becomes now. Kept even if the daemon has since gone home.
- `POST /api/chat/forget {daemon}` → `{ forgot: number }`

`say`: system text `textSelf(facts, "away", { instructions })`; history `Texts.window(daemon, "app", "app")`; text cut at 2000. Mind: `textThink`'s path (Tiiny), else `house.talk` with `home: true`; answers through `safeAnswer`. On success keep the turn, then `store.workingMemory(daemon).fromTalk(said)` as `remember` does. A failed ask keeps nothing. Two `say`s with one `turn` while the first is thinking share its answer.
All five need a paired phone's or the site's key, like `/api/party`; none join `DEVICE_DOOR`, `THINKER_DOOR` or `BODY_DOOR`.

- [ ] Failing tests, by name: `"out and answered"`, `"home: 409 and history still read"`, `"one turn twice is kept once and answered the same"`, `"another sender's texts never show"` (a trainer's and a guest's iMessage rows), `"no mind: 503 and nothing kept"`, `"n8n is never asked"`, `"a kept turn keeps its date"`, `"the night reads it"` (`Texts.day` includes it), `"a texts table from before has its rows and gains turn"`, `"a board's key is refused"`.
- [ ] Run: fail. Implement. Run: pass. Commit.

### Task 3: Its voice and its song, by name

**Files:** Modify `server/src/api.ts` (`/api/ai/speak` near 4553, `/api/sing/own` near 3377). Test `server/test/chatvoice.test.ts`.

**Interfaces:** Both accept optional `personality: number`: the daemon out with that personality speaks or sings, in its recipe shaded by its own feelings, instead of the device's. Not out: 409. Absent: exactly as today.

- [ ] Failing tests: the recipe asked of the voice door is that daemon's, streamed and whole; `/api/sing/own` uses its species' song; no `personality` leaves both byte-for-byte as before. Implement, pass, commit.

### Task 4: The app's chat client

**Files:** Create `app/platform/chat.ts`, `app/state/chatTurns.ts` (pure). Modify `app/platform/net.ts` (`NOT_KEPT` gains `chat/say`), `app/platform/mesh.ts` only to export what is reused. Test `server/test/chatturns.test.ts` (it reads app code, as `handheld_bridge.test.ts` does).

**Interfaces:** Produces:
- `chatsList(): Promise<{ chats: Chat[] } | "old hub">`, `chatPage(daemon, before?)`, `forget(daemon)`
- `sayTo(daemon: Chat, text: string, history: Turn[]): Promise<{ turn: Turn, by: string }>`
- pure `merged(hub: Turn[], mine: Turn[]): Turn[]` (by turn id, hub's wins, by `at`); `Turn = { turn: string, said: string, answer: string | null, at: string, why?: string }`

Order, by THE MIND's talk ring (`ringOf("talk")`): the hub's `say`; the player's endpoint if the ring allows; this phone's own model. Ring `phone`: this phone only. A turn answered off the hub is kept on the phone and sent to `/api/chat/keep`, which `net.ts`'s queue holds while offline (check `hold` does not merge two keeps). A `409 home` is never answered by another mind. No hedge: a typed message can wait, 45 s, then the next arm. Away, the self is the last `/api/self` kept for that daemon if it is the carried one, else its name, species entry and `said`.

- [ ] Failing tests: `merged` (duplicate, out of order, only mine); `"two keeps wait as two"`; `"say is never queued"`. Implement, pass, typecheck, commit.

### Task 5: Each daemon's colours

**Files:** Create `app/tools/daemon-colours.py`, generated `app/art/daemonColours.ts`, `app/shared/ui/chatTheme.ts`. Test `server/test/daemoncolours.test.ts`.

**Interfaces:** Produces `chatTheme(species: number, scheme: "light" | "dark"): ChatTheme` with `page, card, text, soft, line, stage, tint, onTint, mine, mineText, theirs, theirsText`.

Bring over the palette code of the Tiiny repo's `tools/copy_daemons.py` (`palettes` and what it calls) and `app/src/theme/theme.ts`; input is the companion's own `server/data` sprites. `--check` fails when the generated file is stale.

- [ ] Failing test: every species has both schemes; every word colour is at least 4.5:1 on what it sits on; the generated file is current; an unknown species gets a plain theme. Implement, pass, commit.

### Task 6: The screens

**Files:** Create `app/damagotchi/chat/` (`ChatList.tsx`, `ChatScreen.tsx`, `Bubble.tsx`, `Shrink.tsx`, `Composer.tsx`), `app/modules/daemons-photo/` (from the Tiiny's `photo-pick`). Modify `app/damagotchi/Daemon.tsx` (a `"chat"` segment after `yours`), `LAYOUT.md`.

Behaviour, from the Tiiny app's `Meet`, `Shrink`, `Bubble`, `Messages`, `Composer` and `faces`, redone on Tamagui and `chatTheme`:
- List: sprite, nickname, the last line; "Say hello" with none; those gone home below, marked. No daemon out: how to SEND one from the game.
- Chat: big sprite until the first words, then it shrinks to beside the first line (straight there with Reduce Motion). Newest at the bottom, earlier on request, the keyboard never covering the box. While it thinks, dots. A failed message says why and offers Try again with the same turn id; its words are never lost. An unsent draft survives leaving. Copy, 🔊 (`/api/ai/speak` with `personality`; one sound at a time; tap again stops), ♪ Sing, 🎤 (dictation through `meshHear`, into the box).
- "Answered by this iPhone" when it was. Gone home: the box replaced by one line. Delete the conversation, confirmed, saying what it already remembers stays.
- The player's picture: picked from the chat's own menu, kept on that phone; no camera or library permission.
- VoiceOver says who speaks; large text holds; the site shows CHAT without dictation or the picture; the iPad's split works.

- [ ] Build, run on a simulator against a scratch hub with a copied test save (never the user's), two daemons out. Screenshots light, dark, smallest, largest, large text, offline, gone home. Typecheck, commit.

### Task 7: Said aloud, kept the same

**Files:** Modify `app/platform/mesh.ts` (`meshTalk`), `app/targets/widget/_shared/LockTalk.swift`, `server/src/api.ts` (`/api/ai/talk`). Test `server/test/chattalk.test.ts`.

`meshTalk` of kind `talk` keeps its turn by `/api/chat/keep` for the daemon this phone carries, once, whichever mind answered; its history for a model comes from the same conversation. The lock screen sends `turn`, and `/api/ai/talk` with a `turn` keeps it for the device's daemon. The guide, the books and the boards keep nothing here. No daemon out: nothing is kept.

- [ ] Failing tests: with `turn` one row for the carried daemon; without, none; `guide` with `turn`, none; the same turn by talk and by keep, one row. Implement, pass, commit.

### Task 8: Proved and written up

- [ ] All suites; the whole-branch review; one fix wave. PR on CodeMusic/daemons-companion, branch `c795-chat`.
- [ ] WHAT'S NEW (`app/AGENTS.md`'s way), PRIVACY.md, the companion manual and wiki pages that should name CHAT, or a docs-lane ticket (DAEMONS T-756). Picture sheets to the user and `qashot.py --ticket C-795` (`--private` if anything of the user's own shows).
- [ ] **Ask the user before**: merging, deploying the hub (other work on main waits for that too), and uploading TestFlight. Close C-795 once they have chatted on their own phone.
