# The Tiiny iOS App Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** An iPhone app that talks to a Tiiny from anywhere, with a DAEMONS mode where each daemon has its own colours, mind, voice and songs.

**Architecture:** A Python gateway beside the Tiiny holds its key, pairs phones, passes only listed routes and falls back to other minds at home. An Expo app talks to that gateway and, last, to the iPhone's own AI. Daemon data is copied by a tool from `daemons-companion`.

**Tech Stack:** Python 3.9+ standard library (`unittest`); Expo 57, React Native 0.86, TypeScript 6, `expo-sqlite`, `expo-secure-store`, `expo-audio`; vitest.

**Spec:** `docs/superpowers/specs/2026-12-07-tiiny-ios-app-design.md` (DAEMONS repo). Read it with this.

## Global Constraints

- Repository `the-tiiny-daemons`, public, at `~/Projects/the-tiiny-daemons`; linked as `DAEMONS/tiiny`, gitignored. Nothing personal, no key, no secret of the game's, nothing of Nintendo's.
- Gateway: standard library only, Python 3.9+; binds 127.0.0.1; default port 4710. Logs a line a request, never a key or words.
- The gateway never passes shutdown, reboot, reset, Wi-Fi, account, password, vault, connector sign-in or tokens, or anything unlisted.
- Moods and traits run -10 to 10. Return to base: 4 hours. Rumination: at most 3 rounds (12 hours). Drift: 8 or beyond for 6 hours in 3 days = 1 point; at most 1 a day; within 4 of base.
- Fall back when refused, unreachable or silent for 20 s; never after the first words. Name any answerer but the Tiiny.
- Everything spoken passes `sayable()`. Every new player-facing word is DRAFT. No Tiiny logo; "unofficial" in the app and README.
- On the user's Tiiny: delete nothing, install nothing, and never unload a model in use. Leave port 4001's service alone. Check for 10 GB free before an iOS build.
- App name **Tiiny Daemons**, bundle `com.codemusic.tiinydaemons`, team `DR37K85CJL`.
- Commands are made only on the home computer's own page; only a person's typed words set one off, never a model's; no shell ever sees those words.
- TestFlight upload and the App Store Connect record wait for the user's yes.

## Review Focus

1. The connection drops mid-answer: the part that came is kept, once, with *Try again* (Task 7).
2. An address pasted with spaces, no `https://`, a trailing slash or `/v1`: it connects (Task 6).
3. The phone's clock goes back or changes zone: a mood never jumps or leaves -10..10 (Task 12).
4. The model's mood answer is not JSON, or is absurd: the mood is unchanged or clamped, the chat unharmed (Task 13).
5. The app is closed during a download: reopened, progress comes from the Tiiny, with no second download (Task 9).

## Files

```
gateway/tiinygate/  config.py phones.py routes.py upstream.py minds.py jobs.py commands.py page.py server.py standin.py __main__.py
                    actions/ one file a DO: script.py open_app.py web.py skill.py song.py sing.py video.py
gateway/tests/      one test file per module
app/src/net/        address.ts gateway.ts sse.ts          app/src/minds/  chain.ts phone.ts
app/src/store/      db.ts settings.ts                     app/src/mind/   types.ts mood.ts drift.ts words.ts score.ts
app/src/daemons/    catalog.ts prompt.ts                  app/src/theme/  theme.ts
app/src/commands/   match.ts run.ts                      shared/command_cases.json   (both matchers' tests)
app/src/voice/      speak.ts download.ts                  app/src/song/   own.ts full.ts
app/src/screens/    Connect AskDaemons Chat Tiiny Settings Choose Meet DaemonChat Profile MindSettings (.tsx)
app/modules/phone-mind/   the companion's daemons-mind, copied     app/vendor/companion/   copied files, never edited
app/data/           daemons.json songs.json sprites/ sung/         tools/  copy_daemons.py test_copy_daemons.py
docs/  tiiny-api.md  setup/README.md  setup/tailscale.md  setup/cloudflare.md
```

---

## Part 1: the gateway

### Task 1: The repository, and what the real Tiiny says

