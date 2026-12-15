#!/usr/bin/env python3
"""consults.py -- CONSULTS, a lane asking the lane that has worked here before (T-844, T-845, T-846).

The design is docs/superpowers/specs/2026-12-13-lane-consults-design.md (PR 61; its four calls the user's, 2026-12-13);
the plan docs/superpowers/plans/2026-12-13-lane-consults.md. This file holds what can be decided without Redmine,
git or a network: the scoring `whoknows` uses, what `recall` hands a consulted lane, and the shape of a consult's notes.
tools/tickets.py does the reading and writing. No model is called, here or there (FRM/README.md: "Everything the
metronome decides, a script decides").

A consult is a T-653 question with a second line, `Consult: <topic>`, so `mine`, `asked`, the metronome and AGENTS
TALKING find it as they find any question. Up to three rounds, then it settles (or goes to the user with `ask`).
Every word here is DRAFT.
"""
import datetime
import re

# the spec's weights (section 3) and threshold, DRAFT
FILE, FOLDER, WHERE, WORD, WORDS_MAX = 3, 1, 2, 1, 5
THRESHOLD, DAYS, ROUNDS, OPEN_MAX = 6, 90, 3, 2
STOP = set("""about above after again against also because been before being below between both cannot could does
doing done down during each either even every first from further have having here into itself just last made make
many more most much must need needs never next none only other ought over same should since some still such than that
their them then there these they this those through under until upon very want was were what when where which while
whom will with within without would your yours ticket tickets lane lanes user the and for not but are has its it's
now new one two three way ways work works thing things branch claude daemons docs specs plans superpowers project
thread empty step lines waits closed design draft main pull request merge merged list item items""".split())
# the repo a Commits entry names -> one name for it (CLAUDE.md's links and the repos' own names)
REPO = {"daemons": "DAEMONS", "engine": "engine", "pokered-daemons": "engine", "enginegba": "engineGba",
        "pokefirered-daemons": "engineGba", "engineai": "engineAi", "companion": "companion",
        "daemons-companion": "companion", "eudaimonia": "eudaimonia", "daemons-eudaimonia": "eudaimonia",
        "playground": "eudaimonia", "embodied": "embodied", "daemons-embodied": "embodied", "tiiny": "tiiny",
        "the-tiiny-daemons": "tiiny", "praxis": "praxis", "daemons-praxis": "praxis"}
COMMIT = re.compile(r"([\w.-]+)@([0-9a-f]{7,40})\b")
PRIVATE = re.compile(r"(^|/)docs/private(/|$)")


def repo_name(word):
    return REPO.get(word.lower(), word)


def cf(issue):
    return {f["name"]: f.get("value") for f in issue.get("custom_fields", [])}


def key_of(issue):
    return cf(issue).get("Ticket") or f"#{issue.get('id')}"


def lane_of(issue):
    """The lane a ticket is assigned to, from its "Lane x" account, or None."""
    name = (issue.get("assigned_to") or {}).get("name", "")
    return name[5:] if name.startswith("Lane ") else None


def commits_of(issue):
    """[(repo, sha)] of its Commits field, in order, once each."""
    return list(dict.fromkeys((repo_name(r), s) for r, s in COMMIT.findall(cf(issue).get("Commits") or "")))


def paths_of(issue, files_of_commit):
    """Every file its commits touched, as "repo/path"; nothing from docs/private/, and a commit that cannot be found
    gives nothing (files_of_commit returns an empty set and never raises)."""
    out = set()
    for repo, sha in commits_of(issue):
        out |= {f"{repo}/{p}" for p in files_of_commit(repo, sha) if not PRIVATE.search(p)}
    return out


def words_of(issue, extra=""):
    """Title, description and State as a set of lower-case words over three letters, the common ones dropped."""
    text = " ".join([re.sub(r"^\s*[TCEB]-\d+[a-z]?\s*", "", issue.get("subject") or ""),
                     issue.get("description") or "", cf(issue).get("State") or "", extra])
    return {w for w in re.findall(r"[a-z][a-z0-9_-]{3,}", text.lower()) if w not in STOP}


