#!/usr/bin/env python3
"""python3 tools/test_metronome.py -- THE METRONOME's decisions, on fixtures: no Redmine, no GitHub (T-765)."""
import contextlib
import io
import json
import os
import re
import sys
import tempfile
import time
import types
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import metronome as m  # noqa: E402
import reviews  # noqa: E402
import testhome  # noqa: E402
import tickets as tk  # noqa: E402

HOME = None   # this file's own home, while its tests run (setUpModule)


def setUpModule():
    """A clean home of its own (testhome, T-910), the org as first named (T-911) and a reviews.turn that writes nothing,
    for this file's tests only: another file may have left its locks in a home, and test_reviews needs the real turn."""
    global HOME
    HOME = testhome.isolate()
    testhome.environ(DAEMONS_ORG="first")   # never the site's
    turn = mock.patch.object(reviews, "turn", lambda *a: [])   # tidy calls it, and it writes to PRAXIS: tools/test_reviews.py has its tests
    turn.start()
    unittest.addModuleCleanup(turn.stop)


NOW = time.time()
LANES = ["app", "art", "audio", "docs", "game", "hub", "ops"]
BY_USER = {n: l for n, l in enumerate(LANES, 1)}
USER = 99


def issue(key, lane="ops", status="Ready for Development", cycle="R1C2F", n=1, desc="", where="", journals=(), prio="Normal"):
    return {"id": n, "subject": f"{key} A thing to do: now", "status": {"name": status}, "description": desc,
            "priority": {"name": prio}, "author": {"name": "admin"}, "assigned_to": {"name": f"Lane {lane}"}, "fixed_version": {"name": cycle},
            "custom_fields": [{"name": "Ticket", "value": key}, {"name": "Where", "value": where}],
            "journals": list(journals)}


def note(lane, text, at):
    uid = USER if lane == "user" else LANES.index(lane) + 1
    return {"user": {"id": uid, "name": lane}, "created_on": f"2026-12-07T{at}:00Z", "notes": text}


def state(*wakes, since=0):
    return {"since": since, "wakes": list(wakes), "handled": [], "gave_up": []}


def cands(issues, waiting=(), st=None):
    return m.candidates(issues, {i["id"]: i for i in issues}, waiting, BY_USER, "R1C2F", st or state())


def woke(lane, key, ticket="T-1", kind="ready", at=NOW):
    return {"at": at, "lane": lane, "ticket": ticket, "kind": kind, "key": key}


def decide(cs, locks=None, busy=(), stop=False, stop_lanes=(), settings=None, prs=None, st=None, usage=None, away=None, closed=None, cap=None, a_day=m.A_DAY, **own):
    return m.decide(cs, LANES, locks or {}, set(busy), stop, set(stop_lanes), settings or {}, prs or {}, st or state(),
                    {"week": 10} if usage is None else usage, NOW, away, closed, cap, a_day, **own)


def ready(lane, n=1, where=""):
    return m.candidate("ready", lane, issue(f"T-{n}", lane, n=n, where=where), f"ready:T-{n}:R1C2F")


class Unrun(unittest.TestCase):
    def test_only_claudes_seats_are_woken(self):
        m.org.WORKERS.update({"art": "tiiny", "ops": "claude"})
        try:
            away = m.unrun()
        finally:
            m.org.WORKERS.clear()
        self.assertEqual(list(away), ["art"])
        wake, skip, _ = decide([ready("art", 1), ready("ops", 2)], away=away)
        self.assertEqual([c["lane"] for c in wake], ["ops"])
        self.assertIn("no runner", skip["art"])


HOUSE = {"id": "provider-1", "name": "House", "runs": True, "why": "", "code": True}


