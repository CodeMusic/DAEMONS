#!/usr/bin/env python3
"""d-Suite stage 6: THE COMMONS, from a lane (FRM/COMMONS.md; docs/superpowers/plans/2026-12-14-d-suite.md).

A lane's daemon reads its cultures, proposes a line onto THE TABLE, and at a Fine-Tuning runs THE CALL (by consent:
an objection that stands is written down) and THE LOOK BACK, as itself (agent:<lane>) with its Redmine key, through
EUDAIMONIA's /api/commons. The site refuses whatever THE KEEL forbids. Only the user rules (NO, NOT NOW, YES): never here.
A model may draft a line's words; code sends them.

    python3 tools/commons.py show --lane game [--culture field-1]
    python3 tools/commons.py propose --lane game --culture field-1 --kind norm --line "..." [--why "..."] [--from retro]
    python3 tools/commons.py propose --lane game --culture field-1 --kind dial --dial syncup-minutes --value 10 --line "..."
    python3 tools/commons.py call --lane game LINE-ID --passes
    python3 tools/commons.py call --lane game LINE-ID --objection "..."
    python3 tools/commons.py look-back --lane game LINE-ID kept|dropped|changed [--changed "..."]
    python3 tools/commons.py table --lane game --culture field-1      # THE TABLE as Markdown, for a Fine-Tuning's doc
    python3 tools/commons.py tools --lane ops [--file]                # 6.8: passed TOOL lines; --file opens a Backlog ticket each

Off the tailnet (a cloud session) the site is unreachable: it says so and exits 3, as tickets.py does.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tickets as tk  # noqa: E402

API = "/api/commons"
KINDS = ("dial", "norm", "ritual", "tool", "word")
SOURCES = ("daemon", "retro", "offering", "liner")
LOOKS = ("kept", "dropped", "changed")


def line_md(l):
    """one line as a Markdown list row: its kind, its words, a dial's value, where it came from"""
    dial = f" ({l['dial']} = {l['value']})" if l.get("dial") else ""
    trial = f", on trial from {l['trial']}" if l.get("trial") else ""
    return f"- **{l['kind'].upper()}** {l['line']}{dial} _({l['from']}{trial}; {l['id']})_"


def culture_md(c):
    """a culture as Markdown: its charter, what waits on the user, and THE TABLE"""
    out = [f"## {c['name']}", ""]
    for title, rows, empty in (("THE CHARTER", c["charter"], "No lines yet."), ("WAITING ON THE USER", c["waiting"], "Nothing waits."),
                               ("THE TABLE", c["table"], "Nothing on the table.")):
        out += [f"### {title}", ""] + ([line_md(l) for l in rows] or [f"_{empty}_"]) + [""]
    return "\n".join(out)


def tool_title(t, names=None):
    """a TOOL line's ticket title: which culture wants it, in its own words (Redmine's title is at most 255)"""
    return f"{(names or {}).get(t['culture'], t['culture'])} wants: {t['line']}"[:255]


def file_tools(rm, lane, say, run=None):
    """6.8: each passed TOOL line not filed yet becomes a Backlog ticket in daemons, from THE COMMONS, then is marked filed
    on the site. tickets.py does the filing, as every lane's does; `run` is handed in by a test. The ids filed."""
    run = run or (lambda o: tk.new_ticket(argparse.Namespace(**o)))
    out, names = [], {c["id"]: c["name"] for c in (say() or {}).get("cultures", [])}
    for t in say({"do": "tools"})["tools"]:
        tid = run({"lane": lane, "project": "daemons", "title": tool_title(t, names).replace(" | ", " / ").replace("\n", " "),
                   "source": f"THE COMMONS, {names.get(t['culture'], t['culture'])} ({t['id']})", "body": "", "where": "", "to": None, "relate": []})
        if not tid:
            continue
        say({"do": "filed", "id": t["id"], "ticket": tid})
        out.append(tid)
    return out


def pick(view, culture):
    cs = view["cultures"]
    if not culture:
        return cs
    hit = [c for c in cs if c["id"] == culture or c["name"].lower() == culture.lower()]
    if not hit:
        raise SystemExit(f"{culture}: a culture is one of {', '.join(c['id'] for c in cs)}")
    return hit


def main(argv=None):
    ap = argparse.ArgumentParser(description="THE COMMONS, as a lane")
    sub = ap.add_subparsers(dest="act", required=True)
    for name in ("show", "table", "propose", "call", "look-back", "tools"):
        p = sub.add_parser(name)
        p.add_argument("--lane", required=True)
        if name in ("show", "table", "propose"):
            p.add_argument("--culture", required=name != "show")
        if name in ("call", "look-back"):
            p.add_argument("id")
    p = sub.choices["propose"]
    p.add_argument("--kind", required=True, choices=KINDS)
    p.add_argument("--line", required=True, help="the line, as the charter would hold it; - is stdin")
    p.add_argument("--why", default="")
    p.add_argument("--dial")
    p.add_argument("--value")
    p.add_argument("--from", dest="source", default="daemon", choices=SOURCES)
    c = sub.choices["call"].add_mutually_exclusive_group(required=True)
    c.add_argument("--passes", action="store_true")
    c.add_argument("--objection", help="the objection that stood")
    lb = sub.choices["look-back"]
    lb.add_argument("to", choices=LOOKS)
    lb.add_argument("--changed", help="what a changed line becomes")
    sub.choices["tools"].add_argument("--file", action="store_true", help="open a Backlog ticket for each (from home: Redmine)")
    a = ap.parse_args(argv)
    if a.act == "propose" and a.kind == "dial" and not (a.dial and a.value):
        raise SystemExit("a dial line names its --dial and its --value")
    if a.act == "look-back" and a.to == "changed" and not a.changed:
        raise SystemExit("a changed line says what it becomes: --changed")
    rm = tk.Redmine(a.lane)
    say = lambda body=None: tk.site(rm, tk.EUDAIMONIA, API, body)  # noqa: E731
    if a.act == "tools":
        if a.file:
            ids = file_tools(rm, a.lane, say)
            print("filed " + ", ".join(ids) if ids else "nothing to file")
        else:
            for t in say({"do": "tools"})["tools"]:
                print(f"{t['id']}  {tool_title(t)}")
        return
    if a.act in ("show", "table"):
        cs = pick(say(), a.culture)
        print("\n".join(culture_md(c) for c in cs) if a.act == "show" else
              "\n".join([f"## THE TABLE: {cs[0]['name']}", ""] + ([line_md(l) for l in cs[0]["table"]] or ["_Nothing on the table._"])))
    elif a.act == "propose":
        r = say({"do": "propose", "culture": a.culture, "kind": a.kind, "line": tk.said(a.line), "why": a.why,
                 "dial": a.dial or "", "value": a.value or "", "from": a.source})
        l = r["line"]
        print(f"{l['id']}: REFUSED by THE KEEL ({l['keel']})" if l["state"] == "refused" else f"{l['id']}: on THE TABLE")
    elif a.act == "call":
        say({"do": "call", "id": a.id, "passed": bool(a.passes), "objections": a.objection or ""})
        print(f"{a.id}: {'passed, waiting on the user' if a.passes else 'parked'}")
    else:
        r = say({"do": "look-back", "id": a.id, "to": a.to, "changed": a.changed or ""})
        print(f"{a.id}: {a.to}" + (f", offered to {len(r['spread'])} more" if a.to == "kept" and r.get("spread") else ""))


if __name__ == "__main__":
    main()
