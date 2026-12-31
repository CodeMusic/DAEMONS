#!/usr/bin/env bash
# Reconstruct the working setup after a fresh clone.
#
#   git clone https://github.com/CodeMusic/DAEMONS.git
#   cd DAEMONS && ./setup.sh
#
# Idempotent — safe to run again any time something looks wrong.
# See docs/two-repo-pattern.md for why it is built this way.
#
# There are two engines. The GBA one is where the game is (vision.md 9.3); the
# Game Boy one is kept as the reference the port tools read from. Neither is vendored: both carry
# Nintendo-derived graphics and this repo promises not to distribute them.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

BRANCH="context-content"
say() { printf '\n\033[1m%s\033[0m\n' "$*"; }

engine() { # name  link  repo  upstream
  local name="$1" link="$2" repo="$3" up="$4"
  # Parameter expansion, not $(basename) -- the subshell came back empty in at
  # least one shell here, which collapsed dir to ".." and made git try to clone
  # over the parent directory.
  local slug="${repo##*/}"; slug="${slug%.git}"
  local dir="../$slug"
  [[ -d "$dir/.git" ]] || git clone "$repo" "$dir"
  git -C "$dir" remote | grep -qx upstream || git -C "$dir" remote add upstream "$up"

  # Always ensure the branch, not just on a fresh clone. An earlier version
  # only did this inside the clone arm, so a checkout that already existed was
  # left on whatever branch it happened to be on -- which is exactly what a
  # re-clone leaves you with: master, and none of the work, and no obvious
  # sign that anything is wrong.
  local now; now="$(git -C "$dir" branch --show-current)"
  if [[ "$now" != "$BRANCH" ]]; then
    git -C "$dir" fetch --quiet origin
    if git -C "$dir" show-ref --quiet "refs/remotes/origin/$BRANCH"; then
      git -C "$dir" checkout --quiet -B "$BRANCH" --track "origin/$BRANCH"
      echo "     $name was on $now — switched to $BRANCH"
    else
      git -C "$dir" checkout --quiet -b "$BRANCH"
      echo "     $name was on $now — created $BRANCH"
    fi
  fi
  ln -sfn "$dir" "$link"
  echo "     $link -> $dir  ($(git -C "$dir" branch --show-current), upstream ${up##*/})"
}

say "1/10  engines"
engine "classic" engine    "https://github.com/CodeMusic/pokered-daemons.git" \
                           "https://github.com/pret/pokered.git"
engine "gba"     engineGba "https://github.com/CodeMusic/pokefirered-daemons.git" \
                           "https://github.com/pret/pokefirered.git"

say "2/10  toolchains"
if command -v rgbasm >/dev/null; then
  echo "     rgbds    $(rgbasm --version 2>&1 | head -1)"
else
  echo "     rgbds    MISSING — brew install rgbds" >&2
fi
export PATH="/opt/homebrew/bin:$PATH"
if command -v arm-none-eabi-as >/dev/null; then
  echo "     arm      $(arm-none-eabi-as --version 2>&1 | head -1)"
else
  echo "     arm      MISSING — brew install arm-none-eabi-gcc" >&2
fi
# agbcc is a compiler built from source and installed INTO the engine
# checkout, so it does not survive a fresh clone of the fork either.
if [[ -x engineGba/tools/agbcc/bin/agbcc ]]; then
  echo "     agbcc    installed in engineGba/tools/agbcc"
else
  echo "     agbcc    MISSING — building it now (a few minutes)"
  rm -rf /tmp/agbcc
  git clone --quiet --depth 1 https://github.com/pret/agbcc.git /tmp/agbcc
  # Resolve the destination BEFORE the cd. install.sh takes a path, and $PWD
  # inside that subshell is /tmp/agbcc -- an earlier version passed
  # "$PWD/engineGba" from in there, installed the compiler into
  # /tmp/agbcc/engineGba, and cheerfully printed "built and installed".
  target="$(cd engineGba && pwd -P)"
  # agbcc is a 1998 compiler built by a 2026 one. It emits a wall of
  # deprecated-prototype warnings that are not a problem, so a normal run does
  # not look like a failure.
  ( cd /tmp/agbcc && ./build.sh && ./install.sh "$target" ) >/tmp/agbcc-install.log 2>&1 \
    || { echo "     agbcc BUILD FAILED — see /tmp/agbcc-install.log" >&2; exit 1; }
  # And check it actually landed, rather than trusting the exit code.
  [[ -x engineGba/tools/agbcc/bin/agbcc ]] \
    || { echo "     agbcc did not land in engineGba/tools/agbcc" >&2; exit 1; }
  echo "     agbcc    built and installed"