def folder(path):
    return path.rsplit("/", 1)[0] if "/" in path else ""


def place(where):
    """A Where field as one comparable place: its first path or words, lower-cased, without a trailing file name."""
    w = (where or "").strip().lower().split()
    if not w:
        return ""
    first = w[0].strip("`.,;")
    return folder(first) if "." in first.rsplit("/", 1)[-1] else first.rstrip("/")


def profile(issue, files_of_commit, files=None, about=""):
    """What a ticket is scored by: its files (handed in, or its commits'), its Where, its words."""
    return {"paths": set(files) if files is not None else paths_of(issue, files_of_commit),
            "where": place(cf(issue).get("Where")), "words": words_of(issue, about)}


def score(mine, theirs):
    """(the score, and why), by the spec's weights: a shared file 3, a shared folder 1 once each, the same Where 2,
    each shared word 1 up to five."""
    why, n = [], 0
    files = sorted(mine["paths"] & theirs["paths"])
    n += FILE * len(files)
    why += [f"file {f}" for f in files[:5]]
    folders = sorted({folder(p) for p in mine["paths"]} & {folder(p) for p in theirs["paths"]} - {""})
    n += FOLDER * len(folders)
    why += [f"folder {f}/" for f in folders if not any(folder(x) == f for x in files)][:3]
    if mine["where"] and mine["where"] == theirs["where"]:
        n += WHERE
        why.append(f"where {mine['where']}")
    words = sorted(mine["words"] & theirs["words"])
    if words:
        n += WORD * min(WORDS_MAX, len(words))
        why.append("words " + ", ".join(words[:WORDS_MAX]))
    return n, why


def day(iso):
    return datetime.date.fromisoformat((iso or "1970-01-01")[:10])


def ranked(ticket, closed, files_of_commit, mine=None, files=None, about="", days=DAYS, today=None, lanes=None, me=None):
    """Every closed ticket of another lane, closed in the last `days`, that shares anything with `ticket`, best first."""
    today = today or datetime.date.today()
    mine = mine or profile(ticket, files_of_commit, files, about)
    out = []
    for i in closed:
        lane = lane_of(i)
        if not lane or lane == me or (lanes and lane not in lanes) or i.get("id") == ticket.get("id"):
            continue
        if (today - day(i.get("closed_on"))).days > days:
            continue
        n, why = score(mine, profile(i, files_of_commit))
        if n:
            out.append({"id": key_of(i), "lane": lane, "score": n, "why": why, "closed": (i.get("closed_on") or "")[:10],
                        "issue": i})
    out.sort(key=lambda t: (t["score"], t["closed"]), reverse=True)   # the most recent close breaks a tie
    return out


def who_knows(ticket, closed, me, files_of_commit, files=None, about="", days=DAYS, today=None):
    """The top three other lanes that worked here: [{"lane", "score", "tickets": [{"id", "score", "why"}...]}], a lane
    scored by its best ticket, ties by its most recent close."""
    lanes = {}
    for t in ranked(ticket, closed, files_of_commit, files=files, about=about, days=days, today=today, me=me):
        lanes.setdefault(t["lane"], []).append(t)
    out = [{"lane": l, "score": ts[0]["score"], "closed": max(t["closed"] for t in ts),
            "tickets": [{k: t[k] for k in ("id", "score", "why", "closed")} for t in ts[:3]]} for l, ts in lanes.items()]
    out.sort(key=lambda x: (x["score"], x["closed"]), reverse=True)
    return out[:3]


def suggested(found, threshold=THRESHOLD):
    """The lane to consult, or None: the top lane when it scores at least the threshold."""
    return found[0]["lane"] if found and found[0]["score"] >= threshold else None


