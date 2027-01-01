#!/usr/bin/env python3
"""showcase.py -- the ShowCase (T-930): which finished tickets each channel presents. No model decides it.

    python3 tools/showcase.py features R2C1F           # each channel's presented tickets, and the rest (ALSO FINISHED)
    python3 tools/showcase.py features R2C1F --write   # and keep that in FRM/<cycle folder>/showcase.json

A channel presents two at most (DRAFT): those with pictures first, then the larger estimate, then by ticket.
"""
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tickets as tk  # noqa: E402

SUBJECT = re.compile(r"^ShowCase (R[1-9]\d{0,3}(?:C[1-9][FH]|L))\b")   # a ShowCase ticket's title; group 1 its cycle
PRESENTS = 2   # DRAFT


def order(feature):
    """Ticket order, as demopage sorts: the game's first, then by number."""
    return "TCEB".index(feature["ticket"][0]), int(re.sub(r"\D", "", feature["ticket"]))


def chosen(features, pictured, presents=PRESENTS):
    """(presented, also): presented channel by channel, also in ticket order. One with no channel is never presented."""
    channels = {}
    for f in sorted(features, key=order):
        if f["lead"]:
            channels.setdefault(f["lead"], []).append(f)
    shown = []
    for own in channels.values():
        shown += sorted(own, key=lambda f: (f["ticket"] not in pictured, -float(f["estimate"] or 0), order(f)))[:presents]
    return shown, sorted((f for f in features if f not in shown), key=order)


def picked(cy):
    """chosen() of what the cycle finished. A channel with no daemon presents nothing; its tickets still name it."""
    import demoaudio   # numpy and the companion: only here, so the tests run without them
    features = demoaudio.features(cy)
    real = {f["ticket"]: f["lead"] for f in features}
    seen = [{**f, "lead": f["lead"] if f["lead"] and demoaudio.daemon_of(f["lead"]) else None} for f in features]
    shown, also = chosen(seen, {f["ticket"] for f in features if demoaudio.pictures(f["ticket"])})
    return tuple([{**f, "lead": real[f["ticket"]]} for f in half] for half in (shown, also))


def listing(cy, got=None):
    """What showcase.json holds."""
    shown, also = got or picked(cy)
    return {"cycle": cy["name"], "presented": [f["ticket"] for f in shown],
            "also": [{"ticket": f["ticket"], "title": f["title"], "lane": f["lead"]} for f in also]}


def main():
    args = sys.argv[1:]
    if args[:1] != ["features"] or len(args) not in (2, 3) or args[2:] not in ([], ["--write"]):
        raise SystemExit(__doc__)
    cy = tk.frm_named(args[1])
    got = picked(cy)
    channel = None
    for f in got[0]:
        if f["lead"] != channel:
            channel = f["lead"]
            print(channel)
        print(f"  {f['ticket']:6} {f['title']}")
    print("ALSO FINISHED")
    for f in got[1]:
        print(f"  {f['ticket']:6} {f['lead'] or '-':10} {f['title']}")
    if args[2:]:
        path = tk.frm_folder(cy) / "showcase.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_text(json.dumps(listing(cy, got), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        os.replace(tmp, path)
        print(f"{path.relative_to(tk.ROOT)}: written")


if __name__ == "__main__":
    main()