class Harnessed(unittest.TestCase):   # E-152
    def woke(self, cs, code=True, **o):
        return decide(cs, harness=o.pop("harness", {"art": {**HOUSE, "code": code}}), **o)

    def test_whose_and_why_not(self):
        with mock.patch.dict(m.org.WORKERS, {"art": "provider-1", "hub": "provider-2", "ops": "claude", "app": "tiiny"}, clear=True), \
                mock.patch.dict(m.org.HARNESSES, {"provider-1": HOUSE, "provider-2": {**HOUSE, "name": "Far", "runs": False, "why": "its TEST has not passed yet"}}, clear=True):
            self.assertEqual(sorted(m.harnessed()), ["art", "hub"])
            self.assertEqual(m.unrun(), {"hub": "worked by Far: its TEST has not passed yet", "app": "worked by tiiny, which has no runner"})

    def test_claudes_plan_holds_only_claudes(self):
        for use in ({}, {"week": 99}, {"week": 10, "credit": 99}, {"week": 10, "5h": 90}):
            wake, skip, _ = self.woke([ready("art", 1), ready("ops", 2)], usage=use)
            self.assertEqual(([c["lane"] for c in wake], "ops" in skip), (["art"], True), use)
        art = lambda **o: self.woke([ready("art")], **o)[0]   # noqa: E731
        self.assertEqual([len(art(own={"art": ("usage", 5)})), len(art(own={"art": ("wakes", 0)})), len(art(stop=True)), len(art(stop_lanes=["art"])),
                          len(art(closed="outside working hours")), len(art(away={"art": "off shift"})), len(art(a_day=0))], [1, 0, 0, 0, 0, 0, 0])

    def test_two_at_once_and_one_engine_hold_with_claudes(self):
        runs = {"docs": {"ticket": "T-8"}, "hub": {"ticket": "T-9"}}
        self.assertIn("already running", self.woke([ready("art")], locks=runs)[1]["art"])
        self.assertIn("engine", self.woke([ready("art")], locks={"game": {"ticket": "T-8", "engine": True}})[1]["art"])

    def test_without_changes_code_it_only_answers(self):
        ask = m.candidate("question", "art", issue("T-2", "docs", n=2), "question:T-2:art:x")
        self.assertEqual([c["ticket"] for c in self.woke([ready("art"), ask], code=False)[0]], ["T-2"])
        self.assertIn("CHANGES CODE is off", self.woke([ready("art")], code=False)[1]["art"])
        skip = self.woke([], code=False)[1]
        self.assertEqual((skip["art"], skip["ops"]), ("nothing to answer", "nothing due"))
        self.assertEqual(m.dry(skip, (), {"art": "Worlds"}), {})   # it is not out of work: it takes none

    def test_it_signs_nothing(self):
        note_ = note("ops", "**Requesting Feedback From: @lane-art**\nSign-off\n\nChoices:\n- Ready to merge\n- Not yet", "01:00")
        i = issue("T-1", status="Code Review", journals=[note_])
        q = m.tk.questions(i, BY_USER, {l: u for u, l in BY_USER.items()})[0]
        cs, _ = cands([i], [("T-1", i, q)])
        self.assertEqual([(c["kind"], c["sign"]) for c in cs], [("question", True)])
        self.assertEqual((self.woke(cs)[0], self.woke(cs)[1]["art"]), ([], "its harness signs nothing"))
        self.assertEqual(len(decide(cs)[0]), 1)   # Claude's does

    def test_one_channel_at_a_time_each(self):
        both = {"art": HOUSE, "hub": HOUSE}
        wake, skip, _ = self.woke([ready("art", 1), ready("hub", 2)], harness=both)
        self.assertEqual((len(wake), list(skip.values()).count("its harness is at work for another channel")), (1, 1))
        self.assertEqual(self.woke([ready("hub")], harness=both, locks={"art": {"ticket": "T-9", "harness": "provider-1"}})[0], [])

    def test_its_run_is_started_beside_the_one_claude_channel(self):
        import harness
        lanes = {l: n for n, l in BY_USER.items()}
        for wrong in (None, "no Node"):
            m.write(m.kept("state"), state())
            out, args = io.StringIO(), types.SimpleNamespace(take=True, usage_week=10, usage_5h=None, usage_credit=None)
            with mock.patch.multiple(m, available=lambda rm: {}, settings=lambda rm, keep=False: {}, lane_prs=lambda s: [], settled=lambda c, s: False, votes=lambda: None, syncups=lambda: None,
                                     with_charter=lambda p, l: p), \
                    mock.patch.multiple(m.tk, Redmine=mock.Mock(), lane_ids=lambda rm: lanes, waiting_questions=lambda rm: [], frm_cycle_on=lambda *a: {"name": "R1C2F"}), \
                    mock.patch.object(m.refinement, "all_issues", return_value=[issue("T-1", "art", n=1), issue("T-2", "docs", n=2), issue("T-3", "hub", n=3)]), \
                    mock.patch.multiple(m.waysteps, ended=lambda *a: [], relations=lambda *a: []), mock.patch.object(m, "to_refine", return_value=None), mock.patch.object(m, "to_plan", return_value=None), \
                    mock.patch.object(m.org, "refresh"), mock.patch.dict(m.org.WORKERS, {"art": "provider-1"}, clear=True), mock.patch.dict(m.org.HARNESSES, {"provider-1": HOUSE}, clear=True), \
                    mock.patch.object(harness, "start", return_value=wrong) as start, contextlib.redirect_stdout(out), \
                    mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": "this-session"}):
                m.due(args)
            said, locks = json.loads(out.getvalue()), {l: m.read(m.kept(l), None) for l in ("art", "docs", "hub")}
            self.assertEqual((start.call_args[0][0]["ticket"], [w["lane"] for w in said["wake"]]), ("T-1", ["docs"]))
            if wrong:
                self.assertEqual((said.get("started"), locks["art"], "no Node" in said["skipped"]["art"]), (None, None, True))
                self.assertEqual([w["lane"] for w in m.read(m.kept("state"), {})["wakes"]], ["docs"])   # not a try, nor one of the day's
            else:
                self.assertEqual(said["started"], [{"lane": "art", "ticket": "T-1", "kind": "ready", "harness": "House"}])
                self.assertEqual((locks["art"]["harness"], "harness" in locks["docs"], locks["hub"]), ("provider-1", False, None))
                self.assertEqual((len(locks["art"]["run"]), start.call_args[0][0]["run"], "run" in locks["docs"]), (16, locks["art"]["run"], False))
                self.assertEqual((locks["docs"]["session"], "session" in locks["art"]), ("this-session", False))   # T-902
            for l in ("art", "docs"):
                m.kept(l).unlink(missing_ok=True)


class Candidates(unittest.TestCase):
    def test_ready_in_this_cycle_only(self):
        cs, _ = cands([issue("T-1"), issue("T-2", cycle="R1C3H", n=2), issue("T-3", status="Cycle Backlog", n=3)])
        self.assertEqual([c["ticket"] for c in cs], ["T-1"])

    def test_reserved_for_the_user(self):
        cs, reserved = cands([issue("T-1", desc="Waits on the user.")])
        self.assertEqual((cs, reserved), ([], ["T-1"]))

    ASK = note("ops", "**Requesting Feedback From: @admin**\nWhich?", "01:00")

    def test_an_answer_wakes_the_asker(self):
        cs, _ = cands([issue("T-1", status="In progress", journals=[self.ASK, note("user", "The red one", "02:00")])])
        self.assertEqual([(c["kind"], c["lane"]) for c in cs], [("answer", "ops")])

    def test_not_once_the_lane_has_been_back(self):
        cs, _ = cands([issue("T-1", status="In progress", journals=[
            self.ASK, note("user", "The red one", "02:00"), note("ops", "Thanks", "03:00")])])
        self.assertEqual(cs, [])

    def test_not_from_before_the_metronome(self):
        i = issue("T-1", status="In progress", journals=[self.ASK, note("user", "The red one", "02:00")])
        self.assertEqual(cands([i], st=state(since=m.stamp("2026-12-07T02:30:00Z")))[0], [])

    def test_changes_needed_wakes_and_approve_does_not(self):
        ask = note("ops", "**Requesting Feedback From: @lane-hub**\nCode review\n\nChoices:\n- Approve\n- Changes needed", "01:00")
        for text, want in (("**Changes needed** -- the test", 1), ("**Approve**", 0)):
            cs, _ = cands([issue("T-1", status="In progress", journals=[ask, note("hub", text, "02:00")])])
            self.assertEqual(len(cs), want, text)

    def test_a_conflict_wakes_the_lane_whose_pr_it_is(self):   # T-896
        i = issue("T-1", lane="docs", status="Code Review")
        c, _ = m.candidates([i], {}, (), BY_USER, "R1C2F", state(), None, {"T-1"}, {"T-1": "abc"})
        self.assertEqual([(x["kind"], x["lane"], x["key"]) for x in c], [("conflict", "docs", "conflict:T-1:abc")])
        self.assertIn("no longer merges cleanly", m.brief(c[0]))
        i["status"]["name"] = "Done"
        self.assertEqual(m.candidates([i], {}, (), BY_USER, "R1C2F", state(), None, (), {"T-1": "abc"})[0], [])

    def test_a_question_wakes_the_lane_asked(self):
        i = issue("T-1", "ops", status="Code Review")
        cs, _ = cands([i], [("T-1", i, {"to": "hub", "at": "x"}), ("T-1", i, {"to": "user", "at": "x"})])
        self.assertEqual([(c["kind"], c["lane"]) for c in cs], [("question", "hub")])

    def test_a_consult_wakes_the_lane_consulted_as_a_consult(self):   # T-847
        i = issue("T-1", "ops", status="Awaiting Feedback")
        words = "Consult: how the hub retries\n\nWhere I am: T-1"
        cs, _ = cands([i], [("T-1", i, {"to": "hub", "at": "x", "words": words})])
        self.assertEqual([(c["kind"], c["lane"]) for c in cs], [("consult", "hub")])
        self.assertIn("consulting you", m.brief(cs[0]))
        self.assertFalse(cs[0]["engine"])

    def test_an_answered_consult_wakes_the_asker_and_settled_wakes_nobody(self):
        ask = m.tk.consults.note("hub", "retries", 1, ["q"], "t", "w", "y")
        i = issue("T-1", "ops", status="In progress", journals=[
            note("ops", ask, "10:00"), note("hub", "**Consulted** (lane hub, from T-2)\n1. yes", "11:00")])
        cs, _ = cands([i])
        self.assertEqual([(c["kind"], c["lane"]) for c in cs], [("answer", "ops")])
        i["journals"].append(note("ops", m.tk.consults.settle_note("hub", "done"), "12:00"))
        self.assertEqual(cands([i])[0], [])

    def test_a_consult_ranks_above_a_question_and_holds_to_the_caps(self):
        q = m.candidate("question", "hub", issue("T-1", n=1), "q1")
        c = m.candidate("consult", "hub", issue("T-2", n=2), "q2")
        self.assertEqual(decide([q, c])[0][0]["kind"], "consult")
        self.assertEqual(decide([c], stop_lanes=["hub"])[0], [])

    def test_in_progress_by_hand_wakes_nobody_and_a_dead_wake_does(self):
        i = issue("T-1", status="In progress")
        self.assertEqual(cands([i])[0], [])
        self.assertEqual([c["kind"] for c in cands([i], st=state(woke("ops", "k")))[0]], ["unfinished"])


