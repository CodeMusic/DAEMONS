#!/usr/bin/env python3
"""reviews.py -- from Code Review to merged, by a script and no model (T-896; FRM/README.md, Code Review).

    python3 tools/reviews.py                      # every pull request in Code Review, and what it waits on (changes nothing)

tickets.py review asks reviewers() to choose, and prs_of() to find the pull requests. Each run of `metronome.py tidy --act`
calls turn(): a review put to a channel nobody can wake is handed to the next in turn; once every reviewer approves, the
Field's Conductor is asked to sign; what is ready goes to EUDAIMONIA's READY TO MERGE page; and while the user's AUTO MERGE
is on there (off unless they turn it on), what is ready, signed, unflagged and passing is merged.
"""
import http.client
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import org  # noqa: E402
import tickets as tk  # noqa: E402

BRANCH = re.compile(r"lane/([a-z0-9-]+)/([TCEB]-\d+[a-z]?)(-[A-Za-z0-9._-]+)?$")
SHA = re.compile(r"@([0-9a-f]{7,40})\b")
AWAY = (SystemExit, OSError, http.client.HTTPException, KeyError, TypeError, AttributeError, ValueError, subprocess.SubprocessError)
APPROVALS = 2   # fewer never merge by themselves
PASSED, RUNNING = ("SUCCESS", "NEUTRAL", "SKIPPED"), ("", "PENDING", "EXPECTED", "QUEUED", "IN_PROGRESS", "WAITING", "REQUESTED")
# A change to these needs the user: the daemons' own rules, and what checks them
RULES = (("", re.compile(r"(^|/)((CLAUDE|AGENTS)\.md|\.mcp\.json)$|(^|/)\.claude/|^\.github/")),
         ("DAEMONS", re.compile(r"^tools/(metronome|reviews|tickets|org|harness)\b[^/]*$|^tools/metronome_[^/]+$|^FRM/((README|COMPANY|DIALS)\.md|dials\.json)$")),
         ("eudaimonia", re.compile(r"^src/((merges|metronome|door|marks|company_log)|(harness|sandbox)[a-z_]*)\.ts$")))


def rules_touched(repo, files):
    return [f for f in files if any(r in ("", repo) and rx.search(f) for r, rx in RULES)]


# ---- whose turn ------------------------------------------------------------------------------------------------------
def wakeable(rm):
    """(the channels THE METRONOME may wake for a review or a sign-off as the user's settings stand, those of them off shift or away now)."""
    import metronome as m
    mode, unrun = m.settings(rm).get("lanes", "desk"), m.unrun()   # unrun refreshes the org
    can = {l for l in tk.lane_ids(rm) if l in org.FIELD_OF and l not in unrun and not m.stopped(l) and l not in m.ALONE and (mode == "every" or l in m.DESK)}
    return can, can & set(m.away_lanes(rm))


def may_sign(can):
    """Of the channels that may be woken, those that may sign: a harness other than Claude signs nothing (E-152)."""
    import metronome as m
    return can - set(m.harnessed())


def last_asked(rm, waiting):
    """{lane: when it was last asked for a review}; a lane not in it, not lately."""
    try:
        told = [(t["to"], t["asked"]) for t in tk.site(rm, tk.EUDAIMONIA, "/api/talk", timeout=10)["talk"]
                if t["choices"] == tk.REVIEW_CHOICES]
    except AWAY:
        told = []   # the order is then by the ticket's number
    out = {}
    for lane, at in told + [(q["to"], q["at"]) for _, _, q in waiting if q["choices"] == tk.REVIEW_CHOICES]:
        out[lane] = max(out.get(lane, ""), at)
    return out


def in_turn(can, away, asked, key):
    """Pure: the channels in the order their turn comes: whoever was asked longest ago; those away now last."""
    every, turn = sorted(can), int(re.sub(r"\D", "", key) or 0)
    return sorted(every, key=lambda l: (l in away, asked.get(l, ""), (every.index(l) - turn) % len(every)))


