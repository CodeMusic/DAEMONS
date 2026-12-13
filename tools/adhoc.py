#!/usr/bin/env python3
"""T-843: an AD-HOC MEETING, called by someone signed in to EUDAIMONIA, about one thing (CEREMONIES, eudaimonia
docs/superpowers/specs/2026-12-13-ceremonies-design.md section 6; its plan, step 6.1).

    python3 tools/adhoc.py --topic "The harbour's lag" --ticket T-812 --invite Worlds,hub --question "Is it the pier?" --by Chris
    python3 tools/adhoc.py ... --write --voice --id 20261214-harbour-lag-x7   # EUDAIMONIA's door does this (E-101)

Decided (the user, 2026-12-13): called by a person, in the first build; it plays as a SyncUp does, with only the invited,
and the caller's question is the first hand. So it is a SyncUp's file, FRM/<cycle>/adhoc/<id>.json, with its topic,
its ticket, who called it and who was invited beside the seats:

- the seats are the invited lanes (a Field invites its four), the ticket's lane first;
- each says what it is working on, what it finished this past week and what blocks it, read from the tickets with no
  model (tools/syncup.py's words);
- the first hand is the caller's question, put to the ticket's lane (or the first seat), and answered by the house's
  model from that lane's report and the ticket; then the daemons' own hands (tools/syncup.py's `hands`).

Every word DRAFT; every line respelled (daymon) for the voice only. A person's live RAISE HAND works here as in a SyncUp.
"""
import argparse
import datetime
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import syncup as su  # noqa: E402
import tickets as tk  # noqa: E402

ID = re.compile(r"^[a-z0-9-]{1,40}$")
TOPIC_MOST, QUESTION_MOST = 120, 600
ANSWER = """You are the %(lane)s lane's member of a small team, in an ad-hoc meeting about "%(topic)s"%(about)s. %(by)s has asked
you, aloud: "%(question)s". Answer in one to three short spoken sentences, as yourself, from your report below and the
ticket alone; say plainly when they do not tell you, and never make up a fact. Reply with the words alone."""


def invited(names):
    """The lanes invited: a Field brings its four; in the order given, each once."""
    out = []
    for n in names:
        n = n.strip()
        if not n:
            continue
        f = next((f for f in su.FIELDS if f.lower() == n.lower()), None)
        for lane in su.FIELDS[f] if f else [n.lower()]:
            if lane not in [l for ls in su.FIELDS.values() for l in ls]:
                raise SystemExit(f"no Field or lane {n!r}: {', '.join(su.FIELDS)} or a lane")
            if lane not in out:
                out.append(lane)
    if not out:
        raise SystemExit("invite someone: a Field or a lane")
    return out


def ticket_of(issues, key):
    """(lane, title) of the ticket, or (None, '')."""
    for i in issues:
        k, title = su.title_of(i)
        if key and k == key:
            return su.lane_of(i), title
    return None, ""


def make(issues, topic, question, by, lanes, day, cy, ticket=None, think=None):
    """The meeting, as it is written."""
    t_lane, t_title = ticket_of(issues, ticket)
    lanes = ([t_lane] if t_lane in lanes else []) + [l for l in lanes if l != t_lane]
    w, d = su.week_day(day, cy)
    since = day - datetime.timedelta(days=7)
    start = datetime.datetime.combine(since, datetime.time(), datetime.timezone.utc)
    until = datetime.datetime.combine(day + datetime.timedelta(days=1), datetime.time(), datetime.timezone.utc)
    seats = []
    for lane in lanes:
        r = su.report(issues, lane, start, until)
        seats.append({"lane": lane, "daemon": None, "conductor": False, **r,
                      "lines": [{"speaker": lane, "text": t} for t in su.lines(r, lane)]})
    first = seats[0]
    hand = {"presenter": first["lane"], "by": by, "kind": "question", "about": ticket or "", "at": 0, "why": question,
            "rounds": [[{"speaker": by, "text": question}]], "parked": False, "caller": True}
    if think:
        said = " ".join(l["text"] for l in first["lines"])
        facts = f"Your report: {said}" + (f"\nThe ticket {ticket}: {t_title}" if ticket else "")
        text = think(ANSWER % {"lane": first["lane"], "topic": topic, "about": f", ticket {ticket}" if ticket else "",
                               "by": by, "question": question}, facts).strip()
        answer = re.sub(r"^[A-Za-z0-9 .'-]+:\s*", "", text.splitlines()[0] if text else "")
        if answer:
            hand["rounds"][0].append({"speaker": first["lane"], "text": answer})
    return {"draft": True, "field": "AD-HOC", "topic": topic, "ticket": ticket or "", "ticketTitle": t_title, "by": by,
            "invited": lanes, "question": question, "cycle": cy["name"], "long": cy["long"], "week": w, "day": d,
            "date": day.isoformat(), "since": since.isoformat(), "seats": seats, "hands": [hand] + su.hands(seats, issues)}


