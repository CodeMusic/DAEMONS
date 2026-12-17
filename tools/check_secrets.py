#!/usr/bin/env python3
"""check_secrets.py -- the four things that never go in public writing, grepped for (T-555).

CLAUDE.md names four secrets the game asks the player to work out. They live in docs/private/ (gitignored). The
2026-09-27 redaction swept them out of the tracked files once; by 2026-11-04 three of the four were readable again
in five files. This check keeps that from happening a third time.

It reads its patterns from `docs/private/secrets_patterns.txt` -- one regular expression per line, `#` comments,
`## <label>` headings naming the section each pattern belongs to -- and greps every tracked text file. On a hit it
prints the file, the line number and the section label, NEVER the matched text (a check that quoted the secret
into a log would be the leak). Where the patterns file is absent (a fresh clone, a cloud session, a worktree) it
passes quietly and says so: the check cannot carry the patterns itself, because the patterns are the secrets.

It greps five other public repos too (T-741: the companion, eudaimonia, embodied, praxis and DAEMICOM), wherever each is
cloned beside this one -- their tracked files as they stand in that checkout, whatever branch it is on.

`--outgoing REPO BASE TIP` reads what a push would send instead (T-639): every line the commits in BASE..TIP add, their
messages and file names, in any repository. There, anything it cannot read is a failure, the patterns file included.

Run from the repo root; `--quiet` prints only failures, `--here` leaves the other repos out. It is in the push routine's step 2.
"""
import hashlib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATTERNS = ROOT / "docs/private/secrets_patterns.txt"
TEXT = {".md", ".txt", ".json", ".html", ".css", ".py", ".sh", ".inc", ".c", ".h", ".s", ".yml", ".yaml", ".toml", ".mk", ".tex",
        ".ts", ".tsx", ".js", ".mjs", ".jsx", ".cpp", ".ino", ".swift", ".kt", ".svg"}
quiet = "--quiet" in sys.argv
# the other public repos (T-741): beside the main checkout, which a worktree's own folder is not
OTHERS = [Path.home() / "Projects" / r for r in ("daemons-companion", "daemons-eudaimonia", "daemons-embodied", "daemons-praxis", "daemons-DAEMICOM")]

# Lines a pattern matches that the user judged clues, not the secret (2026-11-14): two of CALLOW SCHOOL's chalkboard
# rows in docs/school.md, each one dated in-game line on its own. Each is accepted only as that exact line in that file
# (a SHA-256 of the line, so the text is not repeated here): change a word and it is checked again.
ACCEPTED = {
    ("docs/school.md", "3df9b866529a3c1d9d3ff046977849a4be50937644899305004065f36560f9a1"),
    ("docs/school.md", "33a20e530ad7e6260c1102eb43f4b4dfcd9fbbbcaf4b1377e8473720b3c173b2"),
    # a daemon's face, drawn by coordinates: a run of numbers that only looks like §1 (T-741)
    ("daemons-companion/server/data/faces.json", "fc3724eabad14303b642a2dbbab27f2a0cdaced573fb904f3d8a87cd3221a01e"),
}
# Asked of the user on T-741: may the companion carry the NOTEBOOK's dated pages as plain data? The game's own words, so
# the line is named and does not fail the check until they answer.
ASKED = {
    ("daemons-companion/server/data/notebook.json", "36b17d0f64dfe2453c4af3de8627715a4bf80f77dba6277d41c0c36e6a4d6ce6"),
    ("daemons-companion/server/data/notebook.json", "887d2b1d6267b8445f4c81eb6b0c48df5e53021872aa0289b90aa1ddfe5b0498"),
}

if not PATTERNS.exists():
    if "--outgoing" in sys.argv:
        print("check_secrets: no patterns here, so what would be pushed cannot be read")
        sys.exit(1)
    print("check_secrets: no docs/private/secrets_patterns.txt here (a fresh clone, a cloud session or a worktree); "
          "nothing checked. Run it where docs/private/ is.")
    sys.exit(0)

