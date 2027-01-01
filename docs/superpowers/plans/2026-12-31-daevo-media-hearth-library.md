# DAEVO Media Hearth Library Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A machine that holds the household's films tells the hub what it holds and each film's exact facts, and a TV can list them.

**Architecture:** The mesh worker that already runs on a capable machine gains one optional duty: given a folder, it walks it, reads each video's facts with ffprobe once, and offers them to the hub over the connection it already dials. The hub keeps the list in a table of DAEVO's own and answers it to TVs and phones. Nothing new listens anywhere, no file is copied or moved, and no video is played by this plan.

**Tech Stack:** TypeScript on Node 22, SQLite through the companion's `Store`, vitest, ffprobe (already on the worker's machine).

**Spec:** `docs/superpowers/specs/2026-12-31-daevo-design.md` (DAEMONS repository): "On the hub" (library), "Calls made after a builder's read", "The kinds of hearth, and the household" and "Calls made for the media hearth's library".

**Ticket:** C-860. **Repository:** `daemons-companion`. **Base:** the branch that holds the named-people plan, or `main` once both have merged. Work in a worktree; never in the checkout the services read.

**Not in this plan:** making a film playable (the rewrap and its stream). That waits on the playback test on a real Apple TV, and gets its own plan.

## Global Constraints

- **A fact that is not known is `null`, never worked out or assumed.** The spec: "A readout that is wrong, or that guesses" is a failure.
- **Files are read where they lie.** Nothing is copied, moved, renamed, hashed or written inside the offered folder.
- **A folder that cannot be read never empties the library.** An unmounted drive looks like an empty folder.
- The worker opens no port. Everything goes out over `fetch` to the hub with its paired key.
- One ffprobe at a time, each with a 60 second limit, and none while the worker's `underPressure().yes` is true.
- `server/src/daevo/party.ts` and `tvs.ts` reach the phone's bundle: they import none of this plan's files. `facts.ts` imports nothing from `node:`.
- Every new file in `server/src` starts with the `// BRAIN: none -- <reason>` line the layout test asks for. `LAYOUT.md`'s `src/daevo/` row names each new file, in the same commit.
- Every word a person could read is DRAFT, marked `// DRAFT`.
- Test data uses made-up titles. Nothing personal, no key, no real path from anyone's machine. Never write the frightening word DAEMONS is mistaken for.
- Tests: `cd server && npx vitest run test/<file>`; types: `npm run typecheck`. A full `npm test` needs `app/node_modules`: link `/Users/roverbyte/Projects/daemons-companion/app/node_modules` into the worktree's `app/`, run, remove the link.
- Commit by path, title starting `C-860: `, trailer `Co-Authored-By: Claude <noreply@anthropic.com>`. No push.

## Review Focus

- The offered folder is missing, unreadable, or empty while the hub holds videos for this node: the scan sends nothing at all.
- A file ffprobe cannot read (half-copied, not a video): it is skipped and counted, the scan goes on, and a copy of it the hub already held with another size is let go.
- A path from a worker with `..`, a leading `/`, a NUL, or over 1024 characters: the hub refuses that one item and keeps the rest.
- ffprobe output with no video stream, or that is not an object: `factsOf` answers `null`, and does not throw.
- A file whose size or time changed is read again; one that did not is never probed twice.

---

### Task 1: A video's facts and its title

**Files:**
- Create: `server/src/daevo/facts.ts`
- Test: `server/test/daevo_facts.test.ts`
- Modify: `LAYOUT.md`

**Interfaces:**
- Produces (no `node:` imports, no other imports):

```ts
export type Hdr = "sdr" | "hdr10" | "hdr10+" | "hlg" | "dolby vision";
export type VideoFacts = {
  codec: string; profile: string | null; width: number; height: number; fps: number | null;
  bitDepth: number | null; chroma: "4:2:0" | "4:2:2" | "4:4:4" | null;
  primaries: string | null; transfer: string | null; matrix: string | null; hdr: Hdr | null;
  dolbyVision: { profile: number; level: number; compatibility: number } | null;
  mastering: { maxNits: number; minNits: number } | null;
  light: { maxCll: number; maxFall: number } | null;
};
export type AudioFacts = { codec: string; profile: string | null; channels: number | null; layout: string | null;
  language: string | null; title: string | null; lossless: boolean; first: boolean };
export type SubFacts = { codec: string; language: string | null; title: string | null; text: boolean | null; forced: boolean; first: boolean };
export type Facts = { container: string | null; seconds: number | null; bitRate: number | null; video: VideoFacts; audio: AudioFacts[]; subs: SubFacts[] };
export type Title = { kind: "film"; name: string; year: number | null }
                  | { kind: "episode"; show: string; season: number; episode: number; name: string | null };

/** `probe`: ffprobe's JSON for -show_format -show_streams. `frame`: its JSON for the first video frame's side data, if read. */
export function factsOf(probe: unknown, frame?: unknown): Facts | null;
export function titleOf(path: string): Title;
export const VIDEO_FILE: RegExp;   // /\.(mkv|mp4|m4v|mov|ts|m2ts|avi|webm)$/i
```

Rules for `factsOf`, each read from ffprobe's own field and `null` when that field is absent, `"unknown"`, `"N/A"` or not a number:

