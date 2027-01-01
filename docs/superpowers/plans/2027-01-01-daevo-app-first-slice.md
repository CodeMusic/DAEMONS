# DAEVO's App, First Slice Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** An Apple TV app that pairs with the hub and shows the TV's party, who is watching, and the library with each film's FILE readout, running in the simulator. It plays nothing yet.

**Architecture:** A Swift package, `DaevoCore`, holds everything that is not a screen (the hub's client, the models, the readout's words) and is tested with `swift test` on the Mac, no simulator needed. A small tvOS SwiftUI app target draws four screens over it. The hub gains one thing: the party answers who each daemon is, so the TV can draw it.

**Tech Stack:** Swift 6, SwiftUI, tvOS 27 simulator, Foundation's URLSession; the hub's TypeScript for Task 1.

**Spec:** `docs/superpowers/specs/2026-12-31-daevo-design.md` and `docs/superpowers/specs/2026-12-31-daevo-daemons-and-taste-design.md`. The hub's routes are in `companion/docs/DAEVO.md`.

## Global Constraints

- The app lives in `daevo/` (daemons-DAEVO, public): nothing personal, no key, no address of this house, nothing of Nintendo's. No real film's name in code, tests or screenshots: the invented ones the hub's tests use (The Long Tide, Lanterns, Harbour Lights).
- DAEMONS is said DAY-mons; the frightening word is never written. DAEVO takes after no other product's name, marks or look.
- Every word a person reads on screen is marked `// DRAFT` where it is written.
- The app never calls a model. It talks only to the hub, under `/api/daevo/`, `/api/pair` and `/art/`.
- A fact the hub does not state is left out of the readout, never estimated or defaulted.
- The TV's key is kept in the Keychain, never in UserDefaults or a file. The TV's device id is made once and kept.
- Built and run on roverbyteseer (the user, 2027-01-01), in a worktree, one build at a time. No new launch agent, no brew install.
- The hub's work is in `companion/`, in a worktree off `origin/main`, with `LAYOUT.md` and `docs/DAEVO.md` kept true in the same commit.
- The spike in `daevo/spike/` is left alone: it still has a question to answer on a real Apple TV.
- Code comments: short, only what a future reader needs.

## Review Focus