patterns = []
label = "SECRETS"
for raw in PATTERNS.read_text(encoding="utf-8").splitlines():
    line = raw.strip()
    if not line:
        continue
    if line.startswith("## "):
        label = line[3:].strip()
        continue
    if line.startswith("#"):
        continue
    try:
        patterns.append((label, re.compile(line)))
    except re.error as e:
        print(f"FAIL  bad pattern under {label}: {e}")
        sys.exit(1)



def outgoing(repo, base, tip):
    """(where, label) for each line the commits in base..tip add that states a secret, by commit, never with the line."""
    def git(*args):
        return subprocess.run(["git", "-C", str(repo), "-c", "core.quotePath=false", *args],
                              capture_output=True, check=True).stdout.decode("utf-8", "replace")

    def label_of(text):
        return next((lab for lab, rx in patterns if rx.search(text)), None)

    name, found = "" if repo.name == "DAEMONS" else repo.name + "/", []
    for sha in git("rev-list", "--reverse", f"{base}..{tip}").split():
        at = sha[:10]
        for line in git("log", "-1", "--format=%B", sha).split("\n"):
            if label_of(line):
                found.append((f"{at} its message", label_of(line)))
        # every file against every parent, and never as a rename, which would leave the unchanged lines out
        how = ("diff-tree", "-r", "-m", "--root", "--no-commit-id", "--no-renames")
        for path in set(git(*how, "--name-only", "-z", sha).split("\0")):
            if label_of(path):
                found.append((f"{at} a file's name", label_of(path)))
        path, body = "", False
        for line in git(*how, "-p", "-U0", "--no-color", "--no-ext-diff", "--no-textconv", "--src-prefix=a/", "--dst-prefix=b/",
                        sha).split("\n"):
            if line.startswith("diff --git "):
                path, body = line.split(" b/")[-1], False
            elif line.startswith("@@"):
                body = True
            elif not body and line.startswith("+++ b/"):
                path = line[6:].rstrip("\t")
            elif not body and line.startswith("Binary files ") and not line.endswith(" and /dev/null differ"):
                if Path(path).suffix.lower() in TEXT:
                    found.append((f"{at} {path}", "nothing that could be read: git calls this text file binary"))
            elif body and line.startswith("+"):
                text = line[1:].rstrip("\r")
                lab = label_of(text)
                if lab and (name + path, hashlib.sha256(text.encode("utf-8")).hexdigest()) not in ACCEPTED | ASKED:
                    found.append((f"{at} {'a file' if label_of(path) else path}", lab))
    return found


if "--outgoing" in sys.argv:
    where, base, tip = sys.argv[sys.argv.index("--outgoing") + 1:][:3]
    bad = outgoing(Path(where).resolve(), base, tip) if patterns else [("the patterns file", "no pattern at all")]
    for spot, lab in bad:
        print(f"FAIL  {spot}:  states {lab}")
    sys.exit(1 if bad else 0)

repos = [("", ROOT)] + ([] if "--here" in sys.argv else [(p.name + "/", p) for p in OTHERS if (p / ".git").exists()])
hits, count = [], 0
for name, root in repos:
    files = subprocess.run(["git", "ls-files", "-z"], cwd=root, capture_output=True, text=True, check=True).stdout.split("\0")
    for rel in files:
        if not rel or Path(rel).suffix.lower() not in TEXT or rel.startswith("docs/private/"):
            continue
        p = root / rel
        if not p.is_file():
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        count += 1
        for n, line in enumerate(text.split("\n"), 1):
            for lab, rx in patterns:
                if rx.search(line):
                    it = (name + rel, hashlib.sha256(line.encode("utf-8")).hexdigest())
                    if it in ASKED:
                        print(f"asked {name + rel}:{n}  {lab}: waits on the user (T-741)")
                    elif it not in ACCEPTED:
                        hits.append((name + rel, n, lab))
                    break

if hits:
    for rel, n, lab in hits:
        print(f"FAIL  {rel}:{n}  states {lab}")
    print(f"\n{len(hits)} line(s) state a secret in a tracked file. Sweep each to a [private: SECRETS §n] marker.")
    sys.exit(1)
if not quiet:
    print(f"check_secrets: clean ({len(patterns)} patterns, {count} tracked text files in {len(repos)} repos)")
