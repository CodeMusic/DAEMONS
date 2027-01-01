#!/usr/bin/env python3
"""showcase.py -- the ShowCase (T-930): which finished tickets each channel presents, and the ticket that gets one
made when a cycle ends. No model decides either.

    python3 tools/showcase.py features R2C1F           # each channel's presented tickets, and the rest (ALSO FINISHED)
    python3 tools/showcase.py features R2C1F --write   # and keep that in FRM/<cycle folder>/showcase.json
    python3 tools/showcase.py due                      # whether the cycle just ended is owed a ShowCase; changes nothing
    python3 tools/showcase.py due --act                # and open its ticket, Ready in the running cycle

A channel presents two at most (DRAFT): those with pictures first, then the larger estimate, then by ticket.
One ShowCase ticket a cycle, for the Conductor whose turn it is.
"""
import argparse
import datetime
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import metronome  # noqa: E402
import org  # noqa: E402
import refinement  # noqa: E402
import tickets as tk  # noqa: E402

SUBJECT = re.compile(r"^ShowCase (R[1-9]\d{0,3}(?:C[1-9][FH]|L))\b")   # a ShowCase ticket's title; group 1 its cycle
PRESENTS = 2   # DRAFT
SINCE = "R2C1F"   # the first cycle whose ShowCase is made this way; none before it is owed one (DRAFT)


def order(feature):
    """Ticket order, as demopage sorts: the game's first, then by number."""
    key = feature["ticket"]
    at = "TCEB".find(key[:1]) if key else -1   # a key with no such letter sorts after them
    return at if at >= 0 else len("TCEB"), int(re.sub(r"\D", "", key) or 0)


def points(estimate):
    """An estimate as a number; 0 where it is none."""
    try:
        return float(estimate or 0)
    except ValueError:
        return 0.0


def chosen(features, pictured, presents=PRESENTS):
    """(presented, also): presented channel by channel, also in ticket order. One with no channel is never presented."""
    channels = {}
    for f in sorted(features, key=order):
        if f["lead"]:
            channels.setdefault(f["lead"], []).append(f)
    shown = []
    for own in channels.values():
        shown += sorted(own, key=lambda f: (f["ticket"] not in pictured, -points(f["estimate"]), order(f)))[:presents]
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


def previous(cy):
    """The cycle before this one; None for the first."""
    return tk.frm_cycle(cy["n"] - 1) if cy["n"] else None


def makers(fields, signers, workers, mode="every"):
    """The Conductors' channels that may make a ShowCase, Field by Field: Claude works them, none works alone, and THE
    METRONOME wakes them (`mode` is its setting: under "desk", only a desk channel)."""
    return [lane for field in fields for lane in signers.get(field, [])
            if workers.get(lane, "claude") == "claude" and lane not in metronome.ALONE
            and (mode != "desk" or lane in metronome.DESK)]


def turn(makers, made):
    """Who makes the next: one who never has, else who did longest ago. made is oldest first."""
    last = {lane: n for n, lane in enumerate(made)}
    return min(makers, key=lambda lane: last.get(lane, -1), default=None)


def has_page(cy):
    return (tk.frm_folder(cy) / "demo.html").exists()


def key_of(issue):
    return tk.cf(issue).get("Ticket") or ""


def title_of(issue):
    """A ticket's title: its subject without its own id."""
    return re.sub(r"^%s\s+" % re.escape(key_of(issue)), "", issue["subject"])


def finished(cy, rm):
    """Whether the cycle finished anything a ShowCase could show; a ShowCase's own ticket is not it."""
    for project in tk.PROJECT_OF.values():
        vid = rm.versions(project).get(cy["name"])
        if vid and any(i["status"]["name"] in tk.DONE and key_of(i) and not SUBJECT.match(title_of(i))
                       for i in rm.in_version(vid)):
            return True
    return False