fi

say "3/10  emulators"
for pair in "SameBoy:sameboy" "mGBA:mgba"; do
  app="${pair%%:*}"; cask="${pair##*:}"
  if [[ -d "/Applications/$app.app" ]]; then echo "     $app"
  else echo "     $app MISSING — brew install --cask $cask" >&2; fi
done

# ---- 4/5 the AI harness --------------------------------------------------
#
# A FORK, LIKE THE OTHER TWO. It was cloned read-only at first and our one
# change lived as a loose patch file, which is fine until the second change --
# and there will be a second one, because this drives OUR ROM and reads OUR
# symbols. So it goes through the same engine() helper as the engines: our fork
# as origin, Clad3815 as upstream, the context-content branch, and a symlink.
#
# The change itself is still inert without the env var: the client was
# `new OpenAI({ apiKey })` with no baseURL and could only ever reach OpenAI.
# patches/ai-local-model.patch is kept as the readable statement of it.
say "4/10  ai harness"
engine "ai" engineAi "https://github.com/CodeMusic/gpt-play-pokemon-firered-daemons.git" \
                     "https://github.com/Clad3815/gpt-play-pokemon-firered.git"
if [[ -d engineAi/server/node_modules ]]; then
  echo "     deps     present"
else
  echo "     deps     missing — run: (cd engineAi/server && npm ci)" >&2
fi

# ---- 5/10 the goal companion ---------------------------------------------
#
# NOT A FORK. daemons-companion (2026-10-03) is ours from the first line and holds nothing of Nintendo's: a goal
# companion that carries a daemon, its app, server and device firmware. So it is a plain clone on main, no upstream,
# and the same gitignored symlink as the engines.
say "5/10  goal companion"
if [[ -d ../daemons-companion/.git ]]; then
  echo "     companion present"
else
  git clone --quiet https://github.com/CodeMusic/daemons-companion.git ../daemons-companion
  echo "     companion cloned"
fi
ln -sfn ../daemons-companion companion
echo "     companion -> ../daemons-companion  ($(git -C ../daemons-companion branch --show-current))"

# ---- 6/10 eudaimonia ------------------------------------------------------
#
# NOT A FORK EITHER. daemons-eudaimonia (2026-10-19, T-428; renamed 2026-11-20, C-438) is where EUDAIMONIA is to be
# built, and today the playground: the all-in-one harness to demo and beta test the game -- the game in a browser, the
# companion beside it, what's new in each release. It holds no ROM -- it reads them from
# ROM RELEASE/ here, beside it -- so it is public, a plain clone on main and the same gitignored symlink.
say "6/10  eudaimonia"
if [[ -d ../daemons-eudaimonia/.git ]]; then
  echo "     eudaimonia present"
else
  git clone --quiet https://github.com/CodeMusic/daemons-eudaimonia.git ../daemons-eudaimonia
  echo "     eudaimonia cloned"
fi
ln -sfn ../daemons-eudaimonia eudaimonia
[[ -L playground ]] && rm playground   # its link under its first name, before C-438
echo "     eudaimonia -> ../daemons-eudaimonia  ($(git -C ../daemons-eudaimonia branch --show-current))"

# ---- 7/10 embodied ----------------------------------------------------------
#
# NOT A FORK EITHER. daemons-embodied (2026-11-25, T-617) is DAEMONS EMBODIED: a daemon in a robot body, one body
# program and a wrapper for each kind of body. Its design is a book in docs/ here; nothing in it is built yet. It holds
# nothing of Nintendo's and nothing personal, so it is public, a plain clone on main and the same gitignored symlink.
say "7/10  embodied"
if [[ -d ../daemons-embodied/.git ]]; then
  echo "     embodied present"
else
  git clone --quiet https://github.com/CodeMusic/daemons-embodied.git ../daemons-embodied
  echo "     embodied cloned"
fi
ln -sfn ../daemons-embodied embodied
echo "     embodied -> ../daemons-embodied  ($(git -C ../daemons-embodied branch --show-current))"

# ---- 8/10 the tiiny ---------------------------------------------------------
#
# the-tiiny-daemons (2026-12-08, C-794): the Tiiny Pocket's iPhone app and the gateway at home that reaches it. It holds
# nothing of Nintendo's and nothing personal, so it is public, a plain clone on main and the same gitignored symlink.
say "8/10  tiiny"
if [[ -d ../the-tiiny-daemons/.git ]]; then
  echo "     tiiny present"
