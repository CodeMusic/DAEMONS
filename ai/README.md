# Playing it with a model

`./bindDaemons.sh --ai` builds the CONTENT edition, regenerates the symbol
table from that build, and starts the bridge and the agent.

The harness is **our fork** of [Clad3815/gpt-play-pokemon-firered][h] —
[CodeMusic/gpt-play-pokemon-firered-daemons][f], symlinked as `engineAi/` and
set up by `setup.sh` exactly like `engine/` and `engineGba/`: our fork as
`origin`, Clad3815 as `upstream`, on the `context-content` branch.

*It was a read-only clone at first, with our one change as a loose patch file.*
That is fine until the second change — **and there will be a second one**,
because this drives our ROM and reads our symbols. `patches/ai-local-model.patch`
is kept as the readable statement of what we changed and why.

[h]: https://github.com/Clad3815/gpt-play-pokemon-firered
[f]: https://github.com/CodeMusic/gpt-play-pokemon-firered-daemons

## Also in this folder: the companion's voice

This README is about the model that **plays** the game. Two neighbours here serve the
[companion](https://github.com/CodeMusic/daemons-companion) instead -- the daemon you carry, talking:

- **The companion's own part of the machine beside the hub** (the local cloud) -- LiteLLM's four
  names, the Tiiny's streamed voice, sleep sounds, Whisper, and the n8n workflows `daemon/talk` and
  `daemon/hear` -- moved to the companion's [`seer/`](https://github.com/CodeMusic/daemons-companion/tree/main/seer) on 2026-11-11 (companion C-340): one
  script, `seer/bindSeer.sh`, sets it all up, with or without a Tiiny.
- **`n8n/`** -- this repo's own workflows (`daemon/look`, `daemon/sprite`, `daemon/voice`,
  `daemon/health`, `daemon/chat`), imported by `push.py` (every one tagged `daemons`).

## It reads RAM first, and the screen second

**The state comes out of memory, by symbol name.** mGBA exposes a Lua socket, a
Python bridge reads the party, position, battle and flags out of RAM, and the
agent decides. It knows the exact HP of every daemon and the tile it is
standing on, because it read them — not because it looked.

**Screenshots go along with it**, two turns' worth by default
(`DAEMONS_KEEP_IMAGES`). *This section used to say there was no vision anywhere
in this, and that was wrong* — one run recorded `num_media_prompt: 4` against
OpenRouter, which is what corrected it. The images cover what RAM does not
say: an unexpected cutscene, a menu with no symbol behind it, whether the thing
in front of you looks like a door.

**Why it still matters that the state is read rather than seen.** A model
squinting at 240×160 to count HP will get it wrong sometimes and be confidently
wrong when it does. Reading it is exact, and it is why a small local model is
plausible here at all — the vision is a supplement, not the interface.

*Cost note:* images are the expensive half of the prompt, which is why the
default is two turns and not ten. `DAEMONS_KEEP_IMAGES=0` turns them off
entirely and the loop still plays.

## Why the symbols are regenerated every run

The harness resolves game state **by symbol name**, from a `pokefirered.sym`
whose loader honours `FIRERED_SYM_PATH`. The one it ships describes retail
FireRed. Measured against ours:

| region | symbols | agree |
|---|---|---|
| EWRAM + IWRAM — live state | 892 | **99.3%** |
| ROM — static data | 48,804 | **3.8%** |

Their file against our ROM reads party, position and battle state **correctly**,
and move names, item names and **the type chart** as garbage. That is the worst
failure mode available: it looks like it is working.

`tools/gbasym.py` emits ours from `daemonsContent.elf`, so it cannot drift — rename
a symbol or move a struct and the table follows on the next build.
`FIRERED_BRIDGE_STRICT_SYMBOLS=1` is set so a missing symbol fails loudly
instead of reading zeroes.

*It cannot drift only if it is run* (T-770). A `.sym` made two days before a run put `CB2_NamingScreen` 0xF0 bytes
wrong, and the bridge never saw the naming screen. So `gbasym.py --write` also writes `pokefirered.sym.rom.sha1`, the
SHA-1 of the ROM it was made from, and engineAi's `tools/headless_run.sh` refuses to play a ROM whose SHA-1 is not
that one (`SYM_UNCHECKED=1` plays anyway).

*What did not shift, checked:* `CONSENSUS` is **appended** after
`MOVE_PSYCHO_BOOST` rather than inserted, and `PERSPECTIVE` is a renamed string
on `MOVE_TRANSFORM` rather than a new constant. Move IDs are vanilla.