| Fact | From |
|---|---|
| the video stream | the first stream with `codec_type: "video"` that is not an attached picture (`disposition.attached_pic` 1). None: answer `null`. |
| `fps` | `avg_frame_rate` as a fraction, to three places (`"24000/1001"` is 23.976). `"0/0"` is `null`. |
| `bitDepth` | `bits_per_raw_sample`; else from `pix_fmt`: the digits after its last `p` (`yuv420p10le` is 10), and 8 when it ends in that `p` (`yuv420p`). No `pix_fmt`, or one of another shape: `null`. |
| `chroma` | `420`, `422` or `444` in `pix_fmt`. |
| `primaries`, `transfer`, `matrix` | `color_primaries`, `color_transfer`, `color_space`. |
| side data | every entry of the stream's `side_data_list` and of `frame.frames[0].side_data_list`, matched by `side_data_type`. |
| `dolbyVision` | the entry `"DOVI configuration record"`: `dv_profile`, `dv_level`, `dv_bl_signal_compatibility_id`. |
| `mastering` | the entry `"Mastering display metadata"`: `max_luminance` and `min_luminance`, each a fraction (`"10000000/10000"` is 1000; `"50/10000"` is 0.005). |
| `light` | the entry `"Content light level metadata"`: `max_content`, `max_average`. |
| `hdr` | `"dolby vision"` when `dolbyVision` is there; else `"hdr10+"` when transfer is `smpte2084` and an entry's type contains `SMPTE2094-40`; else `"hdr10"` for `smpte2084`; `"hlg"` for `arib-std-b67`; `"sdr"` for `bt709`, `smpte170m`, `bt470bg`, `gamma22`, `gamma28` or `iec61966-2-1`; any other transfer, or none: `null`. |
| `container` | `format.format_name`. `seconds`: `format.duration`. `bitRate`: `format.bit_rate`, in bits a second. |
| audio `lossless` | codec is `truehd`, `mlp`, `flac`, `alac`, or starts `pcm_`; or codec `dts` with profile `DTS-HD MA`. |
| sub `text` | `true` for `subrip`, `ass`, `ssa`, `webvtt`, `mov_text`, `text`; `false` for `hdmv_pgs_subtitle`, `dvd_subtitle`, `dvb_subtitle`; any other: `null`. |
| `language`, `title` | the stream's `tags.language` and `tags.title`. `language` `"und"` is `null`. |
| `first`, `forced` | `disposition.default` and `disposition.forced` equal to 1. |

Rules for `titleOf`, on a path relative to the offered folder with `/` between parts:

- The file's name without its extension is the **stem**. In it, `.` and `_` read as spaces.
- If the stem holds `S<1-2 digits>E<1-3 digits>` (any case): an episode. `show` is the stem before it, trimmed of spaces and `-`; when that is empty, the path's first folder. `name` is the stem after it, trimmed the same way, or `null` when empty.
- Otherwise a film. `year` is the last four digits from 1900 to 2099 that stand alone in the stem (in brackets or between spaces). `name` is the stem before the year, trimmed of spaces, `-` and brackets. With no year, `name` is the stem up to the first of these words standing alone, in any case: `2160p`, `1080p`, `720p`, `480p`, `bluray`, `remux`, `web`, `webrip`, `hdr`, `uhd`, `x264`, `x265`, `hevc`. An empty `name` becomes the whole stem.

- [ ] **Step 1: Write the failing tests**