**Files:** Create the repository, `README.md`, `LICENSE` (as `daemons-companion`'s), `CLAUDE.md`, `.gitignore`, `docs/tiiny-api.md`. Modify in DAEMONS: `.gitignore`, `setup.sh`, `CLAUDE.md`.

**Produces:** `docs/tiiny-api.md`: for each route in Task 3, the real path, any `Host` header, and a trimmed sample reply (no keys, no personal data). Tasks 3, 9 and 16 read it.

- [ ] Create the public GitHub repository, clone it, add it to GitHub Desktop on roverbyteseer. The laptop's copy waits for its hold to lift.
- [ ] With read-only calls, record: models, models `?including_downloading=true`, store, NPU, agents (`Host: agents.api.tiiny`), connectors, and `/music/info`. The key is read by the script from the local cloud's own config, as `tiiny_voice_stream.py` does, and never printed.
- [ ] Agents: record whether TiinyOS's documents give a supported install call. Do not install one. None found: the app says *Use TiinyOS*.
- [ ] If ACE-Step is already loaded, make one 30 s song from ROVERCUB's melody as reference, and one with a `src_audio`/cover field to see whether it is refused; also one through ACE-Step on :8001 in cover mode if it answers. Send all three to the user to judge. If it is not loaded, record that and ask.
- [ ] Read Tailscale Funnel's and Cloudflare Tunnel's current pages; record address permanence, request time limits and cost.
- [ ] Commit both repositories.

### Task 2: Settings and pairing

**Files:** Create `config.py`, `phones.py`, `tests/test_config.py`, `tests/test_phones.py`.

**Produces:**
- `config.load(path) -> Config`, `config.save(path, Config)`; `Config(tiiny_url, tiiny_key, port, minds: list[Mind])`; `Mind(name, url, key, think, quick, speak, kind: "openai"|"acestep", leaves_home: bool)`. Default path `~/.tiiny-daemons/config.json`.
- `Phones(path, now=time.time)`: `.code(kind: "owner"|"chat") -> str`, `.pair(code, name) -> (key, kind) | None`, `.check(key) -> Phone | None`, `.list()`, `.revoke(name) -> bool`.
- `Limiter(now)`: `.ok(who) -> bool`, `.failed(who)`.

- [ ] Write failing tests: `test_file_is_0600`; `test_code_works_once`; `test_code_dies_after_600_seconds`; `test_only_hash_is_stored` (the key appears nowhere in the file); `test_revoked_key_refused`; `test_ten_failures_in_ten_minutes_blocks_all_pairing_for_ten_minutes` (a tunnel hides callers' addresses, so pairing is limited as a whole); `test_bad_keys_never_block_a_good_key`.
- [ ] Run `python3 -m unittest discover gateway/tests`; see them fail. Implement: codes are 8 characters from `23456789ABCDEFGHJKMNPQRSTUVWXYZ` by `secrets`; keys are `secrets.token_urlsafe(32)`, kept as SHA-256, compared with `hmac.compare_digest`. Run; pass. Commit.

### Task 3: The door: listed routes only, streamed

**Files:** Create `routes.py`, `upstream.py`, `server.py`, `standin.py`, `tests/test_routes.py`, `tests/test_server.py`.

**Consumes:** Task 2; `docs/tiiny-api.md`.
**Produces:** `routes.match(method, path) -> Route | None` with `Route.kind` `"open"|"chat"|"owner"`; `upstream.ask(base, key, method, path, body, timeout) -> streamed response`; `server.make(config, phones) -> ThreadingHTTPServer`; `standin.make(port)`, a pretend Tiiny. The app's whole API:

| Route | Who |
|---|---|
| `GET /health` -> `{"gateway":"tiiny-daemons","version":1}`; `POST /pair {code,name}` -> `{key,kind}` | open |
| `GET /status` -> `{tiiny, kind, minds:[{name,ok,leavesHome,think,speak,music}]}` | chat |
| `POST /v1/chat/completions`, `POST /v1/audio/speech`; `POST /jobs/song`, `GET /jobs/<id>`, `GET /jobs/<id>/file`; `GET /commands`, `POST /commands/<id>/run` (Task 18) | chat |
| `GET /tiiny/models`, `/store`, `/npu`, `/agents`, `/connectors` | chat |
| `POST /tiiny/models/<id>/download`, `/start`, `/stop`; `DELETE /tiiny/models/<id>` (also cancels a download) | owner |

- [ ] Write failing tests: each row reached by the right phone; `test_chat_phone_gets_403_on_owner_routes`; `test_no_key_gets_401`; `test_refused` over `/api/v1/sys/shutdown/`, `/api/v1/sys/reboot/`, `/api/v1/account/change_password`, `/v1/config/telegram`, `/tiiny/../api/v1/sys/reboot/`, `/tiiny/models/%2e%2e%2fx/start`, all 404 with nothing reaching the stand-in; `test_chat_streams` (first piece arrives before the stand-in sends its second); `test_body_over_16MB_413`; `test_log_has_no_key_or_words`; `test_connector_secrets_stripped` (status only: name and connected).
- [ ] Fail; implement (a model id matches `^[A-Za-z0-9][A-Za-z0-9._-]*(/[A-Za-z0-9][A-Za-z0-9._-]*)?$` after one unquote); pass; commit.

### Task 4: When the Tiiny is away

**Files:** Create `minds.py`, `jobs.py`, `tests/test_minds.py`, `tests/test_jobs.py`. Modify `server.py`.

**Produces:** `minds.chain(config, task: "think"|"quick"|"speak"|"music", allow: "tiiny"|"home"|"world") -> list[Target]`; `minds.run(targets, request, first_byte_s=20) -> (Target, stream)`. The phone sends `X-Allow` (default `home`) and `X-Task`; replies carry `X-Mind: tiiny` or the mind's name. `Mind.kind` gains `"singing"` (the door on :4003: `{recipe, bpm, notes, sung}`). `jobs.Jobs`: `.start(kind, work, owner_key_hash) -> id`, `work(report) -> Result(text, path, mime)`; `.get(id, owner_key_hash) -> {id, kind, state: "queued"|"making"|"done"|"failed", progress, by, text, mime, error}`; a job is seen only by the phone that began it. Jobs, since a tunnel may cut a request that is silent for minutes.

- [ ] Write failing tests: `test_tiiny_first`; `test_refused_goes_home`; `test_silent_20s_goes_home`; `test_started_stream_never_restarts_elsewhere`; `test_leaves_home_needs_world`; `test_x_mind_names_it`; `test_bad_request_400_is_not_retried`; `test_mind_gets_its_own_key_never_the_tiinys`; `test_one_job_of_a_kind_at_a_time`; `test_finished_file_deleted_after_six_hours`; `test_another_phone_cannot_see_a_job`; `test_acestep_mind_is_sent_cover_mode`.
- [ ] Fail; implement; pass; commit.

### Task 5: Set up by a stranger

**Files:** Create `__main__.py`, `docs/setup/*.md`, `tests/test_cli.py`.

**Produces:** `python3 -m tiinygate setup|serve|pair [--chat-only]|phones|revoke NAME|minds|start-at-login|demo`.

- [ ] Write failing tests: `test_setup_rejects_wrong_key`; `test_setup_offers_local_cloud_when_4000_answers` and writes `seer-home` for think and quick, never `seer-talk`; `test_pair_prints_code_and_ten_minutes`; `test_start_at_login_writes_launchd_systemd_or_task` (by platform, into a temporary folder).
- [ ] Fail; implement; pass.
- [ ] Write the guide: what you need; the Tiiny's address and key (TiinyOS > Settings > API Key); install; **no domain** (Tailscale Funnel) or **your own domain** (Cloudflare); pair a phone; add other minds; a lost phone; troubleshooting by the app's own messages. Follow it from a clean folder, fixing what trips. Commit.

### Task 18: Commands, on the home computer

**Files:** Create `commands.py`, `page.py`, `actions/__init__.py`, `actions/script.py`, `actions/open_app.py`, `actions/web.py`, `shared/command_cases.json`, tests. Modify `server.py`, `__main__.py` (`settings` opens the page), `docs/setup/commands.md`. Do it after Task 5.

**Consumes:** Tasks 2-4 (`Jobs`).
**Produces:**
```python
Rule(test: "starts"|"contains"|"ends"|"is", words: str)
Command(id, name, on, match: "any"|"all", rules: list[Rule], action: str, fields: dict, confirm: bool, who: "owner"|"everyone")
fits(command, text) -> str | None      # the rest of the message, once the first rule that fits is taken off; None: no fit
first(commands, text) -> tuple[Command, str] | None
class Action:                          # one file in actions/, found by itself
    name: str; title: str; fields: list[Field]          # Field(key, label, kind: "text"|"file"|"choice", choices)
    def run(self, fields, message, rest, daemon, report) -> Result
```
`GET /commands` gives a phone `{id, name, match, rules, confirm}` for those it may use, never `fields`. `POST /commands/<id>/run {text, daemon}` checks `who` and `fits` again, then starts a job. The page is a second server on 127.0.0.1:4711.

- [ ] Write `shared/command_cases.json` (`[{match, rules, text, rest}]`, `rest: null` for no fit), at least: each test; `any`; `all`; capitals; trailing punctuation; *cat* against *concatenate*; empty words never fit; curly apostrophes; accents; an empty rule list never fits.
- [ ] Write failing tests: every case; `test_first_wins`; `test_owner_command_before_builtin`; `test_chat_phone_cannot_run_owner_command`; `test_run_refused_when_text_does_not_fit`; `test_script_gets_words_on_stdin_as_json_only` (text `"; touch X; $(touch X)"` makes no X); `test_script_outside_folder_refused`, with `..` and a symlink; `test_script_killed_after_its_time`; `test_page_not_on_the_gateway_port`; `test_page_refuses_wrong_host_or_origin_or_missing_token`; `test_a_new_action_file_appears_on_the_page`; `test_owner_text_is_escaped_on_the_page`.
- [ ] Fail; implement. Scripts live in `~/.tiiny-daemons/scripts`, run as an argument list with no shell, 5 minutes unless set. The page: list, reorder, add, edit, on/off, and *Try it*. Pass; add each of the three kinds by hand on the page; commit.

**Part 1 is done when** `curl` through a public https address pairs, chats with the real Tiiny, and is refused `/api/v1/sys/reboot/`.

---

## Part 2: the app, regular mode

### Task 6: Connecting

**Files:** Create the Expo app, `address.ts`, `gateway.ts`, `settings.ts`, `Connect.tsx`, `AskDaemons.tsx`, tests.

**Produces:** `cleanAddress(raw) -> {url} | {error}`; `class Gateway(url, key)` with `status()`, `models()`, `store()`, `npu()`, `agents()`, `connectors()`, `download(id)`, `load(id)`, `unload(id)`, `remove(id)`, `chat(...)`, `speech(...)`, `startSong(...)`, `song(id)`; `pair(url, code, name)`; `ConnectError.kind: "not-found"|"not-gateway"|"bad-code"|"tiiny-away"`. Settings type: `{url, kind, daemons: boolean, models: {large, quick, voice, music}, instructions, profile: {name, picture, about}, away: {home, world, phone}, mind: MindConfig}`; the key in SecureStore only.

- [ ] Write failing tests: `cleanAddress` gives `https://a.example` for `" a.example/ "` and `"https://a.example/v1"`; keeps `http://192.168.1.5:4710`; refuses `http://a.example`; each `ConnectError.kind` from the matching reply.
- [ ] Fail; implement; pass. Screens: Connect, then *Do you play DAEMONS?*. A Tiiny that is away still finishes pairing, with a warning.
- [ ] Run in the simulator against `tiinygate demo`; screenshot; commit.

### Task 7: Chat

**Files:** Create `sse.ts`, `db.ts`, `Chat.tsx`, tests.

**Produces:** `readSse(stream, onDelta: (d: {text?, thinking?}) => void): Promise<void>`; db: `threads(mode, daemon?)`, `addMessage(thread, {role, text, by, state: "whole"|"partial"})`, `messages(thread)`; `fitTurns(messages, maxChars = 24000)`, newest first, always whole messages.

- [ ] Write failing tests: an SSE event split across two chunks; a UTF-8 character split across two chunks; `[DONE]`; `<think>` text goes to `thinking`; **dropped mid-answer leaves one partial message, and *Try again* replaces it**; `fitTurns` keeps the newest.
- [ ] Fail; implement with `expo/fetch`. Conversations, model picker (loaded thinkers), Stop, thinking switch, Copy; default instructions and profile as the system message. Pass; simulator; commit.

### Task 8: The iPhone pitches in

**Files:** Copy `daemons-mind` to `modules/phone-mind`; create `phone.ts`, `chain.ts`, tests. Modify `Chat.tsx`.

**Produces:** `ask({system, shortSystem, messages, model, task}, onDelta, signal): Promise<{text, by: "tiiny"|"phone"|string}>`.

- [ ] Write failing tests with a fake gateway and fake phone: gateway unreachable -> phone, `by: "phone"`, given `shortSystem`; phone off in Settings or unable -> the gateway's error shown; never after the first words; Stop is not a failure; `away` settings become `X-Allow`.
- [ ] Fail; implement; pass. A bubble not from the Tiiny says *answered by this iPhone* or the mind's name. Simulator with the gateway stopped; commit.

### Task 9: The TIINY tab and Settings

**Files:** Create `Tiiny.tsx`, `Settings.tsx`, `Profile.tsx`, `voice/download.ts`, tests.

**Produces:** `watchDownload(gateway, id, onProgress: (p: {fraction, secondsLeft}) => void): Promise<"done"|"failed"|"cancelled">`; `roomFor(npu, model): {fits: boolean, loaded: Model[]}`.

- [ ] Write failing tests: progress never goes backward and is smoothed over 30 s; **reopened mid-download, it resumes from the Tiiny's list and posts no second download**; `roomFor` never chooses what to unload.
- [ ] Fail; implement; pass. NPU meter, models, store, agents, connectors; delete only after a confirmation; chat-only phones see no owner buttons. Every setting in the spec except *Mind*. Simulator; commit.

### Task 19: Commands in the app

**Files:** Create `match.ts`, `run.ts`, tests. Modify `Chat.tsx`, `Settings.tsx`. Do it after Task 9.

**Produces:** `first(commands, text): {command, rest} | null`; `PHONE_COMMANDS: PhoneCommand[]` (`{id, name, match, rules, confirm, run(rest, ctx)}`: where Tasks 15 and 16 add theirs); `runCommand(command, text, ctx)`, which adds a bubble that follows its job.

- [ ] Write failing tests: every row of `shared/command_cases.json`; the gateway's before the phone's; **an answer containing a command's words starts nothing**; *Just chat* sends it as an ordinary message; a command off for this phone never fits; the app closed mid-job finds it again; a picture, sound and video each show.
- [ ] Fail; implement; pass; simulator with a script on the stand-in gateway; commit.

**Part 2 is done when** a phone off Wi-Fi chats with the real Tiiny, and answers by itself when the gateway is stopped.

---

## Part 3: DAEMONS mode

### Task 10: The daemons, copied

**Files:** Create `tools/copy_daemons.py`, its test, and what it writes.

**Produces:** `daemons.json`, one row each: `{id, name, types, category, entry, said, sprite, palette: {light, dark}, base: {p, m}}`, where a palette is `{bg, card, text, mine, mineText, theirs, theirsText, accent}`; `songs.json`; vendored `personaof.ts`, `voices.ts`, `gender.ts`, `say.ts`, `sing.ts`, `ownsong.ts` and what they import. `--check` exits 1 when a copy is stale.

- [ ] Write failing tests: 399 rows, each with a sprite, a song and a `said`; every palette's text pairs reach 4.5:1 in light and dark; base values within -6..6 (traits) and -4..4 (moods); `--check` fails on a changed copy; the secrets patterns find nothing.
- [ ] Fail; implement. Palette: the sprite's commonest distinct colours, moved only in lightness to reach 4.5:1. Base traits: a DRAFT table by type, the second type at half weight; base moods from traits (glad = -N/3, afraid = N/3, companionship = A/3, excitement = E/3, engagement = O/3, the rest 0). T-821's export replaces it. Pass; commit.

### Task 11: Choosing, meeting, chatting

**Files:** Create `catalog.ts`, `prompt.ts`, `theme.ts`, `Choose.tsx`, `Meet.tsx`, `DaemonChat.tsx`, tests.

**Consumes:** Tasks 7, 8, 10.
**Produces:** `systemFor(daemon, mind, settings, opts: {short: boolean}): string`, in order: persona, personality, mood, how to speak, profile, default instructions; `themeFor(daemon | null, scheme): Theme`.

- [ ] Write failing tests: the order; `short` under 900 characters, still with its name, `said` and strongest mood; `themeFor(null)` is the plain dark theme; search finds by name, and the filter by either type.
- [ ] Fail; implement; pass. Sprites drawn without smoothing; big at first meeting, shrinking into the chat on the first message; one conversation a daemon. Simulator: three daemons of different types, light and dark, screenshots; commit.

### Task 12: Personality and mood

**Files:** Create `types.ts`, `mood.ts`, `drift.ts`, `words.ts`, tests. Pure: no clock, no network.

**Produces:**
```ts
type Trait = "O"|"C"|"E"|"A"|"N";
type Axis = "glad"|"mad"|"sad"|"afraid"|"companionship"|"belonging"|"engagement"|"excitement";
type Mind = { base: {p: Record<Trait, number>, m: Record<Axis, number>}; p: Record<Trait, number>;
  m: Record<Axis, {v: number, at: number}>; thought: {axis: Axis, why: string, rounds: number, since: number} | null;
  extreme: {axis: Axis, sign: 1|-1, from: number, to: number}[]; drifted: Partial<Record<Trait, number>>; seen: number };
type MindConfig = { strength: number, returnHours: number, ruminate: boolean, maxRounds: number,
  drift: boolean, driftHours: number, driftMost: number };   // 1, 4, true, 3, true, 6, 4
moodAt(mind, now, cfg): Record<Axis, number>
push(mind, shifts: Partial<Record<Axis, number>>, why: string, resolved: boolean, now, cfg): Mind
settle(mind, now, cfg): Mind                          // records extremes since `seen`, applies drift
feeling(mind, now, cfg): {off: Axis[], words: string} // axes 2 or more from base
personalityWords(p): string;  moodWords(mind, now, cfg): string
```

Rules the tests pin: an axis fades in a straight line to base over `returnHours` from its own `at`. A push of 6 or more from base with a `why` starts a thought of `round((N + 10) / 20 * maxRounds)` rounds; its axis holds for `rounds * returnHours`, then fades. Each shift is clamped to -3..3 and times `strength`; an unpleasant one (mad, sad, afraid up; the others down) also times `1 + N/20`. Words: under 2 silent, 2-4 *a little*, 5-7 *quite*, 8-10 *extremely*.

- [ ] Write failing tests: 8 over base 0 is 4 after two hours, 0 after four; N = 10 holds 12 hours and is at base by 16; N = -10 never ruminates; `resolved` ends a thought; a push on one axis does not restart another; **`now` before `at` gives the stored value**; everything stays in -10..10; fear held at 9 for six hours gives N +1 and E -1, once in 24 hours, never past base ±4; the other drift rows of the spec, both ends; one axis off base names only that axis; sad 6 and companionship -5 hints *homesick*; all at base says *itself, at ease*.
- [ ] Fail; implement; pass; commit.

### Task 13: Talk moves it

**Files:** Create `score.ts`, `MindSettings.tsx`, tests. Modify `DaemonChat.tsx`, `db.ts` (a `minds` table), `prompt.ts`.

**Produces:** `score(ask, mind, said, answered): Promise<{shifts, why, resolved} | null>`; db `loadMind(daemon)`, `saveMind(daemon, mind)`.

- [ ] Write failing tests: **prose, broken JSON, unknown axes and `1e9` give null or a clamped shift and never throw**; the reply is on screen before scoring starts; a second message sent meanwhile loses neither shift; a daemon's mind survives a restart; with no mind reachable, the chat still works.
- [ ] Fail; implement: `quick` task, JSON only. `systemFor` gains the spec's two instructions: asked about itself; asked how it feels. Settings > Mind: sliders -10..10, base, the limits, *Back to its nature*. Pass.
- [ ] On the real Tiiny, one daemon: comfort it, frighten it, ask how it feels, ask about itself. Save the transcript for the user. Commit.

### Task 14: Its voice

**Files:** Create `speak.ts`, tests. Modify `DaemonChat.tsx`, `Chat.tsx`.

**Produces:** `voiceState(models, settings): "missing"|"unloaded"|"ready"`; `speak(message, daemon)`, `stop()`; `newVoice(daemon)`, saved and editable.

- [ ] Write failing tests: each state shows the spec's step; *Not now* changes nothing; a chat-only phone is told to ask the owner; "try it" appears once; text sent has passed `sayable()`; the recipe is the edited one, else the companion's; a replay makes no request; on failure the iPhone's voice, said to be so.
- [ ] Fail; implement; pass; simulator with the stand-in through all four steps; the real Tiiny for one line; commit.

### Task 15: Hear it sing

**Files:** Create `own.ts`, tests, `tools/render_sung.py`. Modify `Meet.tsx`, `DaemonChat.tsx`.

**Produces:** `melodyWav(song): Uint8Array` (16-bit mono, also Task 16's reference); `backed(voice, melody): Uint8Array` (the sung voice over the melody, the melody quieter; also Task 16's); `wordAt(song, seconds): number`; `playOwn(daemon)`.

- [ ] Write failing tests: length equals the notes' beats at its bpm; `wordAt` follows `sung`; `backed` holds both, starts them together and never clips; works with no connection; no sung file plays the melody alone.
- [ ] Fail; implement on the companion's instrument sound; pass. `render_sung.py` uses the singing door on :4003, one part at a time, resumable; render three, send them to the user, then the rest overnight. If all 399 come to more than 80 MB, ask before shipping them. Commit.

### Task 16: Full songs

**Files:** Create `full.ts`, tests. Modify `DaemonChat.tsx`.

**Consumes:** Tasks 1 (the user's ear), 4, 12, 15.
**Produces:** the built-in `PHONE_COMMANDS` entry *Make a song* (starts with *sing*; or contains *make a song*, *write a song*, *sing me*; asks first); `lyricsIn(text): string | null` (three or more lines, or after *lyrics:*); `plan(daemon, mind, text): Promise<{title, style, lyrics}>`; `make(plan): Promise<Song>`.

- [ ] Write failing tests: given lyrics come back unchanged; none given asks the large model with personality and mood; `"that song was sad"` is not a request; nothing is made until confirmed; ACE-Step missing uses Task 14's steps; the app closed mid-song finds the job again; a failed song offers the daemon's own; **a song always has lyrics, sung, with the daemon's melody behind them: empty lyrics are never sent to be made** (the user, 2026-12-08).
- [ ] Fail; implement, in its own voice over its own melody (`backed`) where a singing door answers, else ACE-Step with the melody used as the user judged best in Task 1; pass; one real song to the user; commit.

### Task 20: Experiments

**Files:** Create `actions/skill.py`, `actions/song.py`, `actions/sing.py`, `actions/video.py`, tests. Modify `Settings.tsx`. Do it after Task 16.

**Consumes:** Task 18's `Action`; Task 4's `minds`.

- [ ] Read how `~/.hermes/skills/{rock-opera,music-video,rover-song}` are started and checked, and **whether finishing one sends a message anywhere**; if it does, find how to run it without that, or stop and ask.
- [ ] Write failing tests, with a pretend skill and the stand-in: `skill` starts, checks until done and returns the file; a skill that dies is a failed job, with no retry; `sing` sends the singing door the daemon's notes and the new words, one syllable a note; `video` polls the Tiiny's `/v1/videos` and fetches the file before it expires; all absent from `GET /commands` until Experiments is on.
- [ ] Fail; implement; pass. One music video and, if a video model is already loaded, one Tiiny video to the user. Commit.

---

## Part 4: out the door

### Task 17: Proved, written up, and TestFlight

- [ ] All tests; every screen in the simulator, light and dark, smallest and largest iPhone, large text. Fix what breaks.
- [ ] `README.md`, `PRIVACY.md`, the guide's pictures; picture sheets to the user and `qashot.py --ticket C-794`.
- [ ] Review the whole branch; DAEMONS docs and C-794 updated; HANDOFF rewritten.
- [ ] **Ask the user**: the App Store Connect record, and the upload. On yes, archive and upload; close C-794 with its commits once they have it on a phone.