class Stalled(unittest.TestCase):   # T-876
    def due(self, key="T-1", days=3, **k):
        review = k.pop("in_review", ())
        i = {**issue(key, status="In progress", **k), "updated_on": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(NOW - days * 86400))}
        return m.candidates([i], {i["id"]: i}, (), BY_USER, "R1C2F", state(), NOW, review)

    def test_this_cycles_and_untouched(self):
        self.assertEqual([c["kind"] for c in self.due()[0]], ["stalled"])
        self.assertEqual(self.due(days=1)[0], [])
        self.assertEqual(self.due(cycle="R1C3H")[0], [])
        self.assertEqual(self.due(in_review={"T-1"})[0], [])
        self.assertEqual(self.due(desc="Waits on the user."), ([], ["T-1"]))

    def test_before_ready_and_held_by_open_prs(self):
        cs = self.due()[0] + [ready("ops", 2)]
        self.assertEqual([c["ticket"] for c in decide(cs)[0]], ["T-1"])
        self.assertEqual(decide(cs, prs={"ops": 2})[0], [])
        self.assertIn("nobody has touched it", m.brief(cs[0]))


class Blocked(unittest.TestCase):   # T-924
    def test_work_waits_and_what_is_asked_does_not(self):
        cs = [dict(ready("ops"), kind=k) for k in m.KINDS]
        left, waits = m.unblocked(cs, {"T-1": ["T-9"]})
        self.assertEqual([c["kind"] for c in left], ["answer", "consult", "question", "conflict"])
        self.assertEqual(waits, {"ops": "waits: T-1 for T-9"})

    def test_the_next_ticket_goes_instead(self):
        left, waits = m.unblocked([ready("ops", 1), ready("ops", 2)], {"T-1": ["T-9"]})
        wake, skip, _ = decide(left, waits=waits)
        self.assertEqual([c["ticket"] for c in wake], ["T-2"])

    def test_with_nothing_else_it_says_why_and_the_field_is_not_out_of_work(self):
        left, waits = m.unblocked([ready("ops")], {"T-1": ["T-8", "T-9"]})
        skip = decide(left, waits=waits)[1]
        self.assertEqual((skip["ops"], skip["docs"]), ("waits: T-1 for T-8 and T-9", "nothing due"))
        self.assertEqual(m.dry({"ops": skip["ops"]}, set(), {"ops": "Platform"}), {})

    def test_blocked_work_in_hand_leaves_the_channel_free(self):
        i = issue("T-1", status="In progress")
        self.assertEqual(m.in_hand([i], "R1C2F"), {"ops"})
        self.assertEqual(m.in_hand([i], "R1C2F", blocked={"T-1": ["T-9"]}), set())