def signer(author, can, away, asked, key, conductors, field_of, said=()):
    """Pure: who signs a channel's change: a Conductor of its Field, in turn where it has several (E-149), or for its only
    Conductor's own change (or one nobody can wake) another Field's. None when no Conductor can. `conductors`: {Field: its
    Conductors' lanes}. `said`: those asked already who did not answer."""
    ok = [l for l in in_turn(can, away, asked, key) if l != author and l not in said and any(l in ls for ls in conductors.values())]
    home = conductors.get(field_of.get(author), ())
    return next((l for l in ok if l in home), ok[0] if ok else None)


def reviewers(rm, key, author, named, waiting):
    """Two channels to review a ticket: any named, then by turn; never the author, nor who will sign it while others can."""
    lanes, picked = tk.lane_ids(rm), []
    for t in named:
        lane = tk.lane_of_tag(t, lanes)
        if not lane:
            raise SystemExit(f"review --to {t}: a channel ({', '.join(sorted(lanes))})")
        if lane == author:
            raise SystemExit(f"review --to {t}: a channel does not review its own work")
        if lane not in picked:
            picked.append(lane)
    if len(picked) > 2:
        raise SystemExit("review: two reviewers, not more")
    if len(picked) == 2:
        return picked
    (can, away), asked = wakeable(rm), last_asked(rm, waiting)
    signs = signer(author, may_sign(can), away, asked, key, org.SIGNERS, org.FIELD_OF)
    order = [l for l in in_turn(can, away, asked, key) if l != author and l not in picked]
    return picked + sorted(order, key=lambda l: l == signs)[:2 - len(picked)]


# ---- GitHub ----------------------------------------------------------------------------------------------------------
def gh(*args):
    r = subprocess.run(["gh", *args], capture_output=True, text=True, timeout=60)
    if r.returncode:
        raise SystemExit(f"gh {' '.join(args[:3])}: {r.stderr.strip()[:200]}")
    return r.stdout


def checks_of(rollup):
    said = [str(c.get("conclusion") or c.get("state") or c.get("status") or "").upper() for c in rollup or []]
    if not said:
        return "none"
    if any(s not in PASSED + RUNNING + ("COMPLETED",) for s in said):
        return "failed"
    return "passed" if all(s in PASSED for s in said) else "running"


def open_prs(repos=None):
    """The channels' open pull requests, ours and never a fork's: each with its ticket, its head and how its checks stand."""
    import metronome as m
    out = []
    for repo, name in m.REPOS.items():
        if repos and repo not in repos:
            continue
        for p in json.loads(gh("pr", "list", "--repo", f"CodeMusic/{name}", "--state", "open", "--search", "head:lane/", "--limit", "100", "--json",
                               "number,title,url,headRefName,headRefOid,isCrossRepository,isDraft,mergeable,statusCheckRollup,changedFiles")):
            b = BRANCH.match(p["headRefName"])
            if b and not p["isCrossRepository"]:
                out.append({"repo": repo, "name": name, "number": p["number"], "subject": p["title"], "url": p["url"], "head": p["headRefOid"],
                            "lane": b[1], "ticket": b[2], "hand": bool(b[3] or p["isDraft"]), "files": p["changedFiles"],
                            "mergeable": p["mergeable"], "checks": checks_of(p["statusCheckRollup"])})
    return out


def files_of(pr):
    """Every path a pull request changes, a renamed file's old one too; None when GitHub does not list them all."""
    rows = [json.loads(x) for x in gh("api", "--paginate", f"repos/CodeMusic/{pr['name']}/pulls/{pr['number']}/files?per_page=100",
                                      "--jq", ".[] | {f: .filename, p: .previous_filename}").splitlines() if x.strip()]
    return [f for r in rows for f in (r["f"], r["p"]) if f] if len(rows) >= pr["files"] else None