## Which mind plays

**`DAEMONS_MIND`** chooses, from four (engineAi's `server/src/ai/mind.js`, T-560):

| | what plays |
|---|---|
| **`mind`** (default) | whatever mind the companion's hub is using, if it is well -- today the Tiiny through LiteLLM. The hub (daemons-hearth) is *asked* which mind, over ssh, because its own talk route speaks for the daemon and takes no tools; the harness then talks to that mind itself. Failing that, the Tiiny directly, then seer. Never OpenRouter |
| **`tiiny`** | the Tiiny directly, `http://openai.api.tiiny/v1` |
| **`seer`** | LiteLLM on roverbyteseer:4000 (`tiiny-35b`, `tiiny-9b` and every other name in its config) |
| **`openrouter`** | LiteLLM's `or-*` names (`or-muse-glimmer` by default). **Paid**: never automatic |

On the Tiiny the harness plays **Qwen3.6-35B-A3B with thinking off** -- the user's pick, 2026-11-14, from a replay
of 13 real turns through the real client (engineAi `docs/MINDS.md`; `DAEMONS_TIINY_MODEL=9b` and `DAEMONS_THINK=1` to
change it). The local minds are spoken to in **chat completions**, not the Responses API: the Tiiny's own
`/v1/responses` refuses images, `reasoning` and the thinking switch. Every image is flattened to RGB first: the
harness's RGBA grid overlay made the Tiiny fail and **unload its model**, which took the companion's talk down too.

Keys are fetched when the agent starts -- the Tiiny's from roverbyteseer's companion `seer/.seer`, LiteLLM's from its
`~/.litellm.env` -- and never stored. The agent's log opens with what it chose: `[mind] mind:seer: tiiny-35b at ...`.

*`bindDaemons.sh --ai` still defaults to `or-muse-glimmer` until its half lands (DAEMONS T-560): set
`DAEMONS_MIND=mind` in the environment and the harness's choice wins over what the script exports.*

**Two things to expect.** Small models drift over long horizons: they forget the objective and loop. And
navigation is not a model's job here -- `path_to_location` is a BFS over the tile grid in-process
(`DAEMONS_PATHFINDER=local`), and every token spent on *press up, press up* is waste.

## The bridge has its own venv, and why

`ai/bridgevenv/` — created on first `--ai`, gitignored, rebuilt if deleted.

**Not fussiness.** This machine has four `python3`s (pyenv 3.12.2, conda base
3.12.9, Homebrew 3.13.5, `/usr/bin` 3.9.6) and *this script picks one of them
as a side effect*: the GBA branch puts `/opt/homebrew/bin` first so agbcc can
find the ARM binutils, which also puts Homebrew's Python ahead of conda's. So
the interpreter the bridge runs on is decided by a toolchain fix, and
`pip install` typed in any shell aims somewhere else. *Two rounds of installing
into the wrong Python before that was visible.*

Homebrew's 3.13 is also externally managed, so it cannot be pip-installed into
directly at all. The venv answers both. `bpvenv` set the precedent for exactly
this problem.

## When the agent logs ECONNREFUSED on :8000

**It is not always the Lua step.** Three different failures look identical from
the agent's log, and the order to check them in is:

1. **The bridge crashed on import.** `tail ai/logs/bridge.log`. A missing
   Python module kills it at line 11 and the agent just sees a dead port.
   `bindDaemons.sh --ai` now checks the imports before starting anything.
2. **mGBA is not running**, or the Lua script was never loaded. The bridge then
   falls back from the socket to mGBA's HTTP interface on :5000 and reports
   **`403 Forbidden`** — which looks like a permissions problem and is really
   *nothing is listening*.
3. **The Lua script is not loaded** but mGBA is up — same 403.

`lsof -nP -iTCP:8888 -sTCP:LISTEN` answers 2 and 3 in one line: if mGBA holds
8888 and 8889, the script is loaded and running.

## The loop, once you are running

**The Lua script lives as long as the emulator does, not as long as the window.**
Verified both ways: with the Scripting window closed mGBA still held 8888 and
8889; when mGBA quit, both ports went.

So it is **once per emulator launch** — and `--ai` quits and relaunches mGBA
every time, so once per `--ai`:

1. `./bindDaemons.sh --ai` — builds, regenerates symbols, starts the bridge,
   the agent **and the dashboard** on <http://localhost:5173>
2. **Tools → Scripting**, paste the `dofile(...)` line it printed, press Run
3. **Close the window.** Nothing stops.

`./bindDaemons.sh --stop` ends the run. **Ctrl+C does not** — it stops whatever
is in the foreground, and the bridge and agent are started by the script and
outlive it, so a leftover bridge keeps holding :8000.

*You do not have to remember that.* `--ai` detects a run that is still up and
stops it properly first — waiting for the port to be released rather than
firing a `pkill` and moving on, which would leave the new bridge dying on bind.

## The one manual step

mGBA 0.10.5 has no `--script`; that arrived in 0.11.

**Tools → Scripting** opens a window whose only obvious control is a text box
and a **Run** button — and *that box is a Lua REPL, not a file picker.* A path
typed into it fails with `unexpected symbol near '~'`. Paste this instead
(absolute: Lua does not expand `~`):

```lua
dofile("/ABSOLUTE/PATH/TO/mgba/scripts/DaemonsBridgeSocketServer.lua")
```

`--ai` prints the exact line. The menu route also works — **File → Load
script…**, in the macOS menu bar with the Scripting window focused.

## An open question worth keeping

An agent reading RAM has **perfect information a player never gets** — exact
matchups, exact HP, the whole chart. §2.6 spent a section on whether a *human*
can generalise the chart from names and colour. A model that skips all of that
and reads the multiplier directly is playing a different game, in the sense the
game itself is about. Feeding it only what a player could see would be the more
interesting experiment.

## Sprite drafting: ComfyUI on the LAN

**`http://roverbyteseer:8008`**, checkpoint **`pixelArtDiffusionXL_spriteShaper.safetensors`** — *the same model the pixelbyte skill wraps* — **driven directly by `tools/spriteforge.py`**, so drafts can be scripted, batched and rebuilt exactly (*every draft writes a JSON record of prompt, negative, seed, size, steps, cfg, sampler and server version beside its PNG*). **Use it for any sprite need; it is a drafting instrument, and nothing it makes goes into the game without cleanup and a contact sheet.**

*What the first trial measured (2026-09-17, NIBBLE):* **it draws on an exact 8px grid in PNG, so no JPEG ringing** — *the drafts in `gfx/front` and `gfx/back` came from Gemini as JPEG, which is what `gridsample.deringe` exists for;* **at 1024² the art is ~128 px across, too large for a 64 px frame without resampling, which 9.4 refuses — so generate smaller;** **"white background" is not obeyed (it gives a flat light grey), and a faint drop shadow survives the negative prompt**, *so the background is removed by flood fill in cleanup rather than trusted to the prompt;* **"greyscale / monochrome" mostly holds, with small saturated accents (a nose, an inner ear) — which is 9.4's body-plus-accents scheme.** *About 80–110 s per 1024² image on the server's MPS.*

**The recipe, settled on NIBBLE the same day** (*`tools/cleandraft.py`'s docstring has the measurements*): **`--size 512x512`** — *the 8px grid makes that exactly the 64px frame, ~23 s* — **one seed for both views, and the two prompts mirror each other:**

```sh
S="pixel art game sprite of a single small rat-like creature"
G="full body, greyscale, medium grey body with light grey highlights and dark grey shading, clean black outline, isolated on white, centered, no shadow, no text"
N="white body, pale body, grey background, colored background, drop shadow, shadow, pink, colorful, text, letters, watermark, multiple creatures, scenery, photorealistic, blurry, cropped, frame, border, lines"
python3 tools/spriteforge.py t2i --size 512x512 --seed 1917 --out gfx/drafts/nibble_front \
  --prompt "pure white background, $S, front view, facing the viewer, big round ears, tail curling beside it, $G" \
  --negative "side view, profile, rear view, $N"
python3 tools/spriteforge.py t2i --size 512x512 --seed 1917 --out gfx/drafts/nibble_back \
  --prompt "pure white background, $S, rear view, facing away from the viewer, back of the head and back of the ears, tail curling toward the viewer, $G" \
  --negative "face, eyes, nose, whiskers, side view, profile, front view, $N"
python3 tools/cleandraft.py gfx/drafts/nibble_front.png gfx/drafts/clean/nibble_front.png --streaks
python3 tools/cleandraft.py gfx/drafts/nibble_back.png  gfx/drafts/clean/nibble_back.png  --streaks
```

*What failed on the way, so it is not tried again:* **"seen from behind" alone drew a profile; image-to-image from the front at 0.75 redrew the front; "greyscale" without "medium grey" drew a white animal whose type colour showed only as a highlight.**
