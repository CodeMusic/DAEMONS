#!/bin/bash
# tickets_nightly.sh -- the tickets, mirrored to GitHub every night (T-581; the user, 2026-11-17: "we have nightly
# backups, and mirror the content (and include the back up) to github").
#
# Runs on roverbyteseer from launchd since 2026-12-07 (T-795; ca.codemusic.tickets-nightly, 04:45, after its 03:30 backup);
# on the author's laptop before that. It works in its OWN slim clones under ~/.local/share/daemons-tickets, never the shared checkout,
# so it cannot take another session's work into its commit.
#
#   truth = files    (until the cut-over): files -> Redmine (`sync`), then prove Redmine rebuilds the files exactly.
#   truth = redmine  (after it): Redmine -> all four TODO files (`mirror`, which refuses to drop any ticket):
#                    DAEMONS' docs/TODO.md (T-), the companion's TODO.md (C-), daemons-eudaimonia's TODO.md (E-,
#                    since 2026-11-20, C-411's first point) and daemons-embodied's TODO.md (B-, since 2026-11-25,
#                    T-617's question 8), each committed in its own repository.
#   Either way: `export` writes every ticket with its history to docs/tickets/redmine-export.json, the secrets check
#   runs, and only the TODO files and the export are committed (by path) and pushed. The raw database dump never is:
#   it holds keys and password hashes, and stays on roverbyteseer and in ~/Backups/redmine-roverbyteseer.
#
# The mode is the one word in ~/.local/share/daemons-tickets/truth (default: files). Log: nightly.log beside it.
#
# T-672 (it failed 28-30 November): the Mac is a laptop, asleep at 04:45. launchd starts the job in the first
# maintenance wake after it, which lasts about 45 seconds; the Mac sleeps mid-run and the Redmine call in flight fails
# at the next wake. So now:
#   - launchd tries every two hours from 04:45 to 22:45, and a run once the day's is done exits at once (the `done`
#     file holds the day of the last finished run);
#   - every Redmine read is tried again up to 8 times (TICKETS_RETRIES), across a sleep;
#   - the export reuses last night's for every ticket Redmine has not changed since (`export --reuse`), about 20 calls
#     instead of 1,400, with a full export once a week (the `export-full` file's time);
#   - the mirror saves into next-mirror/ and it becomes last-mirror/ only when every push is done: a failed night saved
#     a mirror GitHub never got, and the next night's carry would have reopened C-575 from GitHub's older row;
#   - caffeinate keeps the Mac awake through a run while it is on power.
# Installed with `tools/tickets_nightly.sh --install` (copies this to run.sh and writes the launch agent); `--now` runs
# even when the day's run is done.
set -uo pipefail
export PATH=/usr/bin:/bin:/usr/sbin:/sbin:/opt/homebrew/bin:/usr/local/bin

BASE="$HOME/.local/share/daemons-tickets"
D="$BASE/DAEMONS"
C="$BASE/daemons-companion"
E="$BASE/daemons-eudaimonia"            # only its TODO.md is checked out
B="$BASE/daemons-embodied"              # only its TODO.md is checked out
MAIN="$HOME/Projects/DAEMONS"           # only for docs/private (the secrets patterns), linked in, never written
PY=/usr/bin/python3
TRUTH=$(tr -d '[:space:]' < "$BASE/truth" 2>/dev/null || true); TRUTH=${TRUTH:-files}
SIGN="Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"

log()  { echo "$(date '+%F %T') $*"; }
fail() { log "FAILED: $*"; exit 1; }
said() {   # a tickets.py exit code, in words (3 is its "unreachable", after the retries)
  case $1 in 3) echo "Redmine unreachable after retries";; 1) echo "${2:-refused}";; *) echo "crashed (exit $1)";; esac
}