class Pull(unittest.TestCase):   # T-895
    FIELD = {"game": "Worlds", "audio": "Worlds", "ops": "Platform", "docs": "Platform", "hub": "Platform", "app": "Companions"}

    def got(self, *issues, picks=None, **k):
        return m.pulls(issues, "R1C2F", "R1C3H", {} if picks is None else picks, self.FIELD, **k)

    def back(self, key="T-1", lane="ops", n=1, cycle="R1C2F", status="Cycle Backlog", **k):
        return issue(key, lane, status, cycle, n, **k)

    def test_its_own_then_its_fields_and_never_across(self):
        cs = self.got(self.back(), self.back("T-2", "docs", 2))
        self.assertEqual({c["lane"] for c in cs}, {"ops", "docs", "hub"})
        wake = {c["lane"]: c["ticket"] for c in decide(cs)[0]}
        self.assertEqual(wake, {"docs": "T-2", "ops": "T-1"})   # hub, as idle, waits: each is its owner's first
        self.assertEqual([c["lane"] for c in decide(cs[:3], away={"ops": "off shift"})[0]], ["docs"])   # its owner away

    def test_this_cycle_before_the_next_and_priority_within(self):
        cs = self.got(self.back("T-1", cycle="R1C3H", prio="Urgent"), self.back("T-2", "docs", 2), self.back("T-3", n=3),
                      self.back("T-4", n=4, prio="High"))
        mine = sorted((c for c in cs if c["lane"] == "ops"), key=lambda c: c["rank"])
        self.assertEqual([c["ticket"] for c in mine], ["T-4", "T-3", "T-2", "T-1"])

    def test_of_the_next_cycle_only_what_the_user_chose(self):
        b = lambda **k: self.back(status="Backlog", cycle="", **k)   # noqa: E731
        self.assertEqual(self.got(b()), [])   # proposed and unanswered
        self.assertEqual(self.got(b(), picks={"T-1": {"place": "revolution"}}), [])
        self.assertEqual(self.got(b(), picks={"T-1": {"place": "cycle", "lane": "app"}})[0]["lane"], "app")
        self.assertEqual(len(self.got(self.back(cycle="R1C3H"))), 3)   # placed there on THE ALMANAC
        self.assertEqual(self.got(self.back(cycle="R1C3H"), picks={"T-1": {"place": "later"}}), [])
        self.assertEqual(self.got(self.back(status="Deferred"), picks={"T-1": {"place": "cycle"}}), [])

    def test_picks_unread_take_nothing_of_the_next_cycle(self):
        cs = m.pulls([self.back(), self.back("T-2", cycle="R1C3H", n=2)], "R1C2F", "R1C3H", None, self.FIELD)
        self.assertEqual({c["ticket"] for c in cs}, {"T-1"})

    def test_left_alone(self):
        self.assertEqual(self.got(self.back(desc="Waits on the user.")), [])
        self.assertEqual(self.got(self.back(), in_review={"T-1"}), [])
        self.assertEqual(self.got(self.back(status="In progress")), [])
        self.assertEqual({c["lane"] for c in self.got(self.back(), busy={"ops"})}, {"docs", "hub"})

    def test_in_hand(self):
        i = self.back(status="In progress")
        self.assertEqual(m.in_hand([i], "R1C2F"), {"ops"})
        self.assertEqual(m.in_hand([i], "R1C2F", {"T-1"}), set())
        self.assertEqual(m.in_hand([i], "R1C3H"), set())

    def test_last_of_all_and_held_as_new_work(self):
        cs = self.got(self.back(prio="Urgent"))
        self.assertEqual([(c["ticket"], c["kind"]) for c in decide(cs + [ready("ops", 2)])[0] if c["lane"] == "ops"], [("T-2", "ready")])
        ops = [c for c in cs if c["lane"] == "ops"]
        self.assertEqual(decide(ops, prs={"ops": 2})[0], [])
        self.assertEqual(decide(ops, settings={"lanes": "manual"})[0], [])

    def test_never_the_same_ticket_twice(self):
        wake, skip, _ = decide(self.got(self.back()))
        self.assertEqual(len(wake), 1)
        self.assertEqual(decide(self.got(self.back()), locks={"art": {"ticket": "T-1"}})[0], [])

    def test_the_engine_and_a_desk_lane(self):
        self.assertTrue(all(c["engine"] for c in self.got(self.back(lane="game"))))
        cs = self.got(self.back(lane="game"), self.back("T-2", "audio", 2))
        self.assertEqual(decide(cs, locks={"art": {"ticket": "T-9", "engine": True}})[0], [])
        mixed = m.pulls([self.back(lane="app")], "R1C2F", "R1C3H", {}, {"app": "One", "ops": "One"})
        self.assertEqual(decide(mixed)[0], [])
        self.assertEqual(len(decide(mixed, settings={"lanes": "every"})[0]), 1)

    def test_the_writer_works_alone(self):
        field = {**self.FIELD, "writer": "Platform"}
        cs = m.pulls([self.back(), self.back("T-2", "writer", 2)], "R1C2F", "R1C3H", {}, field)
        self.assertEqual(sorted((c["lane"], c["ticket"]) for c in cs), [("docs", "T-1"), ("hub", "T-1"), ("ops", "T-1"), ("writer", "T-2")])
        self.assertEqual(m.dry({"writer": "nothing due"}, set(), field), {})
        self.assertEqual(m.dry({"writer": "nothing due", "ops": "nothing due"}, set(), field), {"Platform": ["ops"]})

    def test_the_writer_is_told_of_the_door_and_nobody_else_is(self):
        own = lambda lane, kind="ready": m.brief(m.candidate(kind, lane, issue("T-1", lane), "k"))   # noqa: E731
        for kind in ("ready", "answer"):
            b = own("writer", kind)
            for says in ("You are lane writer's agent", "You are LANGMUSAI", "blog.py draft --ticket", "nothing you do publishes", "ask T-1 --lane writer"):
                self.assertIn(says, b)
            self.assertNotIn("{", b)
        self.assertNotIn("LANGMUSAI", own("docs"))
        tool = (Path(m.__file__).parent / "blog.py").read_text(encoding="utf-8")
        for lane in tk.BLOG_LANES:
            b = own(lane)
            self.assertIn(f"You are lane {lane}'s agent", b)
            self.assertIn("without `--branch`", b)
            self.assertIn("never go in a ticket or a commit", b)
            self.assertNotRegex(b, r"\{(lane|ticket|title|kind|why|branch)\}")
            self.assertEqual("search the open web and read pages" in b, lane == "outward")
            for word in set(re.findall(r"blog\.py ([a-z]+)", b)):
                self.assertIn(f'"{word}"', tool)   # the brief names no command the tool has not got

    def test_not_before_the_mondays_plan_is_in(self):
        self.assertFalse(m.settled("R1C2F", state()))
        self.assertTrue(m.settled("R1C2F", {**state(), "refined": ["R1C2F"]}))
        self.assertFalse(m.settled(None, state()))

    def test_a_dry_field_is_told_of_once(self):
        skip = {"ops": "nothing due", "docs": "nothing due", "hub": "PRs", "game": "nothing due"}
        found = m.dry(skip, {"game"}, self.FIELD)
        self.assertEqual(found, {"Platform": ["ops", "docs"]})
        sent, was, leads = [], m.subprocess.run, dict(m.org.CONDUCTORS)
        m.org.CONDUCTORS.clear()
        m.org.CONDUCTORS.update(Platform="ops")
        m.subprocess.run = lambda cmd, **k: sent.append(cmd) or type("R", (), {"returncode": 0})
        try:
            st, tix = state(), [self.back("T-7", status="Revolution Backlog", cycle=""), self.back("T-8", "game", 2, status="Revolution Backlog")]
            for cycle in ("R1C2F", "R1C2F", "R1C3H"):
                m.tell_dry(found, tix, self.FIELD, cycle, st)
            self.assertEqual(len(sent), 2)
            self.assertIn("T-7", sent[0][-1])
            self.assertNotIn("T-8", " ".join(sent[0]))
            m.subprocess.run = lambda cmd, **k: type("R", (), {"returncode": 1, "stderr": "no", "stdout": ""})
            st = state()
            m.tell_dry(found, tix, self.FIELD, "R1C2F", st)
            self.assertNotIn("dry", st)   # not sent: the next run tries again
        finally:
            m.subprocess.run = was
            m.org.CONDUCTORS.clear()
            m.org.CONDUCTORS.update(leads)

    def test_taking_it(self):
        puts, was = [], (m.tk.Redmine, m.tk.find, m.tk.lane_ids, m.tk.update)
        rm = type("RM", (), {"statuses": lambda s: {"Ready for Development": 5}, "versions": lambda s, p: {"R1C2F": 9}})
        i = self.back(lane="hub")
        m.tk.Redmine, m.tk.lane_ids = (lambda lane: rm()), (lambda r: {"ops": 7})
        m.tk.find = lambda r, k: ({"identifier": "daemons", "fields": {"Revolution": 3}}, i)
        m.tk.update = lambda r, k, change, note: puts.append((change, note))
        try:
            c = next(c for c in self.got(i) if c["lane"] == "ops")
            self.assertTrue(m.take(c, "R1C2F"))
            self.assertEqual((puts[0][0]["assigned_to_id"], puts[0][0]["fixed_version_id"], puts[0][0]["status_id"]), (7, 9, 5))
            self.assertIn("from channel hub", puts[0][1])
            i["status"] = {"name": "In progress"}
            self.assertFalse(m.take(c, "R1C2F"))
            self.assertEqual(len(puts), 1)
        finally:
            m.tk.Redmine, m.tk.find, m.tk.lane_ids, m.tk.update = was