```ts
import { describe, expect, it } from "vitest";
import { VIDEO_FILE, factsOf, titleOf } from "../src/daevo/facts.js";

const HDR10 = { format: { format_name: "matroska,webm", duration: "7200.500000", bit_rate: "62400000" }, streams: [
  { codec_type: "video", codec_name: "mjpeg", disposition: { attached_pic: 1 } },
  { codec_type: "video", codec_name: "hevc", profile: "Main 10", width: 3840, height: 2160, avg_frame_rate: "24000/1001", pix_fmt: "yuv420p10le",
    color_primaries: "bt2020", color_transfer: "smpte2084", color_space: "bt2020nc", disposition: { default: 1 },
    side_data_list: [{ side_data_type: "Mastering display metadata", max_luminance: "10000000/10000", min_luminance: "50/10000" },
                     { side_data_type: "Content light level metadata", max_content: 1000, max_average: 400 }] },
  { codec_type: "audio", codec_name: "truehd", channels: 8, channel_layout: "7.1", tags: { language: "eng", title: "Main" }, disposition: { default: 1 } },
  { codec_type: "audio", codec_name: "dts", profile: "DTS-HD MA", channels: 6, tags: { language: "und" }, disposition: { default: 0 } },
  { codec_type: "audio", codec_name: "ac3", channels: 6, disposition: {} },
  { codec_type: "subtitle", codec_name: "hdmv_pgs_subtitle", tags: { language: "eng" }, disposition: { forced: 1 } },
  { codec_type: "subtitle", codec_name: "subrip", disposition: { default: 1 } },
  { codec_type: "subtitle", codec_name: "something_new", disposition: {} },
] };

describe("a video's facts", () => {
  it("reads an HDR10 film as ffprobe tells it", () => {
    const f = factsOf(HDR10)!;
    expect(f).toMatchObject({ container: "matroska,webm", seconds: 7200.5, bitRate: 62400000 });
    expect(f.video).toEqual({ codec: "hevc", profile: "Main 10", width: 3840, height: 2160, fps: 23.976, bitDepth: 10, chroma: "4:2:0",
      primaries: "bt2020", transfer: "smpte2084", matrix: "bt2020nc", hdr: "hdr10", dolbyVision: null,
      mastering: { maxNits: 1000, minNits: 0.005 }, light: { maxCll: 1000, maxFall: 400 } });
    expect(f.audio).toEqual([
      { codec: "truehd", profile: null, channels: 8, layout: "7.1", language: "eng", title: "Main", lossless: true, first: true },
      { codec: "dts", profile: "DTS-HD MA", channels: 6, layout: null, language: null, title: null, lossless: true, first: false },
      { codec: "ac3", profile: null, channels: 6, layout: null, language: null, title: null, lossless: false, first: false }]);
    expect(f.subs.map((s) => [s.codec, s.text, s.forced, s.first])).toEqual([
      ["hdmv_pgs_subtitle", false, true, false], ["subrip", true, false, true], ["something_new", null, false, false]]);
  });
  it("knows Dolby Vision, HDR10+ and HLG by what the file says", () => {
    const v = HDR10.streams[1], only = (video: object) => ({ format: {}, streams: [video] });
    const dv = factsOf(only({ ...v, side_data_list: [{ side_data_type: "DOVI configuration record", dv_profile: 8, dv_level: 6, dv_bl_signal_compatibility_id: 1 }] }))!;
    expect(dv.video.hdr).toBe("dolby vision");
    expect(dv.video.dolbyVision).toEqual({ profile: 8, level: 6, compatibility: 1 });
    expect(factsOf(HDR10, { frames: [{ side_data_list: [{ side_data_type: "HDR Dynamic Metadata SMPTE2094-40 (HDR10+)" }] }] })!.video.hdr).toBe("hdr10+");
    expect(factsOf(only({ ...v, color_transfer: "arib-std-b67" }))!.video.hdr).toBe("hlg");
    expect(factsOf(only({ ...v, color_transfer: "bt709" }))!.video.hdr).toBe("sdr");
  });
  it("leaves out what the file does not say", () => {
    const f = factsOf({ streams: [{ codec_type: "video", codec_name: "h264", width: 1920, height: 1080, avg_frame_rate: "0/0", color_transfer: "unknown" }] })!;
    expect(f).toMatchObject({ container: null, seconds: null, bitRate: null, audio: [], subs: [] });
    expect(f.video).toMatchObject({ profile: null, fps: null, bitDepth: null, chroma: null, primaries: null, transfer: null, matrix: null, hdr: null, mastering: null, light: null });
    expect(factsOf({ streams: [{ codec_type: "video", codec_name: "h264", width: 1920, height: 1080, pix_fmt: "yuv420p" }] })!.video).toMatchObject({ bitDepth: 8, chroma: "4:2:0" });
  });
  it("answers null for what is not a video", () => {
    for (const bad of [null, "text", 7, {}, { streams: "no" }, { streams: [{ codec_type: "audio", codec_name: "flac" }] },
                       { streams: [{ codec_type: "video", codec_name: "mjpeg", disposition: { attached_pic: 1 } }] }])
      expect(factsOf(bad)).toBeNull();
  });
});

describe("a video's title", () => {
  it.each([
    ["Lanterns/Season 01/Lanterns - S01E02 - The Ferry.mkv", { kind: "episode", show: "Lanterns", season: 1, episode: 2, name: "The Ferry" }],
    ["Lanterns/lanterns.s03e11.2160p.web.mkv", { kind: "episode", show: "lanterns", season: 3, episode: 11, name: "2160p web" }],
    ["Lanterns/Season 02/S02E04.mkv", { kind: "episode", show: "Lanterns", season: 2, episode: 4, name: null }],
    ["Films/The Long Tide (1999).mkv", { kind: "film", name: "The Long Tide", year: 1999 }],
    ["The.Long.Tide.1999.2160p.UHD.BluRay.REMUX.mkv", { kind: "film", name: "The Long Tide", year: 1999 }],
    ["Harbour_Lights_1080p_x265.mp4", { kind: "film", name: "Harbour Lights", year: null }],
    ["2001 Nights (2019).mkv", { kind: "film", name: "2001 Nights", year: 2019 }],
    ["clip.mkv", { kind: "film", name: "clip", year: null }],
    ["1080p.mkv", { kind: "film", name: "1080p", year: null }],
  ])("%s", (path, title) => { expect(titleOf(path)).toEqual(title); });
  it("knows a video file by its ending", () => {
    for (const yes of ["a.mkv", "a.MP4", "a.m2ts", "a.webm"]) expect(VIDEO_FILE.test(yes)).toBe(true);
    for (const no of ["a.srt", "a.nfo", "a.mkv.part", "mkv"]) expect(VIDEO_FILE.test(no)).toBe(false);
  });
});
```

- [ ] **Step 2: Run them and see them fail**

Run: `cd server && npx vitest run test/daevo_facts.test.ts`
Expected: FAIL, the module is not found.

- [ ] **Step 3: Write `server/src/daevo/facts.ts`** to the interface and the two rule lists above.

- [ ] **Step 4: Run the tests, the layout test and the types**

Run: `cd server && npx vitest run test/daevo_facts.test.ts test/layout.test.ts && npm run typecheck`
Expected: PASS, no type errors. Name `facts.ts` in `LAYOUT.md`'s `src/daevo/` row.

- [ ] **Step 5: Commit**

```bash
git add -- server/src/daevo/facts.ts server/test/daevo_facts.test.ts LAYOUT.md
git commit -m "C-860: a video's facts as ffprobe tells them, and its title from its path" -- server/src/daevo/facts.ts server/test/daevo_facts.test.ts LAYOUT.md
```

---

### Task 2: The library on the hub

**Files:**
- Create: `server/src/daevo/library.ts`
- Modify: `server/src/daevo/http.ts`, `server/src/api.ts` (the `DAEVO` object), `LAYOUT.md`
- Test: `server/test/daevo_library.test.ts`, `server/test/daevo_http.test.ts`