def prs_of(commits, key):
    """The ticket's open pull requests whose head is one of these commits (repo@sha)."""
    import metronome as m
    short = {v: k for k, v in m.REPOS.items()}
    named = [(short.get(r, r), sha) for r, sha in (c.split("@") for c in commits)]
    return [p for p in open_prs({r for r, _ in named}) if p["ticket"] == key and any(r == p["repo"] and p["head"].startswith(s) for r, s in named)]


# ---- how a change stands ---------------------------------------------------------------------------------------------
def verdict(q):
    said = re.match(r"\W*(approve|changes needed|ready to merge|not yet)\b", (q["answer"] or {}).get("text", ""), re.I)
    return said[1].capitalize() if said else None


def asked_at(pr, words):
    return any(pr["head"].startswith(s) for s in SHA.findall(words))


def standing(prs, qs, flag=""):
    """Pure: (its state, what it still waits on, the reviews, the sign-off) of one ticket's open pull requests. States: reviewing,
    changes, signing, ready. `qs`: tk.questions(), which keeps only the newest round and the newest sign-off."""
    revs, sign = [q for q in qs if q["choices"] == tk.REVIEW_CHOICES], next((q for q in qs if q["choices"] == tk.SIGN_CHOICES), None)
    if not revs or not all(asked_at(p, revs[0]["words"]) for p in prs):
        return "reviewing", ["a review of what it is now"], revs, None
    if any(verdict(q) == "Changes needed" for q in revs) or (sign and verdict(sign) == "Not yet"):
        return "changes", ["its channel"], revs, sign
    open_ = [q["to"] for q in revs if verdict(q) != "Approve"]
    if open_:
        return "reviewing", open_, revs, None
    if not sign or not all(asked_at(p, sign["words"]) for p in prs):
        return "signing", [], revs, None
    return ("ready", [], revs, sign) if verdict(sign) == "Ready to merge" else ("signing", [sign["to"]], revs, sign)


def row_of(key, issue, prs, qs, files):
    """What EUDAIMONIA's page is given of one ticket. files: {url: its paths, or None}."""
    import refinement
    flag, rules = [x for x in (tk.cf(issue).get("Needs approval") or "").split("\n") if x], []
    for p in prs:
        touched = None if files.get(p["url"]) is None else rules_touched(p["repo"], files[p["url"]])
        if touched is None:
            rules.append(f"{p['name']} #{p['number']}: its files could not all be read")
        elif touched:
            rules.append(f"It changes the daemons' own rules: {', '.join(touched[:4])}{' and more' if len(touched) > 4 else ''}")
    state, waits, revs, sign = standing(prs, qs)
    return {"ticket": key, "title": refinement.strip_id(issue["subject"])[:200], "lane": prs[0]["lane"], "state": state, "waits": waits,
            "flag": flag, "rules": rules, "hand": any(p["hand"] for p in prs),
            "reviews": [{"lane": q["to"], "verdict": verdict(q)} for q in revs], "sign": sign and {"lane": sign["to"], "verdict": verdict(sign)},
            "prs": [{k: p[k] for k in ("name", "number", "subject", "url", "head", "checks", "mergeable")} for p in prs]}


def why_not(row, stopped=lambda lane: False):
    """Pure: what keeps AUTO MERGE from this one; [] when nothing does."""
    yes = {r["lane"] for r in row["reviews"] if r["verdict"] == "Approve" and r["lane"] not in (row["lane"], "user")}
    sign = row["sign"] or {}
    return [w for w, bad in (
        (f"it is {row['state']}", row["state"] != "ready"),
        ("it needs the user", bool(row["flag"] or row["rules"])),
        (f"fewer than {APPROVALS} other channels approved", len(yes) < APPROVALS),
        ("no Conductor signed it", sign.get("verdict") != "Ready to merge" or sign.get("lane") in (row["lane"], "user")),
        ("a branch made by hand, or a draft", row["hand"]),
        ("its checks have not all passed", any(p["checks"] != "passed" for p in row["prs"])),
        ("it does not merge cleanly", any(p["mergeable"] != "MERGEABLE" for p in row["prs"])),
        ("STOP is on for its channel", stopped(row["lane"]))) if bad]