AGENT=ca.codemusic.tickets-nightly
if [ "${1:-}" = "--install" ]; then   # this script -> run.sh, and the launch agent that runs it
  mkdir -p "$BASE"
  cp "$0" "$BASE/run.sh.tmp" && chmod 755 "$BASE/run.sh.tmp" && mv "$BASE/run.sh.tmp" "$BASE/run.sh" || exit 1
  plist="$HOME/Library/LaunchAgents/$AGENT.plist"
  {
    echo '<?xml version="1.0" encoding="UTF-8"?>'
    echo '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">'
    echo '<plist version="1.0"><dict>'
    echo "  <key>Label</key><string>$AGENT</string>"
    echo "  <key>ProgramArguments</key><array><string>$BASE/run.sh</string></array>"
    echo '  <key>StartCalendarInterval</key><array>'
    for h in 4 6 8 10 12 14 16 18 20 22; do echo "    <dict><key>Hour</key><integer>$h</integer><key>Minute</key><integer>45</integer></dict>"; done
    echo '  </array>'
    echo "  <key>StandardOutPath</key><string>$BASE/nightly.log</string>"
    echo "  <key>StandardErrorPath</key><string>$BASE/nightly.log</string>"
    echo '</dict></plist>'
  } > "$plist.tmp" && plutil -lint -s "$plist.tmp" && mv "$plist.tmp" "$plist" || exit 1
  launchctl bootout "gui/$(id -u)/$AGENT" 2>/dev/null
  launchctl bootstrap "gui/$(id -u)" "$plist" || exit 1
  echo "installed: $BASE/run.sh, $plist (every two hours from 04:45; a done day is skipped)"
  exit 0
fi
day=$(date +%F)
[ "${1:-}" != "--now" ] && [ "$(cat "$BASE/done" 2>/dev/null)" = "$day" ] && exit 0   # today's run is done
caffeinate -i -s -w $$ >/dev/null 2>&1 &   # awake through the run while on power; asleep on battery, the retries cover it
export TICKETS_RETRIES=8

setup() {   # first run only: slim clones, and the links tickets.py and check_secrets.py expect
  mkdir -p "$BASE"
  if [ ! -d "$D/.git" ]; then
    git clone -q --depth 1 --filter=blob:none --sparse https://github.com/CodeMusic/DAEMONS.git "$D" || return 1
  fi
  # set on every run, so a file tickets.py comes to need reaches a clone made before it (T-795: FRM/statuses.json)
  git -C "$D" sparse-checkout set --no-cone /.gitignore /docs/TODO.md /docs/tickets/ /tools/tickets.py \
    /tools/consults.py /tools/tickets_nightly.sh /tools/check_secrets.py /FRM/statuses.json || return 1
  [ -d "$C/.git" ] || git clone -q --depth 1 https://github.com/CodeMusic/daemons-companion.git "$C" || return 1
  if [ ! -d "$E/.git" ]; then
    git clone -q --depth 1 --filter=blob:none --sparse https://github.com/CodeMusic/daemons-eudaimonia.git "$E" || return 1
    git -C "$E" sparse-checkout set --no-cone /TODO.md || return 1
  fi
  if [ ! -d "$B/.git" ]; then
    git clone -q --depth 1 --filter=blob:none --sparse https://github.com/CodeMusic/daemons-embodied.git "$B" || return 1
    git -C "$B" sparse-checkout set --no-cone /TODO.md || return 1
  fi
  ln -sfn "$C" "$D/companion"
  ln -sfn "$E" "$D/eudaimonia"
  ln -sfn "$B" "$D/embodied"
  [ -d "$MAIN/docs/private" ] && ln -sfn "$MAIN/docs/private" "$D/docs/private"
  return 0
}

fresh() { git -C "$1" fetch -q --depth 1 origin main && git -C "$1" reset -q --hard origin/main; }