class Decide(unittest.TestCase):
    def lanes(self, *a, **k):
        return [c["lane"] for c in decide(*a, **k)[0]]

    def test_wakes(self):
        self.assertEqual(self.lanes([ready("ops")]), ["ops"])

    def test_everyone_held(self):
        for k in ({"stop": True}, {"usage": {}}, {"usage": {"week": 96}}, {"usage": {"week": 10, "5h": 61}}):
            self.assertEqual(self.lanes([ready("ops")], **k), [], k)

    def test_one_lane_held(self):
        for k in ({"stop_lanes": ["ops"]}, {"busy": ["ops"]}, {"locks": {"ops": {"ticket": "T-9"}}}, {"prs": {"ops": 2}}):
            self.assertEqual(self.lanes([ready("ops")], **k), [], k)

    def test_outside_working_hours_holds_everyone_after_the_limits(self):
        wake, skip, _ = decide([ready("ops"), ready("art", 2)], closed="outside working hours")
        self.assertEqual((wake, skip["ops"], skip["art"]), ([], "outside working hours", "outside working hours"))
        # FERMATA lifts the clock only: the usage limits and STOP still say why
        self.assertEqual(decide([ready("ops")], usage={"week": 96}, closed=None)[1]["ops"], "over usage cap (96% ≥ 95%)")
        self.assertEqual(decide([ready("ops")], stop=True, closed="outside working hours")[1]["ops"], "STOP is on")
        self.assertEqual(self.lanes([ready("ops")], closed=None), ["ops"])

    def test_the_caps_are_the_users_and_fermata_never_lifts_them(self):
        why = lambda **k: decide([ready("ops")], **k)[1].get("ops")   # noqa: E731
        self.assertEqual(why(usage={"week": 80}, cap=(80, 95)), "over usage cap (80% ≥ 80%)")
        self.assertIsNone(why(usage={"week": 79}, cap=(80, 95)))
        self.assertEqual(why(usage={"week": 10, "credit": 95}), "over credit usage cap (95% ≥ 95%)")
        self.assertEqual(why(usage={"week": 10, "credit": 30}, cap=(95, 30)), "over credit usage cap (30% ≥ 30%)")
        self.assertIsNone(why(usage={"week": 10, "credit": None}, cap=(95, 0)))   # credits not read: no credit check
        home = m.HOME
        try:
            with tempfile.TemporaryDirectory() as d:
                m.HOME = Path(d)
                for bad in ({}, {"caps": None}, {"caps": {"usage": 100, "credit": True}}, {"caps": {"usage": "80"}}, [], None):
                    self.assertEqual(m.caps(bad), (m.USE_WEEK, m.USE_CREDIT), bad)
                self.assertEqual(m.caps({"caps": {"usage": 50, "credit": 40}}), (50, 40))
                self.assertEqual(m.caps({}), (m.USE_WEEK, m.USE_CREDIT))   # read, not kept: only a --take keeps them
                self.assertEqual(m.caps({"caps": {"usage": 50, "credit": 40}}, keep=True), (50, 40))
                # the site down, old or wrong: the last caps it said, never the looser defaults
                for gone in ({}, None, {"caps": {"usage": "x"}}):
                    self.assertEqual(m.caps(gone), (50, 40), gone)
                self.assertEqual(m.caps({"caps": {"usage": 90, "credit": "x"}}), (90, 40))
        finally:
            m.HOME = home

    def test_off_shift(self):
        wake, skip, _ = m.decide([ready("ops")], LANES, {}, set(), False, set(), {}, {}, state(), {"week": 10}, NOW,
                                 {"ops": "off shift"})
        self.assertEqual((wake, skip["ops"]), ([], "off shift"))

    def test_two_prs_hold_back_new_work_only(self):
        c = m.candidate("question", "ops", issue("T-1"), "q")
        self.assertEqual(self.lanes([c], prs={"ops": 2}), ["ops"])

    def test_settings(self):
        c = ready("app")
        self.assertEqual(self.lanes([c]), [])
        self.assertEqual(self.lanes([c], settings={"lanes": "every"}), ["app"])
        self.assertEqual(self.lanes([c], settings={"lanes": "manual"}), [])
        self.assertEqual(self.lanes([c], settings={"lanes": "manual", "tickets": ["T-1"]}), ["app"])

    def test_two_at_once_counting_what_runs(self):
        cs = [ready("docs", 1), ready("hub", 2), ready("ops", 3)]
        self.assertEqual(len(self.lanes(cs)), 2)
        self.assertEqual(len(self.lanes(cs, locks={"art": {"ticket": "T-9"}})), 1)

    def test_the_wakes_a_day_and_yesterday_does_not_count(self):
        hub = lambda n, at=NOW: state(*[woke("hub", f"k{k}", at=at) for k in range(n)])   # noqa: E731
        self.assertEqual(self.lanes([ready("ops")], st=hub(m.A_DAY)), [])
        self.assertEqual(self.lanes([ready("ops")], st=hub(m.A_DAY - 1)), ["ops"])
        self.assertEqual(self.lanes([ready("ops")], st=hub(m.A_DAY, NOW - 2 * 86400)), ["ops"])
        self.assertEqual(self.lanes([ready("ops")], st=hub(8), a_day=8), [])
        self.assertEqual(self.lanes([ready("ops")], a_day=0), [])

    def test_the_wakes_a_day_are_the_users_and_the_last_ones_are_kept(self):
        home = m.HOME
        try:
            with tempfile.TemporaryDirectory() as d:
                m.HOME = Path(d)
                for bad in ({}, None, {"caps": {"wakes": "12"}}, {"caps": {"wakes": 100}}, {"caps": {"wakes": True}}):
                    self.assertEqual(m.daily(bad), m.A_DAY, bad)
                got = {"caps": {"usage": 50, "credit": 40, "wakes": 12}}
                self.assertEqual((m.caps(got, True), m.daily(got, True)), ((50, 40), 12))
                self.assertEqual((m.caps({}), m.daily({})), ((50, 40), 12))
                self.assertEqual(m.caps({"caps": {"usage": 60, "credit": 40}}, True), (60, 40))
                self.assertEqual(m.daily({}), 12)
        finally:
            m.HOME = home

    def test_a_channel_keeps_its_own_hours(self):   # E-149
        two = [ready("ops"), ready("art", 2)]
        wake, skip, _ = decide(two, closed="outside working hours", hours={"ops": None, "art": "outside working hours"})
        self.assertEqual(([c["lane"] for c in wake], skip["art"]), (["ops"], "outside working hours"))   # open while the company is closed
        wake, skip, _ = decide(two, hours={"ops": "outside its own hours"})
        self.assertEqual(([c["lane"] for c in wake], skip["ops"]), (["art"], "outside its own hours"))
        self.assertEqual(decide(two, hours={"ops": None}, usage={"week": 96})[1]["ops"], "over usage cap (96% \u2265 95%)")   # no hours lift a cap
        self.assertEqual(decide(two, hours={"ops": None}, stop=True)[1]["ops"], "STOP is on")

    def test_a_channel_keeps_its_own_limit(self):   # E-149
        why = lambda own, **k: decide([ready("ops"), ready("art", 2)], own={"ops": own}, **k)[1]   # noqa: E731
        self.assertEqual(why(("usage", 10)), {**why(("usage", 11)), "ops": "over its own usage limit (10% \u2265 10%)"})
        self.assertNotIn("ops", why(("usage", 11)))
        self.assertEqual(why(("credit", 5), usage={"week": 1, "credit": 7})["ops"], "over its own credit usage limit (7% \u2265 5%)")
        self.assertNotIn("ops", why(("credit", 5)))   # credits not read: no credit check
        twice = state(woke("ops", "a"), woke("ops", "b"), woke("art", "c"), woke("ops", "d", at=NOW - 2 * 86400))
        self.assertEqual(why(("wakes", 2), st=twice)["ops"], "its own 2 wakes a day are used")
        self.assertNotIn("ops", why(("wakes", 3), st=twice))
        self.assertEqual(why(("wakes", 0))["ops"], "its own 0 wakes a day are used")

    def test_a_linked_session_is_left_alone(self):   # E-149
        wake, skip, _ = decide([ready("ops"), ready("art", 2)], open_={"ops": "its linked session is still open"})
        self.assertEqual(([c["lane"] for c in wake], skip["ops"]), (["art"], "its linked session is still open"))

    def test_what_the_site_says_of_each_channel(self):   # E-149
        got = {"lanes": {"game": {"on": True, "hours": {"on": True, "why": None, "fermata": True}, "limit": {"kind": "wakes", "most": 3}},
                         "art": {"on": False, "why": "retired"}, "ops": {"on": False}, "hub": {"on": True, "hours": {"on": False, "why": "sent home"}, "busy": "its linked session is still open"},
                         "docs": {"on": True, "hours": {"on": "no"}, "limit": {"kind": "money", "most": 3}}, "app": {"on": True, "limit": {"kind": "usage", "most": 100}}}}
        self.assertEqual(m.away_lanes(None, got), {"art": "retired", "ops": "off shift or away"})
        self.assertEqual((m.lane_hours(got), m.linked(got)), ({"game": None, "hub": "sent home"}, {"hub": "its linked session is still open"}))
        for old in ({}, None, [], {"lanes": None}, {"lanes": {"game": {"on": True}}}):
            self.assertEqual((m.lane_hours(old), m.linked(old)), ({}, {}), old)
        home = m.HOME
        try:
            with tempfile.TemporaryDirectory() as d:
                m.HOME = Path(d)
                self.assertEqual((m.limits(got), m.limits({})), ({"game": ("wakes", 3)}, {}))   # read, not kept: only a --take keeps them
                m.caps({"caps": {"usage": 50, "credit": 40}}, True)
                self.assertEqual(m.limits(got, True), {"game": ("wakes", 3)})
                self.assertEqual((m.limits({}), m.caps({})), ({"game": ("wakes", 3)}, (50, 40)))   # the site down: the last it said
                m.caps({"caps": {"usage": 60, "credit": 40}}, True)
                self.assertEqual(m.limits(None), {"game": ("wakes", 3)})
                self.assertEqual((m.limits({"lanes": {"game": {"on": True}}}, True), m.limits({})), ({}, {}))   # taken away
        finally:
            m.HOME = home

    def test_a_lane_away_waits_and_the_others_do_not(self):
        wake, skip, _ = decide([ready('art'), ready('ops', 2)], away={'art': 'off shift or away'})
        self.assertEqual(([c['lane'] for c in wake], skip['art']), (['ops'], 'off shift or away'))

    def test_one_lane_at_the_engine(self):
        self.assertEqual(self.lanes([ready("art", 1), ready("game", 2)]), ["art"])
        self.assertEqual(self.lanes([ready("ops", 1, "engineGba/src")], locks={"game": {"ticket": "T-9", "engine": True}}), [])

    def test_an_answer_goes_first(self):
        cs = [ready("ops", 1), m.candidate("answer", "ops", issue("T-2", n=2), "a")]
        self.assertEqual([c["ticket"] for c in decide(cs)[0]], ["T-2"])

    def test_twice_and_no_more(self):
        c = ready("ops")
        st = state(woke("ops", c["key"]), woke("ops", c["key"]))
        wake, skip, gave_up = decide([c], st=st)
        self.assertEqual((wake, gave_up), ([], [c]))
        self.assertIn("tried twice", skip["ops"])