# ---- a turn ----------------------------------------------------------------------------------------------------------
def review_note(to, commits, prs=(), instead=None, user=False):
    tags = [f"@lane-{l}" for l in to] + ([f"@{tk.USER_ACCOUNT}"] if user else [])
    return (f"**Requesting Feedback From: {' '.join(tags)}**\nCode review, please: {', '.join(commits)}.{f' In place of: {instead}.' if instead else ''} Read the "
            f"diff against this ticket, then answer Approve, or Changes needed with what to change."
            + "".join(f"\nPull request: {u}" for u in prs) + "\n\nChoices:\n" + "\n".join(f"- {c}" for c in tk.REVIEW_CHOICES))


def sign_note(to, prs, approved):
    return (f"**Requesting Feedback From: @lane-{to}**\nSign-off, please: {', '.join(p['repo'] + '@' + p['head'][:9] for p in prs)}. {' and '.join(approved)} approved it. "
            f"Read the ticket, the reviews and the diff, then answer Ready to merge, or Not yet with what is missing."
            + "".join(f"\nPull request: {p['url']}" for p in prs) + "\n\nChoices:\n" + "\n".join(f"- {c}" for c in tk.SIGN_CHOICES))


def stuck(q, key, can, wakes, tries, running):
    """Pure: is this question put to a channel nobody can wake, or one woken for it as often as it may be?"""
    if q["to"] == "user" or q["answer"] or q["to"] in running:
        return False
    return q["to"] not in can or sum(w["key"] == f"question:{key}:{q['to']}:{q['at']}" for w in wakes) >= tries


def say(author, key, note, act):
    if act:
        tk.update(tk.Redmine(author), key, {}, note)


def merge_on(rm):
    """Is the user's AUTO MERGE on, as the site says this minute? Never on from what was last said."""
    try:
        return tk.site(rm, tk.EUDAIMONIA, "/api/metronome", timeout=5).get("merge") == "auto"
    except AWAY:
        return False


def merge(rm, row):
    """Merge a ticket's pull requests at the heads that were judged, the engine's first. True once all are in."""
    for p in sorted(row["prs"], key=lambda p: p["name"] == "DAEMONS"):
        gh("pr", "merge", p["url"], "--merge", "--match-head-commit", p["head"])
        print(f"{row['ticket']}: merged {p['url']}")
    tk.update(rm, row["ticket"], {}, f"Merged by the script, AUTO MERGE being on: {', '.join(p['url'] for p in row['prs'])}. Approved by "
              f"{', '.join(r['lane'] for r in row['reviews'])}; signed by {row['sign']['lane']}.")


def gather(rm):
    """(every ticket in Code Review with an open pull request, as rows; {ticket: (issue, prs, questions)}; what waits anywhere)."""
    lanes = tk.lane_ids(rm)
    by_user, by_ticket, rows, held = {u: l for l, u in lanes.items()}, {}, [], {}
    for p in open_prs():
        by_ticket.setdefault(p["ticket"], []).append(p)
    for key, prs in sorted(by_ticket.items()):
        _, issue = tk.find(rm, key)
        if issue["status"]["name"] != "Code Review":
            continue
        qs = tk.questions(issue, by_user, lanes)
        rows.append(row_of(key, issue, prs, qs, {p["url"]: files_of(p) for p in prs}))
        held[key] = (issue, prs, qs)
    return rows, held, tk.waiting_questions(rm)


def link(rm, held, act):
    """Each ticket in review carries its pull requests' links, those asked for before the field was there as well."""
    for key, (issue, prs, _) in held.items():
        had = [x for x in (tk.cf(issue).get("Pull request") or "").split("\n") if x]
        new = [p["url"] for p in prs if p["url"] not in had]
        if not new:
            continue
        field = tk.find(rm, key)[0]["fields"].get("Pull request")
        if not field:
            return   # PRAXIS's replica is older than T-896
        print(f"{key}: linked to {', '.join(new)}")
        if act:
            tk.update(rm, key, {"custom_fields": [{"id": field, "value": "\n".join(had + new)}]}, "")