# ---- recall (T-845): a consulted lane's own similar past work ----
def lane_notes(issue, lane, n=3):
    """The lane's own last `n` notes on a ticket, oldest first."""
    mine = [j for j in issue.get("journals", []) if (j.get("notes") or "").strip()
            and (j.get("user") or {}).get("name") == f"Lane {lane}"]
    return [{"at": j["created_on"][:10], "text": j["notes"].strip()} for j in mine[-n:]]


def recall(ticket, closed, lane, files_of_commit, subject_of_commit, pr_of_commit, mind=None, full=None, today=None):
    """The lane's five best closed tickets like `ticket` (who_knows's scoring), each with its commits, the PR each
    merged in, its files and the lane's last three notes on it; then the lane's `mind` holdings (E-12).
    `full(issue)` gives a ticket with its journals when `closed` came without them."""
    hits = [t for t in ranked(ticket, [i for i in closed if lane_of(i) == lane], files_of_commit,
                              days=36500, today=today) if t["lane"] == lane][:5]
    out = []
    for t in hits:
        i = full(t["issue"]) if full else t["issue"]
        commits = []
        for repo, sha in commits_of(i):
            try:
                pr = pr_of_commit(repo, sha)
            except Exception:   # a lookup that fails stops nothing
                pr = None
            commits.append({"commit": f"{repo}@{sha}", "subject": subject_of_commit(repo, sha) or "", "pr": pr})
        out.append({"id": t["id"], "title": re.sub(r"^\s*[TCEB]-\d+[a-z]?\s*", "", i.get("subject") or ""),
                    "state": "" if (cf(i).get("State") or "").strip() in ("", "(empty)")
                    else cf(i)["State"].strip().split("\n")[0], "closed": t["closed"],
                    "score": t["score"], "why": t["why"], "commits": commits,
                    "files": sorted(paths_of(i, files_of_commit)), "notes": lane_notes(i, lane)})
    return {"lane": lane, "for": key_of(ticket), "tickets": out, "mind": list(mind or [])}


def render_recall(r):
    lines = [f"Lane {r['lane']}'s own past work most like {r['for']} (matched by files, Where and words; no model):"]
    if not r["tickets"]:
        lines.append("  Nothing of yours matches. If you have not worked on this, say so: \"I have not worked on this.\"")
    for t in r["tickets"]:
        lines.append(f"\n{t['id']}  {t['title']}  (closed {t['closed']}; {'; '.join(t['why'][:3])})")
        if t["state"]:
            lines.append(f"  State: {t['state'][:200]}")
        for c in t["commits"]:
            lines.append(f"  {c['commit']}  {c['subject'][:90]}" + (f"  (PR {c['pr']})" if c["pr"] else ""))
        for f in t["files"][:12]:
            lines.append(f"    {f}")
        if len(t["files"]) > 12:
            lines.append(f"    ... and {len(t['files']) - 12} more")
        for n in t["notes"]:
            lines.append(f"  your note, {n['at']}: {n['text'][:300]}")
    if r["mind"]:
        lines.append("\nWhat you have in mind now (E-12):")
        lines += [f"  [{h.get('about', '')[:24]}] {h.get('words', '')}" for h in r["mind"]]
    shown = [c["commit"] for t in r["tickets"] for c in t["commits"]]
    if shown:
        repo, sha = shown[0].split("@")
        lines.append(f"\nRead the diffs that bear on the questions: git -C <repo> show <sha> (e.g. {repo} {sha}).")
    lines.append("Answer in the Consulted shape: (lane L, from <tickets and commits>), numbered answers, each naming what "
                 "it rests on, then Sure:/Likely:/Guess: and Back to you:.")
    return "\n".join(lines)


# ---- the notes (T-846) ----
CONSULT = re.compile(r"^\s*consult:\s*(?P<topic>.+?)\s*(?:\(round (?P<round>\d) of \d\))?\s*$", re.I)
SETTLED = re.compile(r"^\s*(?:\*\*)?settled(?:\*\*)?\s*\(consult with ([\w-]+)\)\s*:?\s*(?:\*\*)?\s*(.*)", re.I | re.S)
CONSULTED = re.compile(r"^\s*(?:\*\*)?consulted(?:\*\*)?\s*\(lane\s+([\w-]+)\s*,\s*from\s+([^)]+)\)", re.I)
NOT_HERE = re.compile(r"i have not worked on this", re.I)


