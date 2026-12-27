#!/usr/bin/env python3
"""waysteps.py -- WAYSTEPS and links (T-897; FRM/README.md): what counts, and what tools/tickets.py writes for them.

A Waystep is a ticket inside a Challenge (its "Waystep of" field), one level deep. A Duplicate names the ticket it repeats
("Duplicate of"), and a QA ticket the ones it tests together ("Tests"). PRAXIS's door holds the rules; this only asks it.
The commands are tickets.py's: new --step-of, waystep, link, unlink, qa.
"""
import tickets as tk

CARDS = ("1", "2", "3", "5", "8", "13", "21")   # EUDAIMONIA's src/redmine.ts ESTIMATES
OF, TWIN, TESTS = "Waystep of", "Duplicate of", "Tests"
LINKS = ("relates", "blocks", "follows", "tests")


# ---- counting ------------------------------------------------------------------------------------------------------
def nearest(sizes):
    """The card nearest the average of these; between two, the higher."""
    mean = sum(sizes) / len(sizes)
    return min(reversed(CARDS), key=lambda c: abs(int(c) - mean))


def set_aside(status):
    return status in tk.CLOSED and status not in tk.DONE


def counted(all_):
    """{ticket: (does it count, its size)} from (id, status, its Challenge, its estimate) rows, so the same work is never
    counted twice: a Challenge counts, or its Waysteps do once one of them has an estimate, and one without takes the card
    nearest the others' average. EUDAIMONIA's src/waysteps.ts counted() is the same."""
    out, under = {k: (True, e or None) for k, _, _, e in all_}, {}
    for k, status, of, e in all_:
        if of in out and not set_aside(status):
            under.setdefault(of, []).append((k, e))
    for of, steps in under.items():
        sized = [int(e) for _, e in steps if e in CARDS]
        if not sized:
            out.update({k: (False, None) for k, _ in steps})
            continue
        out[of] = (False, out[of][1])
        out.update({k: (True, nearest(sized)) for k, e in steps if e not in CARDS})
    return out


def row(issue):
    c = tk.cf(issue)
    return c.get("Ticket"), issue["status"]["name"], c.get(OF) or None, c.get("Estimate") or None


def open_steps(issues):
    """{Challenge: its Waysteps still open}, from issues"""
    out = {}
    for i in issues:
        key, status, of, _ = row(i)
        if of and status not in tk.CLOSED:
            out.setdefault(of, []).append(key)
    return out


def blocked(issues, relations):
    """{ticket: the open tickets that block it}, from the open issues and their relations (T-924). A Challenge's Waysteps
    wait with it, though never for one another on its account."""
    at, of, own, out = {i["id"]: row(i)[0] for i in issues}, {row(i)[0]: row(i)[2] for i in issues}, {}, {}
    for r in relations:
        a, b = at.get(r["issue_id"]), at.get(r["issue_to_id"])
        if r["relation_type"] == "blocks" and a and b:
            own.setdefault(b, set()).add(a)
    for key, whole in of.items():
        waits = own.get(key, set()) | {b for b in own.get(whole, ()) if of[b] != whole}
        if waits:
            out[key] = sorted(waits)
    return out


def relations(rm, issues):
    """Every relation of these; PRAXIS gives them one ticket at a time"""
    return [r for i in issues for r in rm.call("GET", f"/issues/{i['id']}.json?include=relations")["issue"].get("relations") or []]


def ended(rm, refinement):
    """The closed Waysteps PRAXIS has"""
    field = rm.project("daemons")["fields"].get(OF)
    return refinement.all_issues(rm, f"status_id=closed&cf_{field}=*") if field else []


# ---- tickets.py's commands -----------------------------------------------------------------------------------------
def names(v):
    return [x for x in (v or "").replace(",", " ").split() if x]


def field(p, name):
    if name not in p["fields"]:
        raise SystemExit(f"PRAXIS's tickets have no {name} field yet: its replica needs EUDAIMONIA's T-897 version")
    return p["fields"][name]


def starts_with(rm, of, p, lane):
    """(what a new Waystep of `of` starts with, its Challenge's lane's account): its cycle, Quest, Goal and Revolution, and its
    backlog, or Ready when the Challenge is being worked on. Hermes's own waits in Backlog (T-719)."""
    q, c = tk.find(rm, of)
    said, status = tk.cf(c), c["status"]["name"]
    if status in tk.CLOSED:
        raise SystemExit(f"{of} is {status}: open it again first")
    field(p, OF)
    cycle = (c.get("fixed_version") or {}).get("name")
    backlog = status in ("Backlog", "Latent Backlog", "Revolution Backlog", "Cycle Backlog")
    change = {"status": "Backlog" if lane == "hermes" else status if backlog else "Ready for Development" if cycle else "Backlog",
              "fields": {OF: of, **{n: said[n] for n in ("Quest", "Goal", "Revolution") if said.get(n) and n in p["fields"]}}}
    vid = cycle and rm.versions(p["identifier"]).get(cycle)
    if vid:
        change["version"] = vid
    return change, (c.get("assigned_to") or {}).get("id")


def waystep(rm, key, of):
    """A ticket moved inside a Challenge, or (of = "") out of it."""
    p, i = tk.find(rm, key)
    f, was = field(p, OF), tk.cf(i).get(OF) or ""
    if was == of:
        print(f"{key}: " + (f"a Waystep of {of} already" if of else "no Waystep"))
        return
    tk.update(rm, key, {"custom_fields": [{"id": f, "value": of}]}, f"Now a Waystep of {of}." if of else f"No longer a Waystep of {was}.")
    print(f"{key}: " + (f"a Waystep of {of}" if of else f"no longer a Waystep of {was}"))


