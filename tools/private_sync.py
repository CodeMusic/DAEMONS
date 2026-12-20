#!/usr/bin/env python3
"""One Syncthing folder per private path (T-636, made fast 2026-11-30).

Each repo's root `.stignore` stays THE LIST of private paths: its `!/` lines, read by this tool and by
tools/private_archive.sh. Syncthing no longer shares the repo root itself: a negated pattern deeper than the top level
(`!/docs/private`) stops Syncthing skipping ignored directories, so every scan walked the whole repo -- worktrees,
node_modules, .theatre -- about ten minutes, hourly, holding up every new file behind it.

So each `!/` line becomes a folder of its own, rooted where nothing big lies beneath it:
  - a directory (`!/docs/private`) is a folder rooted at that directory, sharing all of it;
  - a file or a glob (`!/docs/books/sealed.pdf`, `!/gfx/drafts/crystal_back_*`) is a folder rooted at its parent
    sharing only `!/<name>` -- a top-level pattern, so the parent's subdirectories are skipped unwalked -- and the
    name of its conflict copies, so the machine that lost a conflict does not keep the only copy (T-817).
Old versions keep their place: `<repo>/.stversions/<root>/...`, as when the repo root was the folder.

Run it on BOTH machines (same list, same folder ids); without --write it reports. --write also retires the old
repo-root folder (it deletes no files). Run with the system python3: stdlib only.

    python3 tools/private_sync.py                 # report
    python3 tools/private_sync.py --write         # make the folders, retire the repo-root ones
    ssh roverbyte@roverbyteseer python3 - --write < tools/private_sync.py
"""
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HOME = Path.home()
REPOS = {  # repo -> (folder-id prefix, label)
    HOME / "Projects/DAEMONS": ("daemons-private", "DAEMONS private"),
    HOME / "Projects/daemons-companion": ("companion-private", "companion private"),
}
GLOB = re.compile(r"[*?\[]")
DEFAULT_VERSIONING = {"type": "staggered", "params": {"cleanInterval": "3600", "maxAge": "7776000"},
                      "cleanupIntervalS": 3600, "fsType": "basic"}


def api():
    conf = HOME / "Library/Application Support/Syncthing/config.xml"
    root = ET.parse(conf).getroot()
    key = root.find("gui/apikey").text
    addr = root.find("gui/address").text

    def call(method, path, body=None):
        req = urllib.request.Request(f"http://{addr}{path}", method=method,
                                     data=None if body is None else json.dumps(body).encode(),
                                     headers={"X-API-Key": key, "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=30) as r:
            data = r.read()
        return json.loads(data) if data.strip() else None
    return call


def conflicts(name):
    """The pattern Syncthing's conflict copies of `name` match: name.sync-conflict-<date>-<time>-<device>.ext"""
    stem, ext = os.path.splitext(name)
    return f"{stem}.sync-conflict-*{ext}"


def plan(repo, prefix, label):
    """{folder id: (root relative to repo, [stignore lines])} from the repo's `!/` lines."""
    groups = {}
    for line in (repo / ".stignore").read_text().splitlines():
        if not line.startswith("!/"):
            continue
        rel = line[2:].rstrip("/")
        if not GLOB.search(rel) and (repo / rel).is_dir():
            root, pattern = rel, None
        else:
            root, pattern = os.path.dirname(rel), "!/" + os.path.basename(rel)
        g = groups.setdefault(root, [])
        if pattern:
            g.append(pattern)
            if not rel.endswith("*"):  # a trailing * takes them in already
                g.append("!/" + conflicts(os.path.basename(rel)))
    out = {}
    for root, patterns in groups.items():
        fid = prefix + "--" + re.sub(r"[^a-z0-9]+", "-", root.lower()).strip("-")
        lines = ["// Made by tools/private_sync.py from the repo's root .stignore -- edit that, then rerun.",
                 *patterns, "(?d).DS_Store", *(["*"] if patterns else [])]
        out[fid] = (root, lines)
    return out


def main():
    write = "--write" in sys.argv
    call = api()
    me = call("GET", "/rest/system/status")["myID"]
    folders = {f["id"]: f for f in call("GET", "/rest/config/folders")}
    devices = [d["deviceID"] for d in call("GET", "/rest/config/devices")]
    for repo, (prefix, label) in REPOS.items():
        if not (repo / ".stignore").exists():
            print(f"{repo}: no .stignore, skipped")
            continue
        old = next((f for f in folders.values() if Path(f["path"]) == repo), None)
        template = old or next((f for f in folders.values() if f["id"].startswith(prefix + "--")), None)
        share = [d["deviceID"] for d in template["devices"]] if template else devices
        versioning = dict(template["versioning"]) if template else dict(DEFAULT_VERSIONING)
        for fid, (root, lines) in plan(repo, prefix, label).items():
            path = repo / root
            have = folders.get(fid)
            state = "ok" if have and Path(have["path"]) == path else ("MOVE" if have else "NEW")
            print(f"{state:4} {fid:45} {path}  {' '.join(l for l in lines[1:])}")
            if not write:
                continue
            path.mkdir(parents=True, exist_ok=True)
            (path / ".stfolder").mkdir(exist_ok=True)
            st = path / ".stignore"
            if not st.exists() or st.read_text().splitlines() != lines:  # before the folder exists: no unignored scan
                tmp = path / ".stignore.tmp"
                tmp.write_text("\n".join(lines) + "\n")
                tmp.replace(st)
            if state == "ok":
                continue
            body = {
                "id": fid, "label": f"{label} {root}", "path": str(path), "type": "sendreceive",
                "devices": [{"deviceID": d} for d in sorted(set(share) | {me})],
                "rescanIntervalS": 3600, "fsWatcherEnabled": True, "fsWatcherDelayS": 10,
                "order": "random", "minDiskFree": {"value": 500, "unit": "MB"},
                "versioning": {**versioning, "fsPath": str(repo / ".stversions" / root)},
            }
            call("PUT", f"/rest/config/folders/{fid}", body)
        if old:
            print(f"RETIRE {old['id']:43} {repo}  (the repo root; no files are deleted)")
            if write:
                call("DELETE", f"/rest/config/folders/{old['id']}")
    if not write:
        print("\n(report only: --write to apply)")


if __name__ == "__main__":
    main()