class MergedThenAnswered(unittest.TestCase):
    """T-902: tidy closes a ticket whose pull requests are merged, but not one answered after the first of them merged."""
    PR = {"repo": "DAEMONS", "lane": "ops", "ticket": "C-441", "state": "MERGED", "mergedAt": "2026-12-07T05:00:00Z",
          "url": "https://github.com/CodeMusic/DAEMONS/pull/54"}
    ASK = note("ops", "**Requesting Feedback From: @admin**\nWhere should crash reports come from?\n\nChoices:\n- Ours\n- Apple's", "04:00")

    def tidy(self, *journals):
        i, wrote, ran = issue("C-441", status="Code Review", journals=journals), [], []
        rm = types.SimpleNamespace(statuses=lambda: {"In progress": 2})
        with tempfile.TemporaryDirectory() as d, contextlib.redirect_stdout(io.StringIO()) as out, \
                mock.patch.multiple(m, HOME=Path(d), PRESENCE=Path(d) / "presence", lane_prs=lambda _: [dict(self.PR)],
                                    pr_commits=lambda p: ["DAEMONS@b11e6cb25"]), \
                mock.patch.multiple(m.tk, Redmine=lambda lane: rm, find=lambda r, k: ({}, i), update=lambda r, k, c, n: wrote.append((k, c, n)),
                                    lane_ids=lambda r: {l: n for n, l in BY_USER.items()}), \
                mock.patch.object(m.refinement, "all_issues", lambda r, q: []), \
                mock.patch.object(m.subprocess, "run", lambda cmd, **kw: ran.append(cmd) or types.SimpleNamespace(returncode=0)):
            m.tidy(types.SimpleNamespace(act=True))
            handled = m.read(m.kept("state"), {})["handled"]
        return wrote, ran, out.getvalue(), handled

    def test_answered_after_the_merge_goes_back_to_its_channel(self):
        wrote, ran, said, handled = self.tidy(self.ASK, note("user", "**Ours**", "06:00"))
        self.assertEqual(ran, [], "not closed")
        self.assertEqual([(k, c) for k, c, _ in wrote], [("C-441", {"status_id": 2})])
        self.assertIn("the user answered after the first of them (2026-12-07)", wrote[0][2])
        self.assertIn("merged, but the user answered since", said)
        self.assertEqual(handled, [self.PR["url"]], "and not taken up again at the next run")

    def test_answered_before_the_merge_closes(self):
        wrote, ran, said, _ = self.tidy(self.ASK, note("user", "**Ours**", "04:30"))
        self.assertEqual(wrote, [])
        self.assertEqual(ran[0][2:5], ["close", "C-441", "--lane"])
        self.assertIn("merged, so closed with DAEMONS@b11e6cb25", said)

    def test_an_approval_after_the_merge_is_no_new_answer(self):
        review = note("ops", "**Requesting Feedback From: @lane-docs**\nCode review, please.\n\nChoices:\n- Approve\n- Changes needed", "04:10")
        wrote, ran, _, _ = self.tidy(self.ASK, note("user", "**Ours**", "04:30"), review, note("docs", "**Approve**", "07:00"))
        self.assertEqual((wrote, len(ran)), ([], 1))