- **The hub is not there, or the key was forgotten on the hub.** Every screen must say so in words and offer pairing again; none may hang or show an empty page as if the library were empty. Tested in Task 2 (client errors) and Task 3 (the model's states).
- **A film whose facts are mostly null** (an old SDR file with no colour stated). The readout must simply be shorter, with no "null", "unknown" or empty separators. Tested in Task 2.
- **More than 200 videos.** The library must ask for the next part as the list nears its end, and never ask twice for the same part. Tested in Task 3.
- **A party daemon the hub cannot name** (the save is not readable). The TV shows its place with a plain mark, not a crash or a gap. Tested in Task 1 and Task 3.
- **A code typed wrong.** The pairing screen says the hub's own words for it and lets the person try again without retyping the address. Tested in Task 3.

---

### Task 1: The hub says who each daemon in the party is

**Files:**
- Modify: `companion/server/src/daevo/http.ts`, `companion/server/src/api.ts` (where `Daevo` is built), `companion/docs/DAEVO.md`
- Test: `companion/server/test/daevo_http.test.ts`

**Interfaces:**
- Consumes: `partyShown`, `D.away()`, and how `api.ts` already finds a party daemon's picture (`partyPng`, `/art/party/<slot>.png`).
- Produces: `GET /api/daevo/party` answers `{ party: { lead, daemons }, most, shown: [{ personality: number, name: string | null, species: number | null, art: string | null }] }`, one entry per daemon in `party.daemons`, in that order. `art` is a path under `/art/` the TV can GET without a key, or null when the hub has no picture. `Daevo` gains `who: (personality: number) => { name: string | null; species: number | null; art: string | null }`.

- [ ] **Step 1: Write the failing tests** in `daevo_http.test.ts`: a party of two where `who` knows one answers `shown` with that one's name, species and art path and the other as three nulls; an empty party answers `shown: []`; a TV's key gets the same answer from home.
- [ ] **Step 2: Run them, see them fail.** `cd server && npx vitest run test/daevo_http.test.ts`
- [ ] **Step 3: Implement `who` in `api.ts`** from the save the hub already reads (the same source `D.away()` uses), and add `shown` in `http.ts`. If a daemon's picture needs a route that takes a personality rather than a slot, add `/art/daemon/<personality>.png` beside `/art/party/`, answering 404 for one not in any TV's party.
- [ ] **Step 4: Run the tests, then `npm run typecheck`.**
- [ ] **Step 5: Update `docs/DAEVO.md`'s party row, commit.**

### Task 2: DaevoCore, everything that is not a screen

**Files:**
- Create: `daevo/DaevoCore/Package.swift`, `daevo/DaevoCore/Sources/DaevoCore/{Models,Hub,Readout}.swift`
- Test: `daevo/DaevoCore/Tests/DaevoCoreTests/{HubTests,ReadoutTests,ModelsTests}.swift`

**Interfaces:**
- Consumes: the hub's JSON as `companion/docs/DAEVO.md` and Task 1 give it.
- Produces:
  - `struct Video: Decodable, Identifiable { id, node, nodeName, path, size, title: Title, facts: Facts }`, `enum Title { case film(name: String, year: Int?), episode(show: String, season: Int, episode: Int, through: Int?, name: String?) }`, `struct Facts` mirroring `server/src/daevo/facts.ts` with every nullable field optional, `struct Party { lead: Int?; daemons: [Int] }`, `struct Shown { personality: Int; name: String?; species: Int?; art: String? }`, `struct Person { id: String; name: String }`.
  - `enum HubError: Error, Equatable { case unreachable, forgotten, refused(String), unexpected(Int) }` (`forgotten` for 401/403 with a key).
  - `struct Hub { init(base: URL, key: String?, session: URLSession = .shared) }` with `static func pair(base:code:name:device:session:) async throws -> String` (the key), `party() -> (Party, [Shown], most: Int)`, `members() -> (people: [Person], watching: [String])`, `watch(_ ids: [String])`, `library(from: Int) -> (videos: [Video], total: Int)`, `artURL(_ path: String) -> URL`.
  - `enum Readout { static func file(_ facts: Facts) -> [String] }`: the FILE lines of the spec's READOUT, e.g. `"HEVC Main 10 · 3840x2160 · 23.976 · HDR10 (1000 / 0.005 nits) · BT.2020 / PQ · 62.4 Mb/s avg"` and one `"audio: TrueHD 7.1 · lossless"` line per audio track. Parts the facts do not state are left out with their separator.

- [ ] **Step 1: Write the failing tests.** Decoding: the exact JSON the hub's tests produce for a film, an episode with `through`, and facts that are all null below `video.codec`, `width`, `height`. Readout: the spec's example line from matching facts; a Dolby Vision file reads `Dolby Vision profile 8`; `lossless: nil` adds no word; all-null facts give `"H264 · 1920x1080"` and no audio line. Hub, with a stub `URLProtocol`: `pair` posts `{code, name, only: "tv", device}` and returns the token; a 403 on pair throws `.refused` with the hub's `error` text; a 403 with a key throws `.forgotten`; a connection failure throws `.unreachable`; `library(from: 200)` asks `?from=200`; the key goes as `Authorization: Bearer`.
- [ ] **Step 2: Run them, see them fail.** `cd daevo/DaevoCore && swift test`
- [ ] **Step 3: Implement the three files.** Transfer and primaries are shown in the words the spec uses (`smpte2084` as `PQ`, `arib-std-b67` as `HLG`, `bt2020` as `BT.2020`, `bt709` as `BT.709`); any other value is shown as the hub gave it.
- [ ] **Step 4: Run the tests.** Expected: all pass.
- [ ] **Step 5: Commit.**

### Task 3: The app: pair, the sofa, the library, a film's page

**Files:**
- Create: `daevo/Daevo.xcodeproj` (one tvOS app target, depending on the local package `DaevoCore`), `daevo/Daevo/{DaevoApp,AppModel,Keychain,PairView,SofaView,LibraryView,FilmView}.swift`, `daevo/Daevo/Info.plist`
- Create: `daevo/DaevoCore/Sources/DaevoCore/Screens.swift` and `Tests/DaevoCoreTests/ScreensTests.swift` for the screens' state, so it is tested without a simulator

**Interfaces:**
- Consumes: everything Task 2 produces.
- Produces: `@MainActor @Observable final class Screens` in DaevoCore, with `enum Door { case pairing(said: String?), home, lost(String) }`, `var door`, `var party`, `var shown`, `var people`, `var watching`, `var videos`, `var total`; `func pair(address: String, code: String) async`, `func open() async`, `func toggleWatching(_ id: String) async`, `func nearEnd(of video: Video) async`. It takes a `KeyStore` protocol (`get`, `set`, `clear`) that the app implements with the Keychain and tests with a dictionary.

- [ ] **Step 1: Write the failing tests for `Screens`:** with no key the door is `.pairing`; a right code stores the key and opens `.home`; a wrong code stays on `.pairing(said:)` with the hub's words and keeps the address; `.forgotten` from any call clears the key and returns to `.pairing(said:)`; `.unreachable` gives `.lost` and `open()` tries again; `nearEnd` of the last loaded video asks for the next part once, and not at all when `videos.count == total`; a `Shown` with a nil name keeps its place.
- [ ] **Step 2: Run them, see them fail.** `swift test`
- [ ] **Step 3: Implement `Screens`, then the views.**
  - **PairView**: the hub's address (remembered) and the six-figure code the hub's own screen shows, typed with the remote. The spec's first way was a code shown on the TV; the hub today makes the code and the device types it, as every handheld does, and that way is the one built.
  - **SofaView** (home): the party in a row, lead first, each daemon's picture from `art` or a plain mark, its name under it; WHO IS WATCHING as a row of the household's people, each a toggle; a way into the library.
  - **LibraryView**: films then shows, as the hub orders them, in a focusable grid of titles. No poster is invented: a tile is the title, the year, and a short tag from the facts (`4K · Dolby Vision`).
  - **FilmView**: the title, the machine that holds it, and THE READOUT's FILE lines from `Readout.file`. Where play will be, a line says playing is not built yet.
- [ ] **Step 4: Run `swift test`, then build the app:** `xcodebuild -project daevo/Daevo.xcodeproj -scheme Daevo -destination 'platform=tvOS Simulator,name=Apple TV 4K (3rd generation)' build`; check the exit code.
- [ ] **Step 5: Commit.**

### Task 4: See it run, and file what it looked like

**Files:**
- Create: `daevo/README.md` section "Running it in the simulator"; `qa/screenshots/` entries in DAEMONS via `tools/qashot.py`

**Interfaces:**
- Consumes: the built app; a scratch hub on a free port with its own data folder (never the household's), started and stopped by PID.

- [ ] **Step 1: Start a scratch hub** from the Task 1 worktree with an empty data folder, name three people, and offer it a handful of videos with real facts: the ffmpeg sample clips under invented names, through `scanOnce`.
- [ ] **Step 2: Run the app in the simulator**, pair it with the scratch hub's code, and walk all four screens. Screenshot each: pairing, a wrong code, the sofa, the library, a film's page for an HDR10+, a Dolby Vision and a plain file.
- [ ] **Step 3: Stop the hub's address mid-run** and confirm the screen says so and recovers when it is back.
- [ ] **Step 4: File the screenshots** with `tools/qashot.py --ticket C-860`, send them to the user, stop the scratch hub by PID, remove its data folder.
- [ ] **Step 5: Write the README section and commit.**