def consult_of(words):
    """{"topic", "round"} when a question's words open with a Consult: line, else None."""
    first = (words or "").strip().split("\n", 1)[0]
    m = CONSULT.match(first)
    return {"topic": m.group("topic"), "round": int(m.group("round") or 1)} if m else None


def note(to, topic, rnd, questions, think, where="", why=""):
    """A consult's note: round 1 carries the asker's context, a follow-up only its questions and its guess."""
    out = [f"**Requesting Feedback From: @lane-{to}**", f"Consult: {topic}" + (f"  (round {rnd} of {ROUNDS})" if rnd > 1 else ""), ""]
    if rnd == 1:
        out += [f"Where I am: {where}", f"Why you: {why}"]
    out.append("My questions:")
    out += [f"{k}. {q}" for k, q in enumerate(questions, 1)]
    out.append(f"What I think now: {think}")
    return "\n".join(out)


def settle_note(to, words):
    return f"**Settled (consult with {to}):** {words}"


def reply_ok(text):
    """A consulted lane's reply names what it rests on, `(lane L, from ...)`, or says it has not worked on this."""
    return bool(CONSULTED.search(text or "") or NOT_HERE.search(text or ""))


def threads(questions, notes, lanes_by_user):
    """The consults on one ticket, from tickets.questions() and the ticket's notes: [{"asker", "to", "topic", "rounds",
    "waiting", "settled"}], one for each asker, lane and topic. Settled ends one; a later Consult: line on the same
    topic opens a new one."""
    out = {}
    for q in questions:
        c = consult_of(q["words"])
        if not c or not q["from"] or q["to"] == "user":
            continue
        k = (q["from"], q["to"], c["topic"].lower())
        t = out.get(k)
        if not t or t["settled"]:
            t = out[k] = {"asker": q["from"], "to": q["to"], "topic": c["topic"], "rounds": 0, "waiting": False,
                          "settled": None, "at": q["at"]}
        t["rounds"] += 1
        t["waiting"] = not q["answer"]
        t["at"] = q["at"]
    for j in notes:
        m = SETTLED.match(j.get("notes") or "")
        asker = lanes_by_user.get((j.get("user") or {}).get("id"))
        if not m or not asker:
            continue
        for t in out.values():
            if t["asker"] == asker and t["to"] == m.group(1).lower() and not t["settled"] and j["created_on"] >= t["at"]:
                t["settled"], t["waiting"] = m.group(2).strip(), False
    return list(out.values())


def refuse(threads_now, asker, to, topic=None, settle=False):
    """Why `consult` may not write this turn, or None (the spec's guards: no third open consult on a ticket, no second
    open to the same lane, three rounds and no more, the next round only once the last was answered)."""
    open_ = [t for t in threads_now if t["asker"] == asker and not t["settled"]]
    theirs = [t for t in open_ if t["to"] == to]
    if settle:
        return None if theirs else f"no open consult with lane {to} to settle"
    if theirs:
        t = theirs[-1]
        if topic and topic.lower() != t["topic"].lower():
            return f"a consult with lane {to} is already open ({t['topic']}): one at a time to a lane"
        if t["waiting"]:
            return f"lane {to} has not answered round {t['rounds']} yet: it is parked until it does"
        if t["rounds"] >= ROUNDS:
            return (f"three rounds with lane {to} are done: settle it (--settle \"...\"), or put it to the user with "
                    f"tickets.py ask")
        return None
    if not topic:
        return f"no open consult with lane {to}: start one with --topic"
    if len(open_) >= OPEN_MAX:
        return f"{len(open_)} consults are open on this ticket already: settle one first"
    return None