class Kept(unittest.TestCase):
    def test_it_keeps_its_files_in_the_tests_own_home(self):   # another test file may import metronome first
        self.assertEqual(m.HOME, HOME)
        self.assertNotEqual(m.HOME, Path.home() / ".daemons")

    def test_tidy_leaves_the_caps_alone(self):   # T-876: it took caps.json for a lane's stale lock
        home, prs, beats = m.HOME, m.lane_prs, m.PRESENCE
        try:
            with tempfile.TemporaryDirectory() as d:
                m.HOME, m.lane_prs, m.PRESENCE = Path(d), lambda _: [], Path(d) / "presence"
                m.write(m.kept("caps"), {"usage": 50, "credit": 40, "wakes": 12})
                m.write(m.kept("ops"), {"at": 0, "ticket": "T-1"})
                m.tidy(type("A", (), {"act": True}))
                self.assertEqual(m.caps({}), (50, 40))
                self.assertFalse(m.kept("ops").exists())
                self.assertEqual([e["lane"] for e in m.read(m.kept("state"), {})["ends"]], ["ops"])
        finally:
            m.HOME, m.lane_prs, m.PRESENCE = home, prs, beats

    def test_a_lock_goes_stale_unless_it_beats(self):
        m.write(m.kept("hub"), {"ticket": "T-1", "at": NOW - m.STALE - 1})
        self.assertEqual(m.live_locks(NOW, {}), {})
        self.assertIn("hub", m.live_locks(NOW, {"hub": (NOW - 5, 0)}))
        m.kept("hub").unlink()

    def test_two_failed_sessions_call_a_lane_in_sick_once(self):
        # HR's time off design, card C: a real cause only; failures before the last sick call do not count again
        s = {"ends": [], "sick": {}}
        m.ended(s, "game", False, NOW - 7200)
        self.assertFalse(m.failing(s, "game", NOW))
        m.ended(s, "game", True, NOW - 3600)
        m.ended(s, "game", False, NOW - 60)
        self.assertFalse(m.failing(s, "game", NOW), "one failure after a good session")
        m.ended(s, "game", False, NOW - 30)
        self.assertTrue(m.failing(s, "game", NOW))
        self.assertFalse(m.failing(s, "art", NOW))
        self.assertFalse(m.failing(s, "game", NOW + 2 * 86400), "a day on, it is no longer today's cause")
        s["sick"]["game"] = NOW - 10
        self.assertFalse(m.failing(s, "game", NOW), "called in already")

    def test_release_records_how_a_session_ended(self):
        st = m.load_state(NOW)
        m.write(m.kept("state"), st)
        for not_started in (False, True):
            m.write(m.kept("hub"), {"ticket": "T-1", "key": "k", "at": NOW})
            m.release(type("A", (), {"lane": "hub", "not_started": not_started, "run": ""})())
        self.assertEqual([e["ok"] for e in m.load_state(NOW)["ends"] if e["lane"] == "hub"][-2:], [True, False])

    def test_a_state_kept_before_t906_reads_its_refined_cycles(self):
        m.write(m.kept("state"), {"since": NOW, "wakes": [], "handled": [], "gave_up": [], "groomed": ["R1C2F"], "refined": ["R1C3H"]})
        st = m.load_state(NOW)
        self.assertEqual(st["refined"], ["R1C2F", "R1C3H"])
        self.assertNotIn("groomed", st)

    def test_refinement_waits_once(self):
        self.assertEqual(m.to_refine("R1C2F", state()), "R1C2F")
        self.assertIsNone(m.to_refine("R1C2F", {**state(), "refined": ["R1C2F"]}))
        self.assertIsNone(m.to_refine("R9C1F", state()))

    def test_refinement_waits_for_the_picks_deadline(self):
        at = m.datetime.datetime.fromisoformat
        self.assertIsNone(m.to_refine("R2C1F", state(), at("2026-12-21T00:05")))
        self.assertIsNone(m.to_refine("R2C1F", state(), at("2026-12-21T09:59")))
        self.assertEqual(m.to_refine("R2C1F", state(), at("2026-12-21T10:00")), "R2C1F")

    def test_the_brief_fills_in(self):
        for kind in m.KINDS:
            b = m.brief(m.candidate(kind, "ops", issue("T-1"), "k"))
            self.assertIn("`ExitWorktree` with action `remove`", b)   # T-920: no copy left by a wake that changed nothing
            self.assertIn("Never pass `discard_changes`", b)
            self.assertIn("lane/ops/T-1", b)
            self.assertNotIn("{", b)

    def test_choices_come_from_the_site_and_the_last_ones_are_kept(self):
        was, home = m.tk.site, m.HOME
        with tempfile.TemporaryDirectory() as d:
            try:
                m.HOME = Path(d)

                def gone(*a, **k):
                    raise SystemExit(3)
                m.tk.site = gone
                self.assertEqual(m.settings(None, True), {})
                m.tk.site = lambda *a, **k: {"lanes": "manual", "tickets": ["T-1"], "after": "earned"}
                self.assertEqual(m.settings(None)["lanes"], "manual")
                m.tk.site = gone
                self.assertEqual(m.settings(None), {})   # only looking keeps nothing
                m.tk.site = lambda *a, **k: {"lanes": "manual", "tickets": ["T-1"], "after": "earned"}
                m.settings(None, True)
                for bad in (gone, lambda *a, **k: {"lanes": "all", "tickets": []}, lambda *a, **k: []):
                    m.tk.site = bad
                    self.assertEqual(m.settings(None, True)["tickets"], ["T-1"])
            finally:
                m.tk.site, m.HOME = was, home

    def test_hours_come_from_the_company_log_and_everyone_is_on_without_it(self):
        was = m.tk.site
        try:
            m.tk.site = lambda *a, **k: {"lanes": {"ops": {"on": True}, "art": {"on": False}}}
            self.assertEqual(list(m.away_lanes(None)), ["art"])
            for bad in ({}, {"lanes": None}, {"lanes": {"ops": None}}, []):
                m.tk.site = lambda *a, **k: bad
                self.assertEqual(m.away_lanes(None), {})

            def gone(*a, **k):
                raise SystemExit(3)
            m.tk.site = gone
            self.assertEqual(m.away_lanes(None), {})
        finally:
            m.tk.site = was

    def test_working_hours_come_from_the_site_and_every_hour_without_them(self):
        was = m.tk.site
        try:
            m.tk.site = lambda *a, **k: {"lanes": {"art": {"on": False}}, "hours": {"on": False, "why": "outside working hours", "fermata": False}}
            got = m.available(None)
            self.assertEqual((m.working_hours(None, got), m.away_lanes(None, got)), (("outside working hours", False), {"art": "off shift or away"}))
            m.tk.site = lambda *a, **k: {"lanes": {}, "hours": {"on": True, "why": None, "fermata": True}}
            self.assertEqual(m.working_hours(None), (None, True))
            # an older site, nothing set, a bad answer or none: every hour, as before
            for bad in ({"lanes": {}}, {"hours": None}, {"hours": {}}, {"hours": []}, [], None):
                m.tk.site = lambda *a, **k: bad
                self.assertEqual(m.working_hours(None), (None, False), bad)

            def gone(*a, **k):
                raise SystemExit(3)
            m.tk.site = gone
            self.assertEqual(m.working_hours(None), (None, False))
        finally:
            m.tk.site = was


