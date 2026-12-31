#!/usr/bin/env python3
"""THE DOCUMENT SHELF (T-828; the user, 2026-12-08): every project's .md files, in one tidy place on ROVER_DATA.

    python3 tools/docshelf.py            # what would change
    python3 tools/docshelf.py --write    # bring /Volumes/ROVER_DATA/DOCUMENTS up to date (on roverbyteseer)

Git holds the documents; the shelf is a copy to read and keep, never the place to edit one. It reads each project's
newest pushed version this machine has, so commit, push and pull first. For each project:

    Wiki/                what its GitHub wiki is made from
    Designs and plans/   specs and plans
    Documents/           the rest of docs/
    In the code/         READMEs and notes, at the paths they have in the code

ONLY PUBLIC PROJECTS, and only files in git: ROVER_DATA is shared at home with guests let in. docs/private/ is never
read (tools/private_archive.sh keeps that, encrypted). A document that leaves git is moved to Retired/, not deleted, and
a file a person put on the shelf is never touched.
"""
import argparse, os, shutil, subprocess, sys
from pathlib import Path

SHELF = Path(os.environ.get("DOCSHELF_DEST", "/Volumes/ROVER_DATA/DOCUMENTS"))
HOME = Path.home() / "Projects"
PROJECTS = {  # the shelf's folder: the repository. Public ones only.
    "Blog": "daemons-blog", "Companion": "daemons-companion", "DAEMICOM": "daemons-DAEMICOM", "DAEMONS": "DAEMONS", "DAEVO": "daemons-DAEVO", "Embodied": "daemons-embodied",
    "Eudaimonia": "daemons-eudaimonia", "Game - AI player": "gpt-play-pokemon-firered-daemons",
    "Game - GBA": "pokefirered-daemons", "Game - Game Boy": "pokered-daemons", "Hermes": "daemons-hermes", "Praxis": "daemons-praxis",
    "Redmine": "daemons-redmine", "Server": "daemons-server", "Site": "daemons-site", "Tiiny Daemons": "the-tiiny-daemons",
    "n8n": "daemons-n8n"}
LIST = ".docshelf"   # in each project's folder: the files this tool put there


def git(repo, *a):
    return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, check=True).stdout


def newest(repo):
    for ref in ("origin/HEAD", "origin/context-content", "origin/main", "origin/master"):
        if ref == "origin/HEAD" and repo.name in ("pokefirered-daemons", "pokered-daemons",
                                                  "gpt-play-pokemon-firered-daemons"):
            continue                     # these forks' own work is on context-content
        if subprocess.run(["git", "-C", str(repo), "rev-parse", "-q", "--verify", ref], capture_output=True).returncode == 0:
            return ref
    raise SystemExit(f"{repo}: no pushed branch found")


def place(path):
    p = path.split("/")
    if p[0] == "wiki":
        return "Wiki/" + "/".join(p[1:])
    if path.startswith("docs/superpowers/"):
        return "Designs and plans/" + "/".join(p[2:])
    if p[:2] == ["docs", "plans"]:
        return "Designs and plans/plans/" + "/".join(p[2:])
    if p[0] == "docs":
        return "Documents/" + "/".join(p[1:])
    return "In the code/" + path


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--write", action="store_true"); a = ap.parse_args()
    if not SHELF.parent.is_dir() or (str(SHELF).startswith("/Volumes/") and not os.path.ismount(SHELF.parent)):
        print("docshelf: ROVER_DATA isn't plugged in here; run this on roverbyteseer"); return 0
    new = changed = retired = 0; rows = []
    for name, repo_name in PROJECTS.items():
        repo, dest = HOME / repo_name, SHELF / name
        if not (repo / ".git").exists():
            print(f"  {name}: no {repo} here, left as it is"); continue
        ref = newest(repo)
        want = {}
        for entry in git(repo, "ls-tree", "-rz", ref).decode().split("\0"):
            if not entry:
                continue
            meta, path = entry.split("\t", 1); mode = meta.split()[0]
            if not path.lower().endswith(".md") or mode not in ("100644", "100755") or "docs/private/" in path:
                continue
            want.setdefault(place(path), path)
        listed = dest / LIST
        had = set(listed.read_text().splitlines()) if listed.exists() else set()
        mine = set()
        for rel, path in want.items():
            f, data = dest / rel, git(repo, "show", f"{ref}:{path}")
            if f.exists() and rel not in had and f.read_bytes() != data:
                print(f"  {name}/{rel}: someone else's file is there, left as it is"); continue
            mine.add(rel)
            if f.exists() and f.read_bytes() == data:
                continue
            new, changed = new + (not f.exists()), changed + f.exists()
            if a.write:
                f.parent.mkdir(parents=True, exist_ok=True); f.write_bytes(data)
        for rel in sorted(had - set(want)):
            f = dest / rel
            if f.exists():
                retired += 1
                if a.write:
                    to, n = dest / "Retired" / rel, 1
                    while to.exists():
                        n += 1; to = (dest / "Retired" / rel).with_suffix(f".{n}.md")
                    to.parent.mkdir(parents=True, exist_ok=True); shutil.move(f, to)
        if a.write:
            dest.mkdir(parents=True, exist_ok=True); listed.write_text("\n".join(sorted(mine)) + "\n")
        rows.append((name, len(mine)))
    if a.write:
        lines = ["# The document shelf", "", "Every DAEMONS project's documents, copied from GitHub. Don't edit one here:",
                 "the next copy replaces it. `tools/docshelf.py` in DAEMONS makes this.", "", "| Project | Documents |",
                 "|---|---|"] + [f"| [{n}](<{n}>) | {c} |" for n, c in rows] + ["",
                 "In each: **Wiki**, **Designs and plans**, **Documents**, **In the code** (READMEs and notes), and",
                 "**Retired** for what has left the project. Private papers are not here; they are in the encrypted archive.", ""]
        (SHELF / "README.md").write_text("\n".join(lines))
    print(f"docshelf: {new} new, {changed} changed, {retired} retired, of {sum(c for _, c in rows)}"
          + ("" if a.write else " (nothing written; --write)"))
    return 0


sys.exit(main())