def turn(act, state, running=()):
    """One run's work (metronome.py tidy). `state`: THE METRONOME's, for its wakes."""
    import metronome as m
    rm = tk.Redmine("ops")
    (can, away), (rows, held, waiting) = wakeable(rm), gather(rm)
    link(rm, held, act)
    asked = last_asked(rm, waiting)
    moved = set()
    for key, issue, q in waiting:
        if q["choices"] != tk.REVIEW_CHOICES or not q["from"] or not stuck(q, key, can, state["wakes"], m.TRIES, running):
            continue
        lanes = tk.lane_ids(rm)
        tried = {x for j in issue.get("journals", []) for a in [tk.asks(j.get("notes"), lanes)] if a and a["choices"] == tk.REVIEW_CHOICES for x in a["to"]}
        signs = signer(q["from"], may_sign(can), away, asked, key, org.SIGNERS, org.FIELD_OF)
        to = next((l for l in sorted(in_turn(can, away, asked, key), key=lambda l: l == signs) if l != q["from"] and l not in tried), None)
        commits = re.findall(r"[\w.-]+@[0-9a-f]{7,40}\b", q["words"])
        if not to or not commits:
            print(f"{key}: its review waits on channel {q['to']}, which can't be woken, and there is nobody to hand it to")
            continue
        print(f"{key}: its review goes from channel {q['to']}, which can't be woken, to {to}")
        say(q["from"], key, review_note([to], commits, re.findall(r"^Pull request: (\S+)$", q["words"], re.M), instead=q["to"]), act)
        asked[to] = "9999"   # the next of this run goes to another
        moved.add(key)
        for row in rows:
            if row["ticket"] == key:
                row["waits"] = [to if w == q["to"] else w for w in row["waits"]]
    for row in rows:
        if row["state"] != "signing" or row["ticket"] in moved:
            continue
        if any(p["mergeable"] == "CONFLICTING" for p in row["prs"]):   # THE METRONOME wakes its channel for it
            row["waits"] = [row["lane"]]
            continue
        issue, prs, qs = held[row["ticket"]]
        old = next((q for q in qs if q["choices"] == tk.SIGN_CHOICES), None)
        if row["waits"] and not stuck(old, row["ticket"], may_sign(can), state["wakes"], m.TRIES, running):
            continue
        to = signer(row["lane"], may_sign(can), away, {}, row["ticket"], org.SIGNERS, org.FIELD_OF, [old["to"]] if row["waits"] else ())
        if not to:
            row.update(state="ready", waits=[], rules=row["rules"] + ["No Conductor can be woken to sign it"])
            continue
        print(f"{row['ticket']}: every reviewer approved, so channel {to} is asked to sign")
        say(row["lane"], row["ticket"], sign_note(to, prs, [r["lane"] for r in row["reviews"]]), act)
        row.update(waits=[to], sign={"lane": to, "verdict": None})
    on, left = merge_on(rm), []
    for row in rows:
        no = why_not(row, lambda l: m.stopped(l))
        if on and not no and not m.stopped():
            print(f"{row['ticket']}: ready, and AUTO MERGE is on")
            if act:
                try:
                    merge(rm, row)
                    continue
                except AWAY as e:
                    print(f"{row['ticket']}: not merged: {e}", file=sys.stderr)
        left.append({**row, "auto": no})
    if act:
        tk.site(rm, tk.EUDAIMONIA, "/api/ready", {"rows": left}, timeout=15)
    return left


if __name__ == "__main__":
    import metronome
    for r in turn(False, metronome.load_state(__import__("time").time())):
        print(f"{r['ticket']:<7} {r['state']:<10} {r['title'][:60]}  " + "; ".join(
            (["waits on " + ", ".join(r["waits"])] if r["waits"] else []) + [f"NEEDS THE USER: {f}" for f in r["flag"] + r["rules"]]
            + [f"{p['name']} #{p['number']} checks {p['checks']}, {p['mergeable'].lower()}" for p in r["prs"]]))