**Interfaces:**
- Consumes: `Facts`, `Title`, `titleOf`, `VIDEO_FILE` from Task 1; `cleanNodeId`, `cleanNodeName` from `server/src/shared/nodes.js`.
- Produces (hub only):

```ts
export const OFFER_MOST = 50, GONE_MOST = 500, FACTS_MOST = 16 * 1024, PATH_MOST = 1024;
export type Held = { path: string; size: number; mtime: number };
export type Video = { id: string; node: string; nodeName: string; path: string; size: number; title: Title; facts: Facts; added: number; seen: number };
export class Library {
  constructor(store: Store);
  held(node: string): Held[];
  /** keeps each item it can; `refused` counts the ones it could not */
  offer(node: string, name: string, add: unknown, gone: unknown): { kept: number; refused: number; gone: number };
  list(): Video[];                 // by title: films by name then year, episodes by show, season, episode
  one(id: string): Video | null;
  forget(node: string): number;    // every video of that node; how many
}
```

Table: `daevo_videos(id TEXT PRIMARY KEY, node TEXT NOT NULL, node_name TEXT NOT NULL, path TEXT NOT NULL, size INTEGER NOT NULL, mtime INTEGER NOT NULL, facts TEXT NOT NULL, added INTEGER NOT NULL, seen INTEGER NOT NULL, UNIQUE(node, path))`. A video's `id` is the first 16 hex characters of the SHA-256 of the node's id, a NUL, and the path. `title` is worked out by the hub with `titleOf(path)` each time it answers; a worker's own idea of a title is never kept.

`offer` rules. `add` must be an array of at most `OFFER_MOST` and `gone` an array of at most `GONE_MOST`; anything else throws `"offer"`. Each item of `add` is `{ path, size, mtime, facts }` and is **refused, alone**, unless: `path` is a string of 1 to `PATH_MOST` characters that matches `VIDEO_FILE`, does not start with `/`, has no NUL and no part equal to `..` or `.`; `size` and `mtime` are whole numbers of 0 or more; `facts` is an object whose `video.codec` is a string and whose JSON is at most `FACTS_MOST` characters. A kept item replaces the row of the same node and path, keeps that row's `added`, and sets `seen` to now. Each string in `gone` removes the row of that node and path. All of one call happens in one `together`.

Routes, added to `daevoApi`:

| Request | Who | Answer |
|---|---|---|
| `GET /api/daevo/library` | a TV, a phone, the hub's own machine | `{ videos: Video[] }` |
| `GET /api/daevo/library/<id>` | the same | `{ video: Video }`, or 404 `"not here"` |
| `GET /api/daevo/library/held?node=<id>` | a phone's key (a worker pairs as one), the hub's own machine | `{ held: Held[] }` |
| `POST /api/daevo/library/offer {node, name, add?, gone?}` | the same | what `offer` answers |
| `POST /api/daevo/library/forget {node}` | the same | `{ forgotten: number }` |

A TV's key on `held`, `offer` or `forget` is 403. `node` goes through `cleanNodeId` and `name` through `cleanNodeName(name, node)`. Refusal `"offer"` is 400. `held` is matched before `<id>`.

- [ ] **Step 1: Write the failing tests**

`server/test/daevo_library.test.ts`:

