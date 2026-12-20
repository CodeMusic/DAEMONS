#!/bin/bash
# Free space on this Mac by clearing only what rebuilds itself (the user, 2026-12-17: "what were the commands to clear
# cache and other safe stuff -- it might be worth wrapping that into a sh file in the daemon repo").
#
#   tools/free_space.sh              say what it would clear, and how much (changes nothing)
#   tools/free_space.sh --go         clear it
#   tools/free_space.sh --go --snapshots   also ask macOS to thin Time Machine's LOCAL snapshots (the backups on the
#                                          backup drive are not touched; local ones hold deleted files' space until
#                                          they expire, so space freed by deleting often appears only after this)
#
# Cleared: Xcode's DerivedData (not while xcodebuild runs), the apps' updater caches (*.ShipIt, each skipped while its
# updater runs), Homebrew's downloads, pip's, npm's, uv's and PlatformIO's download caches, the simulators' caches.
# NEVER cleared here (ask first, each for its own reason): iOS DeviceSupport (Xcode refetches it for a plugged-in
# phone), simulators themselves, ~/.cache/daemons (the retail builds the BPS patches are made against), CocoaPods,
# worktrees, Downloads, ROM releases (tools/rom_archive.sh trims those, on the user's word: T-795).
set -uo pipefail
GO=0; SNAP=0
for a in "$@"; do case "$a" in --go) GO=1;; --snapshots) SNAP=1;; -h|--help) sed -n 2,16p "$0"; exit 0;; *) echo "unknown: $a"; exit 2;; esac; done

free_gb() { df -k /System/Volumes/Data 2>/dev/null | awk 'END{printf "%.1f", $4/1048576}'; }
size() { du -sk "$1" 2>/dev/null | cut -f1; }
total=0
# clear one folder's CONTENTS (the folder itself stays). Refuses anything not under $HOME/Library or a known cache.
clear_dir() {
  local d="$1" why="$2" kb
  [[ -n "$d" && -d "$d" && "$d" == "$HOME"/* && "$d" != "$HOME" && "$d" != "$HOME/" ]] || return 0
  kb=$(size "$d"); kb=${kb:-0}
  (( kb > 1024 )) || return 0
  total=$((total + kb))
  printf '  %6s MB  %s  (%s)\n' "$((kb / 1024))" "${d/#$HOME/~}" "$why"
  (( GO )) && find "$d" -mindepth 1 -maxdepth 1 -exec rm -rf {} + 2>/dev/null
  return 0
}

echo "free now: $(free_gb) GB"
(( GO )) && echo "clearing:" || echo "would clear (run with --go):"

if pgrep -x xcodebuild >/dev/null || pgrep -x XCBBuildService >/dev/null; then
  echo "  (skipped) Xcode DerivedData: a build is running"
else
  clear_dir "$HOME/Library/Developer/Xcode/DerivedData" "Xcode rebuilds it"
fi
for d in "$HOME"/Library/Caches/*.ShipIt; do
  [[ -d "$d" ]] || continue
  if pgrep -f "$(basename "$d")" >/dev/null; then echo "  (skipped) ${d/#$HOME/~}: its updater is running"; continue; fi
  clear_dir "$d" "an app's downloaded update"
done
if command -v brew >/dev/null; then clear_dir "$(brew --cache 2>/dev/null)/downloads" "Homebrew's downloads"; fi
clear_dir "$HOME/Library/Caches/pip" "pip's downloads"
clear_dir "$HOME/.npm/_cacache" "npm's downloads"
clear_dir "$HOME/.cache/uv" "uv's downloads"
clear_dir "$HOME/.platformio/.cache" "PlatformIO's downloads"
clear_dir "$HOME/Library/Developer/CoreSimulator/Caches" "the simulators' caches"
echo "  total: $((total / 1024)) MB"

if (( SNAP )); then
  echo "Time Machine's local snapshots:"; tmutil listlocalsnapshots / | sed 's/^/  /'
  if (( GO )); then tmutil thinlocalsnapshots / 999999999999 4 | sed 's/^/  /'; else echo "  (with --go: thinned as far as macOS will)"; fi
fi
(( GO )) && echo "free now: $(free_gb) GB (space a local Time Machine snapshot still holds returns once it goes: --snapshots)"
exit 0
