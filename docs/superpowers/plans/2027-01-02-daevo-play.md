# DAEVO plays a film: implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A paired TV plays a natively playable film from the machine that holds it, by a ticket from the hub, with THE READOUT in the player.

**Architecture:** The hub decides what plays from a video's facts and hands a paired TV a 12-hour ticket with the node's URLs. The node listens on one port and serves one file per ticket, asking the hub whether a ticket is good. The TV app probes the URLs, plays with Apple's player, and keeps where a person stopped.

**Tech Stack:** TypeScript on Node 22 with vitest (hub and node, `daemons-companion/server`); Swift 5.9, SwiftUI, AVKit, XCTest (`daemons-DAEVO`, tvOS 17.0).

**Spec:** `docs/superpowers/specs/2027-01-02-daevo-play-design.md`. Read it whole before a task; it is the authority.

## Global Constraints

- Ticket C-874. Commit by path, message starting `C-874: `, ending with the session's Co-Authored-By line. Never push, never open a PR.
- Tasks 1 to 3 are in the `daemons-companion` worktree on branch `lane/app/C-874`; tasks 4 and 5 in the `daemons-DAEVO` worktree on branch `lane/app/C-874`. `node_modules` in a worktree is a link: never commit it.
- Every word a person reads on a screen or in an answer is marked `// DRAFT`.
- Code comments are short and say only what a future reader needs. No em dashes anywhere.
- Tests use invented names and files only (Ada, Bea, Den, Fay; `films/Example (2001).mp4`). No real person, title collection, address or key.
- The frightening word DAEMONS is taken for is never written; the word is DAEMONS, said DAY-mons.
- A ticket or a key is never logged, never in an error's words; a log may carry a ticket's first six characters.
- On this machine: tests with `npx vitest run <files>` from `server/`; `npx tsc --noEmit` must exit 0; no servers left running; builds use at most 6 jobs.
- The port's default is 4761. A ticket lasts 12 hours. A TV holds 8 tickets at most. The node keeps a good answer 10 minutes, a refusal 1 minute, 200 good and 1,000 refused at most, asks the hub about unknown tickets at most 30 times a minute, answers at most 16 requests at once, and ends an answer whose read gives nothing for 30 seconds.
- `companion/LAYOUT.md` is kept true in the commit that adds a file under `server/src/`.

## Review Focus

1. A ticket for a film on node A asked by node B: refused, in the same words as a ticket that never was.
2. A path from the hub that climbs out of the folder (`../x.mp4`), or a link inside the folder that points out: 404.
3. A thousand different wrong tickets while a film plays: the film's ticket still answers, and the hub is asked at most 30 times a minute.
4. A hub that sends no `plays` (an older hub): the TV shows no PLAY.
5. A range at the file's last byte, past its end, and a suffix range: 206, 416, 206.

---

### Task 1: What plays, and the codec tag

**Files:**
- Create: `server/src/daevo/plays.ts`, `server/test/daevo_plays.test.ts`
- Modify: `server/src/daevo/facts.ts` (a `tag` on the video's facts from ffprobe's `codec_tag_string`; `FACTS_VERSION = 2`), `server/src/daevo/http.ts` (library answers carry `plays`), `server/test/daevo_facts.test.ts`, `server/test/daevo_http.test.ts`, `LAYOUT.md`

**Interfaces:**
- Produces: `VideoFacts.tag: string | null` (lower case, e.g. `"hvc1"`, `"hev1"`, `"avc1"`, `"dvh1"`; null when ffprobe gives none or `[0][0][0][0]`).
- Produces: `export type Plays = { plays: true } | { plays: false; why: Why }` and `export type Why = "not read yet" | "container" | "video" | "audio"`; `export function playsOf(facts: Facts | null): Plays`.
- Produces: each video in `GET /api/daevo/library` and `GET /api/daevo/library/<id>` gains `plays: boolean` and, when false, `why: Why`.