```ts
import { describe, expect, it } from "vitest";
import { Library, OFFER_MOST } from "../src/daevo/library.js";
import { Store } from "../src/shared/db.js";

const FACTS = { container: "matroska,webm", seconds: 60, bitRate: 1000, audio: [], subs: [],
  video: { codec: "hevc", profile: null, width: 3840, height: 2160, fps: 24, bitDepth: 10, chroma: "4:2:0", primaries: null, transfer: null, matrix: null, hdr: null, dolbyVision: null, mastering: null, light: null } };
const item = (path: string, size = 10, mtime = 5) => ({ path, size, mtime, facts: FACTS });
const fresh = () => { const store = new Store(":memory:"); return { store, L: new Library(store) }; };

describe("DAEVO's library", () => {
  it("keeps what a node offers, and answers it by title", () => {
    const { L } = fresh();
    expect(L.offer("den", "Den", [item("Lanterns/Season 01/Lanterns - S01E02.mkv"), item("The Long Tide (1999).mkv"), item("Lanterns/Season 01/Lanterns - S01E01.mkv")], [])).toEqual({ kept: 3, refused: 0, gone: 0 });
    const list = L.list();
    expect(list.map((v) => v.path)).toEqual(["The Long Tide (1999).mkv", "Lanterns/Season 01/Lanterns - S01E01.mkv", "Lanterns/Season 01/Lanterns - S01E02.mkv"]);
    expect(list[0]).toMatchObject({ id: expect.stringMatching(/^[0-9a-f]{16}$/), node: "den", nodeName: "Den", size: 10, title: { kind: "film", name: "The Long Tide", year: 1999 }, facts: FACTS });
    expect(L.one(list[0].id)).toEqual(list[0]);
    expect(L.one("0000000000000000")).toBeNull();
    expect(L.held("den")).toHaveLength(3);
    expect(L.held("attic")).toEqual([]);
  });
  it("gives the same path on two nodes two ids", () => {
    const { L } = fresh();
    L.offer("den", "Den", [item("a.mkv")], []); L.offer("attic", "Attic", [item("a.mkv")], []);
    expect(new Set(L.list().map((v) => v.id)).size).toBe(2);
  });
  it("replaces a changed file and keeps when it was first added", () => {
    const { store, L } = fresh();
    L.offer("den", "Den", [item("a.mkv", 10, 5)], []);
    const first = L.list()[0];
    store.now = () => first.added + 1000;
    L.offer("den", "Den", [item("a.mkv", 20, 6)], []);
    expect(L.list()).toHaveLength(1);
    expect(L.list()[0]).toMatchObject({ id: first.id, size: 20, added: first.added, seen: first.added + 1000 });
    expect(L.held("den")).toEqual([{ path: "a.mkv", size: 20, mtime: 6 }]);
  });
  it("lets go of what a node says is gone, and of a whole node", () => {
    const { L } = fresh();
    L.offer("den", "Den", [item("a.mkv"), item("b.mkv")], []); L.offer("attic", "Attic", [item("c.mkv")], []);
    expect(L.offer("den", "Den", [], ["a.mkv", "never.mkv"])).toEqual({ kept: 0, refused: 0, gone: 1 });
    expect(L.forget("den")).toBe(1);
    expect(L.list().map((v) => v.path)).toEqual(["c.mkv"]);
  });
  it("refuses one bad item and keeps the rest", () => {
    const { L } = fresh();
    const bad = [item("../up.mkv"), item("/abs.mkv"), item("a/./b.mkv"), item("nul\0.mkv"), item("notes.txt"), item("x".repeat(1021) + ".mkv"),
      { ...item("neg.mkv"), size: -1 }, { ...item("half.mkv"), mtime: 1.5 }, { ...item("nofacts.mkv"), facts: {} },
      { ...item("big.mkv"), facts: { ...FACTS, pad: "x".repeat(17000) } }, null, "text"];
    expect(L.offer("den", "Den", [...bad, item("good.mkv")], [])).toEqual({ kept: 1, refused: bad.length, gone: 0 });
    expect(L.list().map((v) => v.path)).toEqual(["good.mkv"]);
  });
  it("refuses an offer that is not lists, or is too long", () => {
    const { L } = fresh();
    expect(() => L.offer("den", "Den", "no", [])).toThrow("offer");
    expect(() => L.offer("den", "Den", [], "no")).toThrow("offer");
    expect(() => L.offer("den", "Den", Array.from({ length: OFFER_MOST + 1 }, (_, i) => item(`${i}.mkv`)), [])).toThrow("offer");
  });
});
```

If `Store.now` cannot be assigned in the test, use the way `daevo_taste.test.ts` moves the clock. Add to `daevo_http.test.ts`:

```ts
it("takes a node's offer and answers the library to a TV", async () => {
  const facts = { video: { codec: "hevc" } };
  const offered = await call("POST", "/api/daevo/library/offer", PHONE, { node: "Den Mac!", name: "Den", add: [{ path: "The Long Tide (1999).mkv", size: 10, mtime: 5, facts }] });
  expect(offered.body).toEqual({ kept: 1, refused: 0, gone: 0 });
  expect((await call("GET", "/api/daevo/library/held?node=DenMac", PHONE)).body.held).toEqual([{ path: "The Long Tide (1999).mkv", size: 10, mtime: 5 }]);
  const key = await pairTv("tv-library");
  const seen = await fromHome(() => call("GET", "/api/daevo/library", key));
  expect(seen.body.videos).toHaveLength(1);
  expect((await fromHome(() => call("GET", `/api/daevo/library/${seen.body.videos[0].id}`, key))).body.video.title).toEqual({ kind: "film", name: "The Long Tide", year: 1999 });
  expect((await fromHome(() => call("GET", "/api/daevo/library/0000000000000000", key))).status).toBe(404);
  for (const [m, p, b] of [["GET", "/api/daevo/library/held?node=DenMac", undefined], ["POST", "/api/daevo/library/offer", { node: "x", add: [] }], ["POST", "/api/daevo/library/forget", { node: "DenMac" }]] as const)
    expect((await fromHome(() => call(m, p, key, b))).status).toBe(403);
  expect((await call("POST", "/api/daevo/library/offer", PHONE, { node: "DenMac", add: "no" })).status).toBe(400);
  expect((await call("POST", "/api/daevo/library/forget", PHONE, { node: "DenMac" })).body).toEqual({ forgotten: 1 });
});
```

- [ ] **Step 2: Run them and see them fail**

Run: `cd server && npx vitest run test/daevo_library.test.ts test/daevo_http.test.ts`
Expected: FAIL: the module is not found, and the routes answer 404.

- [ ] **Step 3: Write `library.ts`, add `library: Library` to `Daevo`, build it in `api.ts` beside `Taste`, and add the five routes** with their gates. Update `http.ts`'s header list of routes.

- [ ] **Step 4: Run every DAEVO test, the layout test and the types**

Run: `cd server && npx vitest run test/daevo_library.test.ts test/daevo_http.test.ts test/daevo_facts.test.ts test/layout.test.ts && npm run typecheck`
Expected: PASS, no type errors.

- [ ] **Step 5: Commit**

```bash
git add -- server/src/daevo/library.ts server/test/daevo_library.test.ts
git commit -m "C-860: the library on the hub: what each node offers, by title" -- server/src/daevo/library.ts server/src/daevo/http.ts server/src/api.ts server/test/daevo_library.test.ts server/test/daevo_http.test.ts LAYOUT.md
```

---

### Task 3: The scan

**Files:**
- Create: `server/src/daevo/scan.ts`
- Test: `server/test/daevo_scan.test.ts`
- Modify: `LAYOUT.md`