else
  git clone --quiet https://github.com/CodeMusic/the-tiiny-daemons.git ../the-tiiny-daemons
  echo "     tiiny cloned"
fi
ln -sfn ../the-tiiny-daemons tiiny
echo "     tiiny -> ../the-tiiny-daemons  ($(git -C ../the-tiiny-daemons branch --show-current))"

# ---- 9/10 the rest of the house ---------------------------------------------
#
# The user, 2026-12-16: DAEMONS is the only context a session needs -- every other repository of the house is reached
# through a gitignored symlink here. These are plain public clones on main, no upstream, like the companion's.
# REPOSYMMAP.md is the map; a new repository gets a row there, a line in .gitignore and a line below, in one commit.
say "9/10  the rest of the house"
house() { # link  repo  [private: skipped where this machine may not read it]
  local link="$1" repo="$2" dir="../$2"
  if [[ ! -d "$dir/.git" ]]; then
    if ! GIT_TERMINAL_PROMPT=0 git clone --quiet "https://github.com/CodeMusic/$repo.git" "$dir" 2>/dev/null; then
      [[ "${3:-}" == private ]] || { echo "     $link: could not clone $repo" >&2; return 1; }
      echo "     $link is private, and this machine has no access to it: not linked"; return 0
    fi
    echo "     $link cloned"
  fi
  ln -sfn "$dir" "$link"
  echo "     $link -> $dir  ($(git -C "$dir" branch --show-current))"
}
house site        daemons-site
house praxis      daemons-praxis
house kit         daemons-kit
house daebook     daemons-daebook
house callow      daemons-callow
house comms       daemons-comms
house server      daemons-server
house blog        daemons-blog
house perspective perspective-thinking-paradigm private
house hermes      daemons-hermes
house daemicom    daemons-DAEMICOM
house daevo       daemons-DAEVO
house hermes-skills daemons-hermes-skills private
house field-resonance-methodology field-resonance-methodology private

# ---- 10/10 the model proxy ------------------------------------------------
#
# Nothing here is installed by this script: LiteLLM lives on roverbyteseer, and
# Tailscale needs a browser login against an account this script cannot have.
# What it CAN do is say which of the three steps is missing, in order, so a new
# machine does not have to remember any of it. See ai/litellm/README.md.
say "10/10  model proxy"
TS_APP="/Applications/Tailscale.app/Contents/MacOS/Tailscale"
if [[ -x "$TS_APP" ]]; then
  # The CLI is inside the bundle, not on PATH -- `command -v tailscale` finds
  # nothing on a machine that has it, which is confusing enough to say once.
  if "$TS_APP" status >/dev/null 2>&1; then
    echo "     tailscale  up ($("$TS_APP" status --json 2>/dev/null | grep -o '"DNSName":"[^"]*"' | head -1 | cut -d'"' -f4))"
  else
    echo "     tailscale  installed but LOGGED OUT — run: $TS_APP up" >&2
  fi
else
  echo "     tailscale  MISSING — brew install --cask tailscale, then: $TS_APP up" >&2
fi

LLM_HOST=""
for h in roverbyteseer roverbyteseer.local 10.0.0.136; do
  if curl -fsS --max-time 3 "http://$h:4000/health/liveliness" >/dev/null 2>&1; then
    LLM_HOST="$h"; break
  fi
done
if [[ -n "$LLM_HOST" ]]; then
  echo "     litellm    up at http://$LLM_HOST:4000"
  if ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new -o ConnectTimeout=5 "roverbyte@$LLM_HOST" \
       'test -f ~/.litellm.env' 2>/dev/null; then
    echo "     key        readable over ssh (never copied into this repo)"
  else
    echo "     key        NOT readable — run: ssh-copy-id roverbyte@$LLM_HOST" >&2
  fi
else
  echo "     litellm    unreachable on :4000 — only needed for ./bindDaemons.sh --ai" >&2
fi

say "ready"
cat <<'EOS'
     ./bindDaemons.sh              CONTENT on GBA
     ./bindDaemons.sh --classic    CONTENT on Game Boy (the reference build)
     make content                  classic build only
     ./bindDaemons.sh --ai         CONTENT on GBA, played by a model
     make vanilla-check            prove the classic toolchain
EOS