- [ ] **Step 1: tests first** in `daevo_plays.test.ts`, each as its own case over a base of playable facts (container `"mov,mp4,m4a,3gp,3g2,mj2"`, video h264 8 bit 4:2:0 tag `avc1`, one aac track):
  - the base plays; no audio tracks plays; audio only `dts` gives `audio`; `dts` plus `eac3` plays; each of `aac ac3 eac3 alac mp3` alone plays.
  - container `"matroska,webm"` gives `container`; null container gives `not read yet`; null facts gives `not read yet`.
  - hevc 10 bit 4:2:0 `hvc1` plays; `dvh1` plays; `hev1` gives `video`; hevc with tag null gives `not read yet`; hevc 12 bit gives `video`; h264 10 bit gives `video`; h264 4:2:2 gives `video`; h264 with bit depth or chroma unknown gives `not read yet`; codec `vp9` gives `video`.
  Read `facts.ts` for the exact field names of bit depth and chroma and use them.
- [ ] **Step 2:** run, see them fail.
- [ ] **Step 3:** implement `playsOf`; add `tag` to `factsOf` and bump `FACTS_VERSION`; add `plays`/`why` to both library answers in `http.ts`. Add cases to `daevo_facts.test.ts` (tag read, lower-cased, zero tag is null) and `daevo_http.test.ts` (both answers carry `plays`).
- [ ] **Step 4:** `npx vitest run test/daevo_` and `npx tsc --noEmit` pass.
- [ ] **Step 5:** commit.

### Task 2: The ticket, on the hub

**Files:**
- Create: `server/src/daevo/playtickets.ts`, `server/test/daevo_play.test.ts`
- Modify: `server/src/daevo/http.ts` (`POST /api/daevo/play`; forgetting a TV ends its tickets), `server/src/machine/procmesh.ts` (`heard` keeps `media`), `server/src/api.ts` (passes `media` from `/api/mesh/take`; `POST /api/mesh/ticket`; wires `PlayTickets` into `DAEVO`), `LAYOUT.md`, tests for procmesh

**Interfaces:**
- Consumes: `playsOf` (Task 1); `Library` and `Video` (`library.ts`); `Ctx.asker` (the caller's address).
- Produces: `export const TICKET_MS = 12 * 3600_000, TICKETS_PER_TV = 8; export const TICKET = /^[A-Za-z0-9_-]{43}$/;`
  `export class PlayTickets { constructor(now?: () => number); make(tv: string, v: { id: string; node: string; path: string; size: number }): { ticket: string; until: number }; ask(ticket: unknown, node: unknown): { path: string; size: number; until: number } | null; endTv(tv: string): void }`. Only a SHA-256 of the ticket is kept. `ask` is null for a wrong shape, an unknown or ended ticket, or another node's.
- Produces: `export type Media = { port: number; addresses: string[] }`, `export function cleanMedia(x: unknown): Media | null` (port an integer 1024..65535; 1 to 8 addresses, each a host name matching `/^[a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?(\.local)?$/i` or an IPv4 address in 10/8, 172.16/12, 192.168/16, 169.254/16 or 100.64/10; anything else makes the whole thing null), `export const isTailnet = (address: string) => boolean` (IPv4 in 100.64.0.0/10), `export function urlsFor(media: Media, asker: string, ticket: string): string[]` (`http://<address>:<port>/v/<ticket>`; asker on the tailnet gets tailnet addresses only; any other asker gets the non-tailnet ones first, then tailnet). Put these in `playtickets.ts`.
- Produces: `POST /api/daevo/play {id}` for a TV's key only (a phone or the hub's machine: 403). 200 `{ticket, urls, until}`. Refusals as `{error, reason?}`: 404 `not here`; 409 `cannot play` with `reason` the `Why`; 409 `away` when the node has no `media` or `urlsFor` is empty.
- Produces: `POST /api/mesh/ticket {ticket, node}`, allowed to whoever may call `/api/mesh/take` and no one else. 200 `{path, size, until}`; else 404 `{error: "no"}`.
- Produces: the mesh's node record keeps `media: Media | null`, replaced at each `take` (absent or bad means null).