secrets_ok() {   # the DAEMONS clone through check_secrets.py; the other three TODO files through the same patterns
  ( cd "$D" && $PY tools/check_secrets.py --quiet ) || return 1
  $PY - "$D/docs/private/secrets_patterns.txt" "$C/TODO.md" "$E/TODO.md" "$B/TODO.md" <<'EOF'
import re, sys
from pathlib import Path
pat = Path(sys.argv[1])
if not pat.exists():
    print("secrets: no patterns here; the companion's, eudaimonia's and embodied's TODO not checked"); sys.exit(0)
rx = [re.compile(l.strip()) for l in pat.read_text().splitlines()
      if l.strip() and not l.strip().startswith("#")]
for f in sys.argv[2:]:
    hits = sum(1 for line in Path(f).read_text().split("\n") for r in rx if r.search(line))
    if hits:
        print(f"secrets: {hits} line(s) of {Path(f).parent.name}'s TODO match a pattern (not shown)"); sys.exit(1)
EOF
}

commit_push() {   # repo, message, paths...
  local repo=$1 msg=$2; shift 2
  git -C "$repo" add -- "$@"
  if git -C "$repo" diff --cached --quiet -- "$@"; then log "$(basename "$repo"): nothing changed"; return 0; fi
  if why=$(releasing); then   # a hold that began after the start: leave the commit unmade, the next night makes it
    git -C "$repo" reset -q -- "$@"; log "skipped: a release began during the run -- $why"; exit 0
  fi
  git -C "$repo" commit -q -m "$msg" -m "$SIGN" -- "$@" || return 1
  local try out
  for try in 1 2 3 4 5; do
    if out=$(git -C "$repo" push -q origin HEAD:main 2>&1); then
      log "$(basename "$repo"): pushed $(git -C "$repo" rev-parse --short HEAD)"; return 0
    fi
    echo "$out" | grep -q "rejected" || { echo "$out"; return 2; }
    # T-672: someone pushed first (a busy evening: three refusals in a row on 30 November, the whole run done again
    # each time). This one commit touches only the files above, so it goes on top of theirs -- `--onto ... HEAD~1`,
    # because the clone is shallow and has no history to find a merge base in -- unless they changed the same lines (a
    # session's own mirror): then the whole run starts again from origin
    git -C "$repo" fetch -q --depth 1 origin main || return 2
    if ! git -C "$repo" rebase -q --onto FETCH_HEAD HEAD~1 >/dev/null 2>&1; then
      git -C "$repo" rebase --abort >/dev/null 2>&1; return 2
    fi
    if why=$(releasing); then log "skipped: a release began during the run -- $why"; exit 0; fi
    log "$(basename "$repo"): someone pushed first; this commit put on top of theirs ($try/5)"
  done
  return 2
}

log "start (truth: $TRUTH)"
# A release in progress must not get a ticket commit pushed into the middle of it (The Subtle Layer, 2026-11-17: a
# HOLD is only a message, and a push during one is not refused). Wait while a release runs or a lane holds the lock
# file, checking every 5 minutes for up to 3 hours; then skip the night rather than push into it.
# T-603: a hold is the shared file OR any file in release.hold.d/ (one per owner -- the Subtle Layer's HOLD, a release
# script's run -- so one owner's exit cannot lift another's hold: release_main.sh's EXIT trap deleted the shared file two
# minutes into v11.407.1 and this pushed 07f93547 inside it). Checked at the start and again before every push.
HOLD_FILE="$HOME/.cache/daemons/release.hold"
HOLD_DIR="$HOME/.cache/daemons/release.hold.d"
# [Pp]: macOS shows a running script as .../Python.app/Contents/MacOS/Python (T-861)
releasing() {
  [ -e "$HOLD_FILE" ] && { echo "the hold file ($(head -c 120 "$HOLD_FILE" 2>/dev/null))"; return 0; }
  h=$(ls -A "$HOLD_DIR" 2>/dev/null | head -1)
  [ -n "$h" ] && { echo "a hold in release.hold.d ($h: $(head -c 100 "$HOLD_DIR/$h" 2>/dev/null))"; return 0; }
  p=$(pgrep -fl '^[^ ]*[Pp]ython[0-9.]*( -[^ ]+)* [^ ]*(romrelease|check_fresh_clone|ghrelease|releasedocs)\.py|^[^ ]*make .*(firered|leafgreen)' | head -1)
  [ -n "$p" ] && { echo "a release process (${p:0:80})"; return 0; }
  return 1
}
for wait in $(seq 1 36); do
  why=$(releasing) || break
  [ "$wait" -eq 36 ] && { log "skipped: a release was still in progress after 3 hours -- $why"; exit 0; }
  [ "$wait" -eq 1 ] && log "waiting: $why"
  sleep 300