**Interfaces:**
- Consumes: `Facts`, `factsOf`, `VIDEO_FILE` from Task 1; `Held`, `OFFER_MOST`, `GONE_MOST` from Task 2, imported from `library.js` (a worker may load that file; the phone's bundle never does).
- Produces (runs on a worker; uses `node:` modules; never imported by the hub's request path or the phone's bundle):

```ts
export const FOUND_FFPROBE: string | undefined;   // the first that exists of /opt/homebrew/bin/ffprobe, /usr/local/bin/ffprobe, /usr/bin/ffprobe
export const DEPTH_MOST = 8, PROBE_MS = 60_000;
/** every video file under `dir`, paths relative to it with "/" between parts; null when `dir` cannot be read */
export function walk(dir: string): Held[] | null;
/** a file's facts from ffprobe, or null when it cannot be read as a video */
export function probe(file: string, ffprobe?: string): Promise<Facts | null>;
export type Hub = { held: () => Promise<Held[]>; offer: (add: unknown[], gone: string[]) => Promise<unknown> };
export type Scanned = { seen: number; added: number; gone: number; failed: number; skipped: string | null };
export function scanOnce(o: { dir: string; hub: Hub; probe?: (file: string) => Promise<Facts | null>; rest?: () => boolean; log?: (line: string) => void }): Promise<Scanned>;
```

`walk`: does not follow symbolic links, skips names starting with `.`, goes at most `DEPTH_MOST` folders deep, keeps files matching `VIDEO_FILE`, and answers `mtime` as whole milliseconds. A folder inside that cannot be read is skipped; only `dir` itself unreadable answers `null`.

`probe` runs ffprobe twice with `execFile`, each with `PROBE_MS`: `-v error -print_format json -show_format -show_streams <file>`, then `-v error -print_format json -select_streams v:0 -read_intervals %+#1 -show_frames -show_entries frame=side_data_list <file>`. The second failing is not a failure: the facts are made from the first alone. The first failing, or `factsOf` answering `null`, is `null`.

`scanOnce`, in order:

1. `walk(dir)`. `null`: answer `skipped: "the folder cannot be read"` and send nothing.
2. `hub.held()`. If the walk found no videos and the hub holds any: answer `skipped: "the folder is empty and the hub holds videos from it"` and send nothing.
3. A walked file is **new** when the hub holds no row of its path with the same `size` and `mtime`. Probe each new file, one at a time. Before each, while `rest()` is true, wait 15 seconds and ask again. A `null` probe counts in `failed`.
4. Offer the probed ones in calls of at most `OFFER_MOST`.
5. **Gone** is every path the hub holds that the walk did not find, and every path whose probe failed while the hub holds an older row of it. Offer them in calls of at most `GONE_MOST`.
6. Answer the counts; `seen` is how many the walk found.

- [ ] **Step 1: Write the failing tests**

```ts
import { execFileSync } from "node:child_process";
import { mkdirSync, mkdtempSync, rmSync, symlinkSync, utimesSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { afterAll, describe, expect, it } from "vitest";
import type { Held } from "../src/daevo/library.js";
import { FOUND_FFPROBE, probe, scanOnce, walk } from "../src/daevo/scan.js";
import { FOUND_FFMPEG } from "../src/machine/voice.js";

const made: string[] = [];
const folder = (files: Record<string, string>) => {
  const dir = mkdtempSync(join(tmpdir(), "daevo-scan-")); made.push(dir);
  for (const [p, body] of Object.entries(files)) { mkdirSync(join(dir, p, ".."), { recursive: true }); writeFileSync(join(dir, p), body); utimesSync(join(dir, p), 1000, 1000); }
  return dir;
};
afterAll(() => { for (const d of made) rmSync(d, { recursive: true, force: true }); });
const FACTS = { container: null, seconds: null, bitRate: null, audio: [], subs: [], video: { codec: "hevc" } } as any;
const hubOf = (held: Held[]) => { const calls: { add: any[]; gone: string[] }[] = [];
  return { calls, hub: { held: async () => held, offer: async (add: unknown[], gone: string[]) => { calls.push({ add: add as any[], gone }); } } }; };

describe("the scan of an offered folder", () => {
  it("walks video files only, by their path from the folder", () => {
    const dir = folder({ "a.mkv": "aa", "Show/Season 01/e1.mp4": "b", "notes.txt": "c", ".hidden/x.mkv": "d", ".y.mkv": "e" });
    symlinkSync(join(dir, "Show"), join(dir, "Link"));
    expect(walk(dir)!.sort((x, y) => x.path.localeCompare(y.path))).toEqual([{ path: "a.mkv", size: 2, mtime: 1_000_000 }, { path: "Show/Season 01/e1.mp4", size: 1, mtime: 1_000_000 }]);
    expect(walk(join(dir, "missing"))).toBeNull();
  });
  it("probes only what is new or changed, and offers it", async () => {
    const dir = folder({ "a.mkv": "aa", "b.mkv": "bb", "c.mkv": "cc" }), probed: string[] = [];
    const { hub, calls } = hubOf([{ path: "a.mkv", size: 2, mtime: 1_000_000 }, { path: "b.mkv", size: 9, mtime: 1_000_000 }, { path: "old.mkv", size: 1, mtime: 1 }]);
    const r = await scanOnce({ dir, hub, probe: async (f) => { probed.push(f); return FACTS; } });
    expect(probed.sort()).toEqual([join(dir, "b.mkv"), join(dir, "c.mkv")]);
    expect(r).toEqual({ seen: 3, added: 2, gone: 1, failed: 0, skipped: null });
    expect(calls.flatMap((c) => c.add).map((v) => v.path).sort()).toEqual(["b.mkv", "c.mkv"]);
    expect(calls.flatMap((c) => c.add)[0]).toMatchObject({ size: 2, mtime: 1_000_000, facts: FACTS });
    expect(calls.flatMap((c) => c.gone)).toEqual(["old.mkv"]);
  });
  it("sends nothing when the folder cannot be read, or is empty while the hub holds videos", async () => {
    const a = hubOf([{ path: "a.mkv", size: 2, mtime: 1 }]);
    expect((await scanOnce({ dir: "/no/such/folder/anywhere", hub: a.hub, probe: async () => FACTS })).skipped).toBe("the folder cannot be read");
    const b = hubOf([{ path: "a.mkv", size: 2, mtime: 1 }]);
    expect((await scanOnce({ dir: folder({ "notes.txt": "x" }), hub: b.hub, probe: async () => FACTS })).skipped).toBe("the folder is empty and the hub holds videos from it");
    expect([...a.calls, ...b.calls]).toEqual([]);
  });
  it("offers nothing and is not skipped when the folder and the hub are both empty", async () => {
    const { hub, calls } = hubOf([]);
    expect(await scanOnce({ dir: folder({}), hub, probe: async () => FACTS })).toEqual({ seen: 0, added: 0, gone: 0, failed: 0, skipped: null });
    expect(calls).toEqual([]);
  });
  it("goes on past a file it cannot read, and lets go of the copy the hub held", async () => {
    const dir = folder({ "bad.mkv": "zz", "new-bad.mkv": "y", "good.mkv": "gg" });
    const { hub, calls } = hubOf([{ path: "bad.mkv", size: 1, mtime: 1 }]);
    const r = await scanOnce({ dir, hub, probe: async (f) => (f.endsWith("good.mkv") ? FACTS : null) });
    expect(r).toEqual({ seen: 3, added: 1, gone: 1, failed: 2, skipped: null });
    expect(calls.flatMap((c) => c.gone)).toEqual(["bad.mkv"]);
  });
  it("offers in calls of fifty", async () => {
    const dir = folder(Object.fromEntries(Array.from({ length: 120 }, (_, i) => [`${i}.mkv`, "x"])));
    const { hub, calls } = hubOf([]);
    await scanOnce({ dir, hub, probe: async () => FACTS });
    expect(calls.map((c) => c.add.length)).toEqual([50, 50, 20]);
  });
  it("waits while the machine should rest", async () => {
    const dir = folder({ "a.mkv": "a" }), { hub } = hubOf([]);
    const r = await scanOnce({ dir, hub, probe: async () => FACTS, rest: () => false });
    expect(r.added).toBe(1);
  });
  it.skipIf(!FOUND_FFPROBE || !FOUND_FFMPEG)("reads a real file's facts with ffprobe", async () => {
    const dir = folder({}), file = join(dir, "clip.mkv");
    execFileSync(FOUND_FFMPEG!, ["-v", "error", "-f", "lavfi", "-i", "testsrc=size=320x240:rate=24:duration=1", "-c:v", "mpeg4", file]);
    const f = (await probe(file))!;
    expect(f.video).toMatchObject({ codec: "mpeg4", width: 320, height: 240, fps: 24 });
    expect(f.container).toContain("matroska");
    writeFileSync(join(dir, "not.mkv"), "this is not a video");
    expect(await probe(join(dir, "not.mkv"))).toBeNull();
  });
});
```

The "waits while the machine should rest" test only proves `rest` is accepted without a wait when it is false; write a second one with vitest's fake timers that makes `rest` answer true once and then false, advances 15 seconds, and sees the probe happen only after.

- [ ] **Step 2: Run them and see them fail**

Run: `cd server && npx vitest run test/daevo_scan.test.ts`
Expected: FAIL, the module is not found.

- [ ] **Step 3: Write `server/src/daevo/scan.ts`** to the interface and the six steps above.

- [ ] **Step 4: Run the tests, the layout test and the types**

Run: `cd server && npx vitest run test/daevo_scan.test.ts test/layout.test.ts && npm run typecheck`
Expected: PASS (the real-file test runs where ffmpeg and ffprobe are found, and is skipped elsewhere), no type errors. Name `scan.ts` in `LAYOUT.md`'s row as the worker's.

- [ ] **Step 5: Commit**

```bash
git add -- server/src/daevo/scan.ts server/test/daevo_scan.test.ts LAYOUT.md
git commit -m "C-860: the scan of an offered folder: each video read once, where it lies" -- server/src/daevo/scan.ts server/test/daevo_scan.test.ts LAYOUT.md
```

---

### Task 4: The mesh worker offers a folder, and the page that says how

**Files:**
- Modify: `server/src/machine/mesh_worker_main.ts`, `hub/mesh.sh`
- Create: `docs/DAEVO.md`
- Modify: `LAYOUT.md` if its `docs/` part lists each page

**Interfaces:**
- Consumes: `scanOnce`, `FOUND_FFPROBE` from Task 3; the worker's own `HUB`, `auth`, `ID`, `NAME`, `say` and `underPressure`.

Behaviour. Two settings from the environment, written into the worker's header comment beside the others: `MESH_MEDIA_DIR`, the folder of videos this machine offers to DAEVO (unset: it offers none, and nothing below runs), and `MESH_MEDIA_EVERY_MIN`, minutes between scans (default 30, never under 5). With `MESH_MEDIA_DIR` set and ffprobe found, the worker scans once 10 seconds after it starts and then at that interval, never two scans at once. Its `Hub` is `GET /api/daevo/library/held?node=<ID>` and `POST /api/daevo/library/offer {node: ID, name: NAME, add, gone}`, each with the worker's key and a 60 second limit. `rest` is `() => underPressure().yes`. After each scan it says one line: the counts, or why it was skipped. A scan that throws (the hub away, its key refused) is said in one line and tried again at the next interval; it never stops the worker's other work. With `MESH_MEDIA_DIR` set and no ffprobe, it says so once and does not scan.

`hub/mesh.sh install`: when `MESH_MEDIA_DIR` (and `MESH_MEDIA_EVERY_MIN`) are set in the caller's environment, they are kept in the environment file the worker starts from, the way the script keeps its other settings; its header comment says so.

`docs/DAEVO.md`: a short page in the voice of the other pages in `docs/`. What DAEVO's hub side is; the routes under `/api/daevo/` with who may call each (the party, members, watching, ratings, TVs, the library); how a TV pairs (`POST /api/pair` with `only: "tv"`); how a machine offers a folder of videos (`MESH_MEDIA_DIR`, then `hub/mesh.sh install` or `restart`), that files are read where they lie and never copied, and that playing them is not built yet. Every word DRAFT.

- [ ] **Step 1: Make the worker's media loop a function that can be tested.** In `scan.ts` add `export function everyMinutes(v: unknown): number` (30 when unset or not a number; at least 5) and `export function hubFor(o: { hub: string; key: string; node: string; name: string; fetch?: typeof fetch }): Hub`, and test both in `daevo_scan.test.ts`:

```ts
it("reads the minutes between scans", () => {
  expect([undefined, "", "abc", "2", "5", "45"].map(everyMinutes)).toEqual([30, 30, 30, 5, 5, 45]);
});
it("asks the hub for what it holds and offers to it, as this node", async () => {
  const asked: { url: string; method: string; auth: string; body: any }[] = [];
  const fake = (async (url: any, init: any) => { asked.push({ url: String(url), method: init?.method ?? "GET", auth: init?.headers?.authorization, body: init?.body ? JSON.parse(init.body) : null });
    return new Response(JSON.stringify({ held: [{ path: "a.mkv", size: 1, mtime: 2 }] }), { status: 200 }); }) as typeof fetch;
  const hub = hubFor({ hub: "http://hub:4730", key: "k", node: "den mac", name: "Den", fetch: fake });
  expect(await hub.held()).toEqual([{ path: "a.mkv", size: 1, mtime: 2 }]);
  await hub.offer([{ path: "b.mkv" }], ["c.mkv"]);
  expect(asked[0]).toMatchObject({ url: "http://hub:4730/api/daevo/library/held?node=den%20mac", method: "GET", auth: "Bearer k" });
  expect(asked[1]).toMatchObject({ url: "http://hub:4730/api/daevo/library/offer", method: "POST", body: { node: "den mac", name: "Den", add: [{ path: "b.mkv" }], gone: ["c.mkv"] } });
});
it("throws when the hub refuses", async () => {
  const hub = hubFor({ hub: "http://hub:4730", key: "k", node: "den", name: "Den", fetch: (async () => new Response("{}", { status: 403 })) as typeof fetch });
  await expect(hub.held()).rejects.toThrow("403");
});
```

- [ ] **Step 2: Run them and see them fail**

Run: `cd server && npx vitest run test/daevo_scan.test.ts`
Expected: FAIL, `everyMinutes` and `hubFor` are not exported.

- [ ] **Step 3: Write `everyMinutes` and `hubFor`, then the loop in `mesh_worker_main.ts`** using them, and the two settings in its header.

- [ ] **Step 4: Change `hub/mesh.sh`** as above. Run: `bash -n hub/mesh.sh`. Expected: no output, exit 0.

- [ ] **Step 5: Write `docs/DAEVO.md`.**

- [ ] **Step 6: Run everything**

Run: `cd server && npx vitest run test/daevo_scan.test.ts test/layout.test.ts && npm run typecheck`, then the full `npm test` once (see Global Constraints).
Expected: PASS, no type errors.

- [ ] **Step 7: Prove it end to end, by hand, without touching any running service.** In the worktree, with a scratch folder holding one clip made by ffmpeg as the scan test makes it: start a hub on a spare port with a scratch database (`DATABASE=<scratch>/hub.db PORT=4791` or as `server/src/shared/config.ts` names them), pair a key, then run `MESH_HUB=http://127.0.0.1:4791 MESH_KEY=<that key> MESH_NAME=scratch MESH_MEDIA_DIR=<scratch folder> node --import tsx src/machine/mesh_worker_main.ts` for 20 seconds. Expected: the worker says one scan line with `added 1`, and `GET /api/daevo/library` on that hub answers the clip with `codec` `mpeg4`. Stop both by their process ids. Put the two lines in the report.

- [ ] **Step 8: Commit**

```bash
git add -- docs/DAEVO.md
git commit -m "C-860: a mesh worker offers a folder of videos to DAEVO; the page that says how" -- server/src/machine/mesh_worker_main.ts server/src/daevo/scan.ts server/test/daevo_scan.test.ts hub/mesh.sh docs/DAEVO.md LAYOUT.md
```

---

## After it merges (the user's word needed; not a task)

Switching it on for the household changes a running service on roverbyteseer: set `MESH_MEDIA_DIR` to the films' folder in the mesh worker's environment and restart that one worker. Nothing new is installed and no new program starts, but it is the main server's always-on worker, so the user says when, and where the films are.
