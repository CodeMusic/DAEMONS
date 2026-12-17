#!/usr/bin/env bash
# Brings DAEMONS and every repository linked here (REPOSYMMAP.md) up to date, each with `git pull --ff-only` on the
# branch it is on. Nothing is merged, rebased, stashed or switched: a repository that can't simply move forward is
# left as it is and named, with why.
#
#   ./pullDaemons.sh            # this machine
#   ./pullDaemons.sh --both     # this machine, then the other one over ssh (roverbyteseer <-> the laptop)
#
# The other machine is DAEMONS_OTHER if set, else the laptop from roverbyteseer and roverbyteseer from anywhere else.
set -uo pipefail
cd "$(dirname "$0")"
export GIT_TERMINAL_PROMPT=0   # a private repository this machine can't read fails at once, never waits on a password

one() { # name dir
  local name=$1 dir=$2 branch up before after n
  branch=$(git -C "$dir" branch --show-current 2>/dev/null)
  if [[ -z $branch ]]; then echo "$name|-|skipped: not on a branch"; return; fi
  if [[ -e $(git -C "$dir" rev-parse --git-path MERGE_HEAD) || -d $(git -C "$dir" rev-parse --git-path rebase-merge) || -d $(git -C "$dir" rev-parse --git-path rebase-apply) ]]; then
    echo "$name|$branch|skipped: a merge or rebase is in progress"; return; fi
  if ! up=$(git -C "$dir" rev-parse --abbrev-ref '@{u}' 2>/dev/null); then echo "$name|$branch|skipped: this branch follows nothing"; return; fi
  before=$(git -C "$dir" rev-parse HEAD)
  if ! out=$(git -C "$dir" pull -q --ff-only 2>&1); then
    echo "$name|$branch|NOT PULLED: $(tr '\n' ' ' <<<"$out" | sed -E 's/  +/ /g' | cut -c1-140)"; return; fi
  after=$(git -C "$dir" rev-parse HEAD)
  n=$(git -C "$dir" rev-list --count "$before..$after")
  local dirty=""; [[ -n $(git -C "$dir" status --porcelain --untracked-files=no) ]] && dirty=" (has uncommitted changes)"
  if [[ $n == 0 ]]; then echo "$name|$branch|up to date$dirty"; else echo "$name|$branch|pulled $n commit$([[ $n == 1 ]] || echo s)$dirty"; fi
}

repos=("DAEMONS|.")
for link in *; do [[ -L $link && -d $link/.git || -L $link && -f $link/.git ]] && repos+=("$link|$link"); done

echo "== $(scutil --get LocalHostName 2>/dev/null || hostname -s)"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
i=0
for r in "${repos[@]}"; do one "${r%%|*}" "${r#*|}" >"$tmp/$i" & i=$((i + 1)); done
wait
failed=0
for ((k = 0; k < i; k++)); do
  IFS='|' read -r name branch said <"$tmp/$k"
  printf '  %-14s %-16s %s\n' "$name" "$branch" "$said"
  [[ $said == NOT* ]] && failed=1
done

if [[ ${1:-} == --both ]]; then
  if [[ -n ${DAEMONS_OTHER:-} ]]; then other=$DAEMONS_OTHER
  elif [[ $(scutil --get LocalHostName 2>/dev/null) == roverbyteseer ]]; then other=laptop
  else other=roverbyte@roverbyteseer; fi
  echo
  if ! ssh -o ConnectTimeout=8 -o BatchMode=yes "$other" 'cd ~/Projects/DAEMONS && git pull -q --ff-only; ./pullDaemons.sh' 2>/dev/null; then
    echo "== $other did not answer, or could not pull: run ./pullDaemons.sh there"; failed=1
  fi
fi
exit $failed
