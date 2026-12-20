#!/usr/bin/env python3
"""d-Suite stage 3.5: DOCS in THE MANIFOLD WORKSPACE, from a lane (docs/superpowers/plans/2026-12-14-d-suite.md).

A lane writes and reads docs on EUDAIMONIA as itself (agent:<lane>), with its Redmine key, through /api/workspace/docs.
Code builds every block; a model's words only ever go into a block's text. A lane writes straight into its own docs;
in anyone else's its edit arrives as a SUGGESTION, which someone who may edit accepts or declines (the site decides).
Nothing here writes a ticket, pay or a dial: the workspace never changes the record.

    python3 tools/workspace.py doc list --lane game [--folder WORLDS]
    python3 tools/workspace.py doc new --lane game --title "Pier notes" [--folder WORLDS] [--field WORLDS] [--band MANIFOLD] [--everyone] [--file notes.md | --file -]
    python3 tools/workspace.py doc share --lane game DOC-3 --field WORLDS --actor agent:audio [--editor agent:audio | field:WORLDS | band:MANIFOLD | everyone]   # its whole share, anew; none given: only its maker (E-132)
    python3 tools/workspace.py doc read --lane game DOC-3
    python3 tools/workspace.py doc add --lane game DOC-3 --text "..." [--type paragraph]
    python3 tools/workspace.py doc edit --lane game DOC-3 --block 2 --text "..."     # the 2nd block; a suggestion where it may not edit
    python3 tools/workspace.py doc comment --lane game DOC-3 --block 2 --text "..."

Off the tailnet (a cloud session) the site is unreachable: it says so and exits 3, as tickets.py does.
"""
import argparse
import os
import re
import sys
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tickets as tk  # noqa: E402

DOCS = "/api/workspace/docs"
HANDLE = re.compile(r"^DOC-\d+$")
TYPES = ("heading", "paragraph", "list", "quote", "table", "picture", "ticket", "daemon")


def blocks(md):
    """Markdown into the site's blocks: # headings, - or 1. lists, > quotes, | tables, the rest paragraphs. Each
    paragraph is one block; a list or a table stays whole."""
    out = []
    for part in re.split(r"\n\s*\n", (md or "").replace("\r", "").strip()):
        lines = [l for l in part.split("\n") if l.strip()]
        if not lines:
            continue
        first = lines[0].lstrip()
        if re.match(r"^#{1,6}\s", first) and len(lines) == 1:
            out.append({"type": "heading", "text": re.sub(r"^#{1,6}\s+", "", first).strip()})
        elif re.match(r"^#{1,6}\s", first):
            out.append({"type": "heading", "text": re.sub(r"^#{1,6}\s+", "", first).strip()})
            out.extend(blocks("\n".join(lines[1:])))
        elif all(re.match(r"^\s*([-*]|\d+\.)\s", l) or l.startswith("  ") for l in lines):
            out.append({"type": "list", "text": "\n".join(lines)})
        elif all(l.lstrip().startswith(">") for l in lines):
            out.append({"type": "quote", "text": "\n".join(re.sub(r"^\s*>\s?", "", l) for l in lines)})
        elif all(l.lstrip().startswith("|") for l in lines):
            out.append({"type": "table", "text": "\n".join(lines)})
        else:
            out.append({"type": "paragraph", "text": " ".join(l.strip() for l in lines)})
    return out


def markdown(doc):
    """A doc read back as Markdown, each block numbered for --block, with its suggestions and comments beneath."""
    out = [f"# {doc['title']}  ({doc['handle']}, by {doc['maker']}{', in ' + doc['folder'] if doc.get('folder') else ''})", ""]
    for n, b in enumerate(doc["blocks"], 1):
        t = b["text"]
        body = f"## {t}" if b["type"] == "heading" else "\n".join("> " + l for l in t.split("\n")) if b["type"] == "quote" else t
        out += [f"[{n}] {b['type']}" + (f", {b['held']['by']} writing" if b.get("held") else ""), body]
        out += [f"    SUGGESTED by {s['by']}: {s['text']}" for s in b.get("suggestions", [])]
        out += [f"    COMMENT by {c['by']}: {c['text']}" for c in b.get("comments", [])]
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def share_of(a):
    return {"everyone": bool(a.everyone), "fields": list(a.field or []), "bands": list(a.band or []), "actors": list(a.actor or []), "editors": list(a.editor or [])}


def write_doc(lane, title, md, folder="", share=None, base=None):
    """For the tools that make the record (3.6): the same notes, also as a doc in the Field's folder. Never fatal: where
    the site cannot be reached or refuses, it says so and the tool goes on. Its handle, or None."""
    try:
        r = tk.site(tk.Redmine(lane), base or tk.EUDAIMONIA, DOCS,
                    {"title": title[:200], "folder": folder, "share": share or {"everyone": True}, "blocks": blocks(md)[:2000]}, timeout=20)
        return r.get("handle")
    except SystemExit as e:   # tk.site exits on a refusal or an unreachable site; a doc is never worth a failed run
        print(f"workspace: the doc was not written ({e})", file=sys.stderr)
        return None