- [ ] **Step 1: tests first** in `daevo_play.test.ts` with a clock handed in: a ticket made is asked back by its node; by another node null; a wrong shape null; after `TICKET_MS` null; a ninth ticket for a TV ends its first; `endTv` ends them all; two tickets differ and match `TICKET`; the store's own state never holds the ticket's text (assert by searching a JSON of the instance). `cleanMedia` over good and bad ports and addresses (a public address such as `8.8.8.8` refused, nine addresses refused). `urlsFor` for a tailnet asker, a home asker, and a tailnet asker when the node has no tailnet address (empty). Over http (as `daevo_http.test.ts` sets a hub up): a TV gets `{ticket, urls, until}`; a phone 403; an unknown id 404; an MKV 409 `cannot play` with `reason: "container"`; a node with no media 409 `away`; forgetting the TV then asking its ticket as the node: 404. `/api/mesh/ticket`: right node 200, wrong node 404, and the two 404 bodies are identical.
- [ ] **Step 2:** run, see them fail.
- [ ] **Step 3:** implement. Read how `/api/mesh/take` is guarded in `api.ts` and guard `/api/mesh/ticket` the same way. If a node is already bound to its key anywhere (see `Ctx.key`'s comment in `hoard/http.ts`), use that binding for `node` instead of trusting the body, and say so in the report.
- [ ] **Step 4:** `npx vitest run test/daevo_ test/procmesh` and `npx tsc --noEmit` pass.
- [ ] **Step 5:** commit.

### Task 3: The node serves a film

**Files:**
- Create: `server/src/daevo/serve.ts`, `server/test/daevo_serve.test.ts`
- Modify: `server/src/machine/mesh_worker_main.ts` (start it when `MESH_MEDIA_DIR` is set; send `media` with `take`; the first lines' comment), `hub/mesh.sh` (`MESH_MEDIA_PORT` kept by `install` beside the other two, same checks), `docs/DAEVO.md` (playing, the port, the ticket, what is to prove on a real Apple TV; "Playing a video is not built yet" goes), `LAYOUT.md`

**Interfaces:**
- Consumes: `TICKET` (Task 2); `VIDEO_FILE` (`facts.ts`); `stillOut` (`scan.ts`: the folder is not answering).
- Produces: `export const PORT = 4761; export function addressesOf(interfaces = networkInterfaces(), host = hostname()): string[]` (the host name without `.local` plus `.local` form as the scan names it, then each up, non-internal IPv4, tailnet ones last; at most 8);
  `export type Asked = { path: string; size: number; until: number } | null;`
  `export function mediaServer(o: { dir: string; ask: (ticket: string) => Promise<Asked>; now?: () => number; log?: (line: string) => void; stalled?: () => boolean; readMs?: number }): import("node:http").Server` (not yet listening; the caller listens and handles the port being taken). It answers only `GET` and `HEAD /v/<ticket>`; all else 404 with no body.
- The rules, each a test: wrong-shape ticket 404 without calling `ask`; unknown ticket calls `ask` once and a second request inside 10 minutes does not; after 10 minutes it asks again, and if `ask` throws the old answer serves until its `until`; a refusal is remembered 1 minute; at most 30 `ask` calls a minute, the rest 404 unasked; good and refused kept apart with their limits; file served only if its name matches `VIDEO_FILE`, it opens, it is a plain file, its real path is inside the folder's real path and its size equals `size`, all checked on the opened handle; ranges `bytes=0-0`, `bytes=<last>-<last>`, `bytes=-5`, past the end (416 with `content-range: bytes */<size>`), none (200 with `accept-ranges`); `HEAD` gives headers and no body; a 17th request at once gets 503; `stalled()` true gives 503; a read with no data for `readMs` ends the response; content type `video/mp4` for mp4 and m4v, `video/quicktime` for mov.

- [ ] **Step 1: tests first** in `daevo_serve.test.ts`, on a temporary folder with small invented files (a few KB of bytes named `.mp4`), a link pointing out of the folder, a `../` path from `ask`, and a fake `ask` that counts calls. Include Review Focus 2, 3 and 5.
- [ ] **Step 2:** run, see them fail.
- [ ] **Step 3:** implement `serve.ts`; wire the worker: `ask` posts `/api/mesh/ticket {ticket, node: ID}` with the node's key and a 5 second limit; listen on `MESH_MEDIA_PORT` or `PORT` on all interfaces; on a listen error log one line and send no `media`; log a film asked for with the ticket's first six characters, once per ticket.
- [ ] **Step 4:** `npx vitest run test/daevo_` and `npx tsc --noEmit` pass; `zsh -n hub/mesh.sh` exits 0.
- [ ] **Step 5:** commit.

### Task 4: DaevoCore

**Files (in daemons-DAEVO):**
- Modify: `DaevoCore/Sources/DaevoCore/Models.swift`, `Hub.swift`, `Readout.swift`; Create: `DaevoCore/Sources/DaevoCore/Places.swift`; tests beside the existing ones in `DaevoCore/Tests/`

**Interfaces:**
- Produces: `Video.plays: Bool` (false when the hub sends none) and `Video.why: String?`.
- Produces: `public struct Ticket: Equatable, Sendable { public let urls: [URL]; public let until: Date }` and `public func play(_ id: String) async throws -> Ticket` on `Hub` (`POST /api/daevo/play`). A 409 `cannot play` or `away` and a 404 throw `HubError.refused` with the hub's `error` word; never `.forgotten`. A URL that is not http, or has a user, is dropped.
- Produces: `public static func reach(_ urls: [URL], size: Int64, session: URLSession) async -> URL?` on `Hub`: for each in turn, a request for `bytes=0-0` with a 2 second limit; the first answering 206 whose `Content-Range` total equals `size` wins.
- Produces: `Readout.stream(observedBitRate: Double?, indicatedBitRate: Double?, stalls: Int?, droppedFrames: Int?) -> String?` (a number that is nil, NaN or negative is left out with its separator; nil when none is known), and `Readout.why(_ why: String?) -> String` (the plain words for `not read yet`, `container`, `video`, `audio`, and one line for anything else). All words DRAFT.
- Produces: `public struct Places { public init(defaults: UserDefaults, most: Int = 200); public func place(of id: String, length: Double) -> Double; public mutating func keep(_ id: String, at seconds: Double, now: Date) }`: `place` is 0 when under 60 seconds in or under 60 from `length`'s end; the oldest kept are dropped past `most`.

- [ ] **Step 1: tests first** for each of the above, with `URLProtocol` stubs as the existing hub tests do. Include Review Focus 4.
- [ ] **Step 2:** run (`swift test` in `DaevoCore`), see them fail.
- [ ] **Step 3:** implement.
- [ ] **Step 4:** `swift test` passes.
- [ ] **Step 5:** commit.

### Task 5: The player

**Files (in daemons-DAEVO):**
- Create: `Daevo/PlayerView.swift`; Modify: `Daevo/FilmView.swift`, `Daevo/AppModel.swift` if it holds the hub, `Daevo.xcodeproj` (the new file in the target), `README.md` (what the app does now)

**Interfaces:**
- Consumes: Task 4's `Hub.play`, `Hub.reach`, `Readout.stream`, `Readout.why`, `Places`; the existing `Readout.file`.

- [ ] **Step 1:** `FilmView`: PLAY where `video.plays`; otherwise `Readout.why(video.why)` in its place. "Playing is not built yet" goes.
- [ ] **Step 2:** `PlayerView`: a `UIViewControllerRepresentable` over `AVPlayerViewController`. On appear: `play(id)`, then `reach`; none reached shows that the machine holding the film (`video.nodeName`) cannot be reached from this TV; otherwise an `AVPlayer` on the URL, seeking to `Places.place` before it starts. The place is kept every 10 seconds (a periodic time observer) and on leaving.
- [ ] **Step 3:** THE READOUT as one of `customInfoViewControllers`: a small SwiftUI panel with FILE (`Readout.file`) and STREAM (`Readout.stream` from the item's access log's last event, read again every 2 seconds while the panel shows). Use the access-log call that is not deprecated for tvOS 17.0.
- [ ] **Step 4:** Failure: the item's error is shown in plain words with the film's name. If a film that was playing fails, ask for a new ticket once, reach again and carry on from the kept place; a second failure is shown.
- [ ] **Step 5:** `xcodebuild -project Daevo.xcodeproj -scheme Daevo -destination 'generic/platform=tvOS Simulator' -derivedDataPath <scratch> -jobs 6 build` exits 0 with no new warnings in the app's own files; `swift test` in `DaevoCore` still passes.
- [ ] **Step 6:** commit.

## After the tasks

1. By hand: a scratch hub and a scratch node from the worktree (never the installed node, never `hub/mesh.sh install`), offering the sample clips in the scratchpad; the app in the simulator pairs, plays an MP4, is stopped and started again, with THE READOUT open; an MKV shows its reason. Pictures filed with `qashot.py`.
2. A whole-branch review of each repo, one fix wave.
3. Push both branches and open the two pull requests. Merging, the hub's deploy, restarting the node on roverbyteseer, switching a folder on, and TestFlight build 2 each wait on the user's word.