def link(rm, key, others, as_, off=False):
    p, i = tk.find(rm, key)
    if key in others:
        raise SystemExit(f"{key} is not linked to itself")
    if as_ == "tests":
        was = names(tk.cf(i).get(TESTS))
        now = [x for x in was if x not in others] if off else list(dict.fromkeys(was + others))
        if now != was:
            tk.update(rm, key, {"custom_fields": [{"id": field(p, TESTS), "value": " ".join(now)}]},
                      ("No longer tests " if off else "Tests ") + ", ".join(others) + ".")
        print(f"{key}: tests {', '.join(now) or 'nothing'}")
        return
    for other in others:
        j = tk.find(rm, other)[1]
        if off:
            rm.call("POST", f"/issues/{i['id']}/unrelate.json", {"relation": {"issue_to_id": j["id"]}})
        else:
            a, b, kind = (j, i, "precedes") if as_ == "follows" else (i, j, as_)
            rm.call("POST", f"/issues/{a['id']}/relations.json", {"relation": {"issue_to_id": b["id"], "relation_type": kind}})
        print(f"{key}: " + (f"no longer linked to {other}" if off else {"relates": "related to", "blocks": "blocks", "follows": "comes after"}[as_] + f" {other}"))


def qa(rm, key, do, failed=(), reason=""):
    """A QA ticket's set updated together. start: its Done ones are in testing. passed: all are Tested. failed: those named are
    opened again with why, and the rest are Tested. Everything is checked before anything is changed. EUDAIMONIA's
    src/marks.ts qa() is the same."""
    p, i = tk.find(rm, key)
    set_ = names(tk.cf(i).get(TESTS))
    if not set_:
        raise SystemExit(f"{key} tests no tickets yet: tickets.py link {key} --to T-n ... --as tests")
    if do == "failed" and (not reason or not failed or set(failed) - set(set_)):
        raise SystemExit(f"qa --failed: tickets of {key}'s set ({', '.join(set_)}), and --reason")
    all_ = [(t, *tk.find(rm, t)) for t in set_]
    all_ = [x for x in all_ if not set_aside(x[2]["status"]["name"])]
    waits = [t for t, _, x in all_ if x["status"]["name"] not in tk.DONE]
    if waits and do != "start":
        raise SystemExit(f"not finished yet, so not tested: {', '.join(waits)}")
    none, progress, tested = (tk.TESTING[k] for k in ("none", "progress", "tested"))
    cy = tk.frm_cycle_on()
    for t, q, x in all_:
        said = tk.cf(x).get("Testing") or ""
        if t in waits:
            continue
        if t in failed and do == "failed":
            change = {"status_id": rm.statuses()["Re-Open"]}
            vid = cy and rm.versions(q["identifier"]).get(cy["name"])
            if vid:
                change["fixed_version_id"] = vid
            tk.update(rm, t, change, f"Re-Open: failed its testing in {key}: {reason}")
            print(f"{t}: Re-Open")
            continue
        value = progress if do == "start" else tested
        if said in (value, none) or (do == "start" and said == tested):
            continue
        tk.update(rm, t, {"custom_fields": [{"id": q["fields"]["Testing"], "value": value}]},
                  f"Testing: {'in progress' if do == 'start' else tested}, with others in {key}.")
        print(f"{t}: {value}")
    on = [t for t, _, _ in all_ if t not in waits]
    words = {"start": f"Testing began: {', '.join(on) or 'none is Done yet'}" + (f". Not finished yet: {', '.join(waits)}" if waits else ""),
             "passed": f"All passed: {', '.join(on)}",
             "failed": f"Failed: {', '.join(failed)}: {reason.rstrip('.')}. The rest passed"}[do] + "."
    tk.update(rm, key, {}, words)
    print(f"{key}: {words}")


def ties(rm, key, issue):
    """The lines `show` prints about what a ticket is tied to"""
    c, out = tk.cf(issue), []
    for name in (OF, TWIN, TESTS):
        if c.get(name):
            out.append(f"  {name}: {c[name]}")
    f = {n: i for n, i in rm.project(tk.PROJECT_OF[key[0]])["fields"].items() if n in (OF, TWIN)}
    for name, said in ((OF, "Waystep"), (TWIN, "Duplicate")):
        for x in rm.call("GET", f"/issues.json?status_id=*&cf_{f[name]}={key}&limit=100")["issues"] if name in f else []:
            k, status, _, e = row(x)
            if tk.cf(x).get(name) == key:
                out.append(f"  {said}: {x['subject'][:100]}  ({status}{', ' + e if e else ''})")
    for r in issue.get("relations") or []:
        mine = r["issue_id"] == issue["id"]
        other = rm.call("GET", f"/issues/{r['issue_to_id'] if mine else r['issue_id']}.json")["issue"]
        words = {"relates": ("Related to",) * 2, "blocks": ("Blocks", "Blocked by"), "precedes": ("Comes before", "Comes after")}.get(r["relation_type"], (r["relation_type"],) * 2)
        out.append(f"  {words[0 if mine else 1]}: {other['subject'][:100]}  ({other['status']['name']})")
    return out