class SyncUps(unittest.TestCase):
    def test_started_once_a_day(self):
        started = []
        was_home, was_popen = m.HOME, m.subprocess.Popen
        with tempfile.TemporaryDirectory() as t:
            m.HOME = Path(t)
            m.subprocess.Popen = lambda *a, **k: started.append(a[0])
            try:
                day = m.datetime.date(2026, 12, 15)
                self.assertTrue(m.syncups(day))
                self.assertFalse(m.syncups(day))
                self.assertTrue(m.syncups(day + m.datetime.timedelta(days=1)))
                self.assertFalse((Path(t) / "metronome" / "syncup-2026-12-15").exists())   # yesterday's marker let go
                self.assertFalse(m.syncups(m.datetime.date(2026, 11, 1)))                  # before the FRM: none
            finally:
                m.HOME, m.subprocess.Popen = was_home, was_popen
        self.assertEqual(len(started), 2)
        self.assertEqual(started[0][:2], ["/bin/sh", "-c"])
        self.assertIn("tools/syncup.py --write --voice --park", started[0][2])
        self.assertIn("tools/oneone.py --write --voice", started[0][2])
        self.assertIn("tools/parallax.py --write --voice", started[0][2])   # T-841

    def test_the_day_asks_whether_a_showcase_is_owed(self):   # T-930
        started = []
        was_home, was_popen = m.HOME, m.subprocess.Popen
        with tempfile.TemporaryDirectory() as t:
            m.HOME = Path(t)
            m.subprocess.Popen = lambda *a, **k: started.append(a[0])
            try:
                self.assertTrue(m.syncups(m.datetime.date(2027, 1, 18)))
            finally:
                m.HOME, m.subprocess.Popen = was_home, was_popen
        said = started[0][2]                                  # the shell's one line
        self.assertIn('"$0" tools/showcase.py due --act', said)
        self.assertLess(said.index("tools/showcase.py"), said.index("tools/syncup.py"))


if __name__ == "__main__":
    unittest.main()