def voice(meet, out_dir, stem, issues):
    """Each seat and each daemon's hand as a SyncUp's (tools/syncup.py); the caller's answer in the answering daemon's
    voice, the question shown and never voiced."""
    su.voice(meet, out_dir, stem, issues)
    h = meet["hands"][0]
    got = su.recipes([h["presenter"]])
    said = [l for l in h["rounds"][0] if l["speaker"] == h["presenter"]]
    if said and h["presenter"] in got:
        for l in h["rounds"][0]:
            if l["speaker"] != h["presenter"]:
                l["start"] = l["end"] = -1                   # never under the recording: the queue and the label show it
        h["audio"], h["duration"] = su.record(said, {h["presenter"]: got[h["presenter"]][1]}, out_dir, f"{stem}-hand1",
                                              f"Ad-hoc meeting: {meet['topic']}")


def folder(cy):
    kind = "Horizon" if cy["name"].endswith("H") else "Forward"
    return su.ROOT / "FRM" / f"{cy['name']} {kind}" / "adhoc"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--topic", required=True)
    ap.add_argument("--question", required=True, help="the caller's question: the first hand")
    ap.add_argument("--invite", required=True, help="Fields and lanes, by commas: Worlds,hub")
    ap.add_argument("--ticket", help="the ticket it is about, e.g. T-812")
    ap.add_argument("--by", default="the caller", help="who called it, as they are named on the site")
    ap.add_argument("--id", help="its name: EUDAIMONIA gives one; else the day and the topic")
    ap.add_argument("--day", type=datetime.date.fromisoformat)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--voice", action="store_true", help="with --write: the voices")
    ap.add_argument("--offline", action="store_true", help="no model: the reports and the question alone")
    ap.add_argument("--export", type=Path, default=su.EXPORT, help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    topic, question = " ".join(a.topic.split())[:TOPIC_MOST], " ".join(a.question.split())[:QUESTION_MOST]
    by = " ".join(a.by.split())[:40] or "the caller"
    if a.ticket and not re.fullmatch(r"[TCEB]-\d{1,6}", a.ticket):
        raise SystemExit("--ticket is like T-812")
    day = a.day or datetime.date.today()
    cy = tk.frm_cycle_on(day)
    if cy is None:
        raise SystemExit(f"no cycle on {day}")
    name = a.id or f"{day:%Y%m%d}-" + (re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")[:24] or "meeting")
    if not ID.match(name):
        raise SystemExit("--id: lowercase letters, digits and dashes, 40 at most")
    issues = su.load_export(a.export)
    think = None
    if a.write and not a.offline:
        import demoaudio as da
        think = da.think
    meet = make(issues, topic, question, by, invited(a.invite.split(",")), day, cy, a.ticket, think)
    print(f"AD-HOC  {topic}  ({cy['name']} W{meet['week']}D{meet['day']}, called by {by})")
    for s in meet["seats"]:
        print(f"    {s['lane']:<11} " + " ".join(l["text"] for l in s["lines"]))
    for h in meet["hands"]:
        print(f"    hand: {h['by']} at {h['presenter']} ({h['kind']}): {h['why']}")
    if not a.write:
        return 0
    p = folder(cy) / f"{name}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    if a.voice:
        voice(meet, p.parent, name, issues)
    tmp = p.with_suffix(".json.new")
    tmp.write_text(json.dumps(meet, indent=1, ensure_ascii=False) + "\n")
    os.replace(tmp, p)
    print(f"  wrote {p.relative_to(su.ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