def due(today, rm, mode="every"):
    """What is to be done today about the last cycle's ShowCase: do is "open", "ready" or None, and why says why.
    `mode` is THE METRONOME's setting for the channels it wakes."""
    now = tk.frm_cycle_on(today)
    cy = now and previous(now)
    d = {"cycle": cy and cy["name"], "into": now and now["name"], "do": None, "why": None, "maker": None, "ticket": None}

    def say(why, do=None):
        d.update(do=do, why=why)
        return d

    if not cy:
        return say("no cycle has ended yet")
    if cy["start"] < tk.frm_named(SINCE)["start"]:
        return say(f"{cy['name']} ended before {SINCE}, the first cycle whose ShowCase is made this way")
    if has_page(cy):
        return say(f"{cy['name']}'s page is there")
    earlier = [(m.group(1), i) for i in sorted(rm.issues("daemons"), key=lambda i: i["id"])
               if key_of(i) and (m := SUBJECT.match(title_of(i)))]
    had = next((i for name, i in earlier if name == cy["name"]), None)
    no_version = f"{d['into']}, the running cycle, is not in the tracker yet"
    if had:
        d.update(ticket=key_of(had), maker=refinement.lane_of(had))
        if had["status"]["name"] != "Backlog" or had.get("fixed_version"):
            return say(f"{d['ticket']} is its ticket already, {had['status']['name']}")
        if d["into"] not in rm.versions("daemons"):
            return say(no_version)
        return say(f"{d['ticket']} was opened and never made Ready", "ready")
    if d["into"] not in rm.versions("daemons"):
        return say(no_version)
    if not finished(cy, rm):
        return say(f"{cy['name']} finished nothing to show")
    made = [refinement.lane_of(i) for _, i in earlier]   # a cancelled one too: a skipped cycle is not made up for
    d["maker"] = turn(makers(org.FIELDS, org.SIGNERS, org.WORKERS, mode), [lane for lane in made if lane])
    if not d["maker"]:
        return say("no Conductor's channel that Claude works and THE METRONOME wakes is known")
    return say(f"{cy['name']} has no ShowCase, and it is channel {d['maker']}'s turn", "open")


def act(d, rm):
    """Do what due() said. Returns the ticket's id, or None where there was nothing to do."""
    if not d["do"]:
        return None
    ready = {"status_id": rm.statuses()["Ready for Development"],   # read first: no ticket is opened that can't be made Ready
             "fixed_version_id": rm.versions("daemons")[d["into"]]}
    key = d["ticket"]
    if d["do"] == "open":
        key = tk.new_ticket(argparse.Namespace(   # every word of it DRAFT
            title=f"ShowCase {d['cycle']}: what the cycle finished, shown by its daemons",
            body=f"Make {d['cycle']}'s ShowCase by FRM/README.md's Making a ShowCase: the list, the words, the check, "
                 "the recording, the page, then a pull request.",
            where="FRM/README.md, Making a ShowCase", source=f"THE METRONOME, {datetime.date.today().isoformat()}",
            lane="ops", project="daemons", to=d["maker"], estimate="5", step_of=None, latent=False, goal=None, relate=[]))
    tk.update(rm, key, ready,   # DRAFT
              f"Made Ready in {d['into']} for channel {d['maker']}, because {d['cycle']}'s ShowCase is owed.")
    return key


def due_command(write):
    org.refresh()
    rm = tk.Redmine("ops")
    mode = metronome.settings(rm).get("lanes", "desk")
    d = due(datetime.date.today(), rm, mode)
    print(f"cycle: {d['cycle'] or '-'} (running: {d['into'] or '-'}; channels woken: {mode})")
    if d["do"] == "open":
        plan = f"open its ticket for channel {d['maker']} and make it Ready"
    elif d["do"] == "ready":
        plan = f"make {d['ticket']} Ready"
    else:
        plan = None
    print("nothing to do" if not plan else f"to do: {plan}" if write else f"would {plan} (run with --act)")
    print(f"why: {d['why']}", flush=True)   # before act(): an unattended log that ends in its error still says why
    done = act(d, rm) if write else None
    if done:
        print(f"{done}: {'opened and ' if d['do'] == 'open' else ''}made Ready for channel {d['maker']}")


def main():
    args = sys.argv[1:]
    if args[:1] == ["due"] and args[1:] in ([], ["--act"]):
        return due_command(bool(args[1:]))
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