done
setup || fail "could not clone"
for attempt in 1 2 3; do
  fresh "$D" && fresh "$C" && fresh "$E" && fresh "$B" || fail "could not fetch"
  cd "$D" || fail "no clone"
  if [ "$TRUTH" = redmine ]; then
    # a row someone wrote or changed in a TODO file by hand since the last mirror is carried into Redmine first, so
    # the mirror never overwrites it (T-565's row, the hour of the cut-over, is why)
    $PY tools/tickets.py carry --since "$BASE/last-mirror" --write | { grep -v -E '^  .*: [0-9]+/' || true; }
    rc=${PIPESTATUS[0]}; [ "$rc" -eq 0 ] || fail "carry: $(said "$rc" failed)"
    # saved aside, and kept as the last mirror only once every push is done (T-672)
    rm -rf "$BASE/next-mirror"
    $PY tools/tickets.py mirror --from-redmine --write --save "$BASE/next-mirror"; rc=$?
    [ "$rc" -eq 0 ] || fail "mirror: $(said "$rc" "it refused (a ticket in the files is not in Redmine)"); nothing committed"
  else
    $PY tools/tickets.py sync --write | grep -v -E '^  .*: [0-9]+/' || fail "sync"
    $PY tools/tickets.py mirror --from-redmine | grep -E 'current|differs|REFUSED' || true
  fi
  # the export: last night's reused for every unchanged ticket, and a full one when the last is six days old (T-672)
  reuse=(--reuse docs/tickets/redmine-export.json)
  [ -n "$(find "$BASE/export-full" -mtime -6 2>/dev/null)" ] || reuse=()
  $PY tools/tickets.py export ${reuse[@]+"${reuse[@]}"}; rc=$?
  [ "$rc" -eq 0 ] || fail "export: $(said "$rc" failed)"
  secrets_ok || fail "a secrets pattern matched; nothing committed"
  commit_push "$D" "Tickets nightly $day: the Redmine export (T-581)" docs/TODO.md docs/tickets/redmine-export.json
  r=$?
  if [ $r -eq 0 ] && [ "$TRUTH" = redmine ]; then
    commit_push "$C" "Tickets nightly $day: TODO.md mirrored from Redmine (T-581)" TODO.md; r=$?
  fi
  if [ $r -eq 0 ] && [ "$TRUTH" = redmine ]; then
    commit_push "$E" "Tickets nightly $day: TODO.md mirrored from Redmine (T-581)" TODO.md; r=$?
  fi
  if [ $r -eq 0 ] && [ "$TRUTH" = redmine ]; then
    commit_push "$B" "Tickets nightly $day: TODO.md mirrored from Redmine (T-581)" TODO.md; r=$?
  fi
  if [ $r -eq 0 ]; then
    if [ -d "$BASE/next-mirror" ]; then   # what was pushed is now the last mirror, for tomorrow's carry
      rm -rf "$BASE/last-mirror.old"
      { [ ! -d "$BASE/last-mirror" ] || mv "$BASE/last-mirror" "$BASE/last-mirror.old"; } &&
        mv "$BASE/next-mirror" "$BASE/last-mirror" && rm -rf "$BASE/last-mirror.old"
    fi
    [ ${#reuse[@]} -eq 0 ] && touch "$BASE/export-full"
    echo "$day" > "$BASE/done"
    log "done"; exit 0
  fi
  [ $r -eq 1 ] && fail "commit"
  log "push refused (someone pushed first); starting again from origin ($attempt/3)"
done
fail "push refused three times"