def syncup_md(sync):
    """A SyncUp's minutes: each seat's words, then the hands raised."""
    out = []
    for seat in sync.get("seats", []):
        out += [f"## {seat['lane']}" + (" (Conductor)" if seat.get("conductor") else ""), ""]
        out += [" ".join(l["text"] for l in seat.get("lines", []))
                or "(nothing said)", ""]
    if sync.get("hands"):
        out += ["## Hands raised", ""] + [f"- {h['by']} at {h['presenter']} ({h['kind']}, {h['about']}): {h['why']}" for h in sync["hands"]] + [""]
    return "\n".join(out)


def lines_md(lines):
    """A conversation's lines, speaker by speaker."""
    return "\n\n".join(f"**{l['speaker']}**: {l['text']}" for l in lines)


def liner_md(notes):
    """LINER NOTES, a line each, with its section where it has one."""
    return "\n".join(f"- {('[' + l['section'] + '] ') if l.get('section') else ''}{l['text']}" for l in notes.get("lines", []))


def block_id(doc, n):
    if not (1 <= n <= len(doc["blocks"])):
        raise SystemExit(f"{doc['handle']} has blocks 1 to {len(doc['blocks'])}")
    return doc["blocks"][n - 1]["id"]


def main(argv=None):
    ap = argparse.ArgumentParser(description="DOCS in THE MANIFOLD WORKSPACE, as a channel")
    sub = ap.add_subparsers(dest="what", required=True)
    d = sub.add_parser("doc").add_subparsers(dest="act", required=True)
    for name in ("list", "new", "read", "share", "add", "edit", "comment"):
        p = d.add_parser(name)
        p.add_argument("--lane", required=True)
        if name not in ("list", "new"):
            p.add_argument("handle")
        if name == "list":
            p.add_argument("--folder")
        if name == "new":
            p.add_argument("--title", required=True)
            p.add_argument("--folder", default="")
            p.add_argument("--file", help="Markdown to make its blocks from; - is stdin")
        if name in ("new", "share"):
            p.add_argument("--everyone", action="store_true", help="share it with the whole org: everyone signed in")
            p.add_argument("--field", action="append", help="share it with a Field, by name (again for more)")
            p.add_argument("--band", action="append", help="share it with a band, by name (again for more)")
            p.add_argument("--actor", action="append", help="share it with person:NAME or agent:CHANNEL")
            p.add_argument("--editor", action="append", help="of those, who may edit: agent:CHANNEL, field:NAME, band:NAME or everyone")
        if name in ("add", "edit", "comment"):
            p.add_argument("--text", required=True, help="the words; - is stdin")
        if name in ("edit", "comment"):
            p.add_argument("--block", type=int, required=True, help="which block, from 1 (doc read numbers them)")
        if name == "add":
            p.add_argument("--type", default="paragraph", choices=TYPES)
    a = ap.parse_args(argv)
    if getattr(a, "handle", None) and not HANDLE.match(a.handle):
        raise SystemExit(f"{a.handle}: a doc is DOC-<n>")
    rm = tk.Redmine(a.lane)
    say = lambda path, body=None: tk.site(rm, tk.EUDAIMONIA, path, body)  # noqa: E731
    if a.act == "list":
        q = f"?folder={quote(a.folder)}" if a.folder else ""
        for x in say(DOCS + q)["docs"]:
            whose = "YOURS" if x.get("yours") else "SHARED"
            print(f"{x['handle']:<8} {whose:<6} {x['title']}  ({x['maker']}{', ' + x['folder'] if x['folder'] else ''})")
    elif a.act == "new":
        md = tk.said(a.file) if a.file == "-" else open(a.file, encoding="utf8").read() if a.file else ""
        r = say(DOCS, {"title": a.title, "folder": a.folder, "share": share_of(a), "blocks": blocks(md)})
        print(r["handle"])
    elif a.act == "share":
        s = say(f"{DOCS}/{a.handle}", {"do": "share", "share": share_of(a)})["doc"]["share"]
        to = (["the org"] if s["everyone"] else []) + s.get("bands", []) + s["fields"] + s["actors"]
        print(f"{a.handle}: shared with {', '.join(to)}" if to else f"{a.handle}: only its maker")
    elif a.act == "read":
        sys.stdout.write(markdown(say(f"{DOCS}/{a.handle}")["doc"]))
    else:
        doc = say(f"{DOCS}/{a.handle}")["doc"]
        words = tk.said(a.text)
        if a.act == "add":
            say(f"{DOCS}/{a.handle}", {"do": "add", "type": a.type, "text": words})
            print(f"added to {a.handle}")
        elif a.act == "edit":
            r = say(f"{DOCS}/{a.handle}", {"do": "edit", "block": block_id(doc, a.block), "text": words})
            if r.get("done") == "edited":
                say(f"{DOCS}/{a.handle}", {"do": "release", "block": block_id(doc, a.block)})
            print(f"{a.handle} block {a.block}: {r.get('done')}")
        else:
            say(f"{DOCS}/{a.handle}", {"do": "comment", "block": block_id(doc, a.block), "text": words})
            print(f"commented on {a.handle} block {a.block}")


if __name__ == "__main__":
    main()
