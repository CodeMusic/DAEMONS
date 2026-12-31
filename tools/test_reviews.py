#!/usr/bin/env python3
"""python3 tools/test_reviews.py -- from Code Review to merged, on fixtures: no PRAXIS, no GitHub (T-896)."""
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import metronome as m  # noqa: E402
import reviews as r  # noqa: E402
import testhome  # noqa: E402
import tickets as tk  # noqa: E402


def setUpModule():
    """A home of its own (T-910), no key (T-909) and the org as first named, never the site's (T-911), while this
    file's tests run and only then (testhome): a call that is not mocked fails here, and never reaches PRAXIS."""
    testhome.isolate()
    testhome.environ(REDMINE_ENV=os.devnull, DAEMONS_ORG="first")


class NoKey(unittest.TestCase):
    def test_it_has_no_key_while_its_tests_run(self):
        self.assertEqual((tk.ENV, os.environ["REDMINE_ENV"]), (Path(os.devnull), os.devnull))


LANES = {l: n for n, l in enumerate(["app", "art", "audio", "docs", "game", "hub", "ops", "playground", "story"], 1)}
BY_USER = {u: l for l, u in LANES.items()}
HEAD = "abc1234def" + "0" * 30
FIELD_OF = {"game": "Worlds", "story": "Worlds", "audio": "Worlds", "hub": "Platform", "docs": "Platform", "ops": "Platform", "playground": "Platform", "art": "Appearances", "app": "Companions"}
LEADS = {"Worlds": ["game"], "Platform": ["ops"], "Appearances": ["art"], "Companions": ["app"]}
CAN = set(LANES) - {"app"}


def note(lane, text, at):
    return {"user": {"id": LANES.get(lane, 99), "name": lane}, "created_on": f"2026-12-18T{at:02}:00:00Z", "notes": text}


def pr(**o):
    return {"repo": "DAEMONS", "name": "DAEMONS", "number": 1, "subject": "T-1: a thing", "url": "https://github.com/CodeMusic/DAEMONS/pull/1", "head": HEAD, "lane": "hub",
            "ticket": "T-1", "hand": False, "files": 1, "mergeable": "MERGEABLE", "checks": "passed", **o}


def issue(*notes, flag=""):
    return {"id": 1, "subject": "T-1 A thing", "status": {"name": "Code Review"}, "journals": list(notes),
            "custom_fields": [{"name": "Ticket", "value": "T-1"}, {"name": "Needs approval", "value": flag}]}


ASK = note("hub", r.review_note(["docs", "story"], ["DAEMONS@abc1234"]), 1)
YES = [note("docs", "**Approve**", 2), note("story", "**Approve** -- good", 3)]
SIGN = note("hub", r.sign_note("ops", [pr()], ["docs", "story"]), 4)
SIGNED = note("ops", "**Ready to merge**", 5)


def row(*notes, prs=None, flag="", files=("a.py",)):
    i, prs = issue(*notes, flag=flag), prs or [pr()]
    return r.row_of("T-1", i, prs, tk.questions(i, BY_USER, LANES), {p["url"]: files and list(files) for p in prs})


class Links(unittest.TestCase):
    def test_written_once(self):
        i, said = issue(), []
        project = {"fields": {"Pull request": 108}}
        with mock.patch.object(tk, "find", return_value=(project, i)), mock.patch.object(tk, "update", side_effect=lambda rm, k, c, n: said.append(c["custom_fields"][0]["value"])):
            r.link(None, {"T-1": (i, [pr()], [])}, False)
            self.assertEqual(said, [])
            r.link(None, {"T-1": (i, [pr()], [])}, True)
            i["custom_fields"].append({"name": "Pull request", "value": said[0]})
            r.link(None, {"T-1": (i, [pr()], [])}, True)
            self.assertEqual(said, [pr()["url"]])
            project["fields"] = {}
            r.link(None, {"T-1": (issue(), [pr()], [])}, True)
            self.assertEqual(len(said), 1)


class Turns(unittest.TestCase):
    def test_longest_ago_first_and_those_away_last(self):
        asked = {"docs": "2026-12-18", "game": "2026-12-10", "hub": "2026-12-01"}
        self.assertEqual(r.in_turn({"docs", "game", "hub"}, set(), asked, "T-1"), ["hub", "game", "docs"])
        self.assertEqual(r.in_turn({"docs", "game", "hub"}, {"hub"}, asked, "T-1"), ["game", "docs", "hub"])
        self.assertEqual(r.in_turn({"docs", "game"}, set(), {"docs": "2026"}, "T-1"), ["game", "docs"])   # never asked: first

    def test_everyone_gets_a_turn(self):
        asked, seen = {}, []
        with mock.patch.object(r, "wakeable", return_value=(CAN, set())), mock.patch.object(tk, "lane_ids", return_value=LANES), \
                mock.patch.object(r, "last_asked", side_effect=lambda *a: dict(asked)), mock.patch.object(r.org, "SIGNERS", LEADS), mock.patch.object(r.org, "FIELD_OF", FIELD_OF):
            for n in range(4):
                pair = r.reviewers(None, f"T-{n}", "hub", [], [])
                self.assertFalse({"hub", "app"} & set(pair))
                seen += pair
                asked.update({l: f"2026-12-{n + 1:02}" for l in pair})
            self.assertEqual(set(seen[:6]), CAN - {"hub", "ops"})   # ops signs hub's, so it reviews only when nobody else is left
            self.assertEqual(r.reviewers(None, "T-9", "hub", ["app", "lane-docs"], []), ["app", "docs"])
            for bad in (["hub"], ["nobody"], ["docs", "story", "art"]):
                with self.assertRaises(SystemExit):
                    r.reviewers(None, "T-9", "hub", bad, [])

    def test_the_writer_never_reviews_nor_signs(self):
        lanes = {**LANES, "writer": 20}
        with mock.patch.object(tk, "lane_ids", return_value=lanes), mock.patch.object(m, "settings", return_value={"lanes": "every"}), \
                mock.patch.object(m, "unrun", return_value={}), mock.patch.object(m, "stopped", return_value=False), \
                mock.patch.object(m, "away_lanes", return_value={}), mock.patch.object(r.org, "FIELD_OF", {**FIELD_OF, "writer": "Voices"}):
            can, _ = r.wakeable(None)
        self.assertEqual(can, set(LANES))
        self.assertNotEqual(r.signer("app", can, set(), {}, "T-1", {"Voices": ["writer"], "Platform": ["ops"]}, FIELD_OF), "writer")

    def test_who_signs(self):
        def who(author, can=CAN, said=()):
            return r.signer(author, can, set(), {}, "T-1", LEADS, FIELD_OF, said)
        self.assertEqual(who("hub"), "ops")
        self.assertIn(who("ops"), {"game", "art"})   # never its own
        self.assertIn(who("app"), {"game", "art", "ops"})
        self.assertNotEqual(who("hub", said=["ops"]), "ops")
        self.assertIsNone(who("ops", {"ops", "docs"}))

    def test_any_of_several_conductors_signs(self):   # E-149
        two = {**LEADS, "Platform": ["ops", "docs"]}
        who = lambda author, asked=None, said=(), can=CAN | {"docs"}: r.signer(author, can, set(), asked or {}, "T-1", two, FIELD_OF, said)   # noqa: E731
        self.assertEqual({who("hub", {"ops": "2"}), who("hub", {"docs": "2"})}, {"ops", "docs"})   # whoever was asked longest ago
        self.assertEqual((who("ops"), who("docs")), ("docs", "ops"))   # never its own, and still its own Field's
        self.assertEqual(who("hub", said=["ops"]), "docs")
        self.assertEqual(who("hub", can={"docs", "game"}), "docs")


class Rounds(unittest.TestCase):
    def states(self, *notes, **o):
        w = row(*notes, **o)
        return w["state"], w["waits"]

    def test_the_way_to_ready(self):
        self.assertEqual(self.states(ASK), ("reviewing", ["docs", "story"]))
        self.assertEqual(self.states(ASK, YES[0]), ("reviewing", ["story"]))
        self.assertEqual(self.states(ASK, *YES), ("signing", []))
        self.assertEqual(self.states(ASK, *YES, SIGN), ("signing", ["ops"]))
        self.assertEqual(self.states(ASK, *YES, SIGN, SIGNED), ("ready", []))
        self.assertEqual(self.states(ASK, *YES, SIGN, note("ops", "**Not yet** -- the docs", 5))[0], "changes")
        self.assertEqual(self.states(ASK, YES[0], note("story", "**Changes needed** -- x", 3))[0], "changes")

    def test_a_new_head_or_a_new_round_starts_again(self):
        self.assertEqual(self.states(ASK, *YES, SIGN, SIGNED, prs=[pr(head="f" * 40)])[0], "reviewing")
        again = note("hub", r.review_note(["art", "audio"], ["DAEMONS@abc1234"]), 6)
        self.assertEqual(self.states(ASK, *YES, SIGN, SIGNED, again), ("reviewing", ["art", "audio"]))

    def test_handed_on_keeps_the_other_answer(self):
        on = note("hub", r.review_note(["art"], ["DAEMONS@abc1234"], instead="story"), 3)
        self.assertEqual(self.states(ASK, YES[0], on), ("reviewing", ["art"]))
        w = row(ASK, YES[0], on, note("art", "**Approve**", 4))
        self.assertEqual((w["state"], [x["lane"] for x in w["reviews"]]), ("signing", ["docs", "art"]))

    def test_a_flag_is_no_answer(self):
        flagged = note("ops", f"{tk.FLAGGED} it spends money", 5)
        self.assertEqual(row(ASK, *YES, SIGN, flagged)["state"], "signing")
        self.assertEqual(row(ASK, *YES, SIGN, flagged, note("ops", "**Ready to merge**", 6))["state"], "ready")

    def test_stuck(self):
        q = {"to": "docs", "answer": None, "at": "x"}
        wakes = [{"key": "question:T-1:docs:x"}] * 2
        self.assertFalse(r.stuck(q, "T-1", CAN, wakes[:1], 2, ()))
        self.assertTrue(r.stuck(q, "T-1", CAN, wakes, 2, ()))
        self.assertFalse(r.stuck(q, "T-1", CAN, wakes, 2, {"docs"}))   # it is at it now
        self.assertTrue(r.stuck({**q, "to": "app"}, "T-1", CAN, [], 2, ()))
        self.assertFalse(r.stuck({**q, "to": "user"}, "T-1", CAN, [], 2, ()))


class Merging(unittest.TestCase):
    def setUp(self):
        p = mock.patch.object(r, "link")   # Links has its tests
        p.start()
        self.addCleanup(p.stop)

    ALL = (ASK, *YES, SIGN, SIGNED)

    def test_only_what_is_whole(self):
        self.assertEqual(r.why_not(row(*self.ALL)), [])
        for w, said in ((row(*self.ALL[:-1]), "signing"), (row(*self.ALL, flag="docs: money"), "needs the user"), (row(*self.ALL, files=("CLAUDE.md",)), "needs the user"),
                        (row(*self.ALL, files=None), "needs the user"), (row(*self.ALL, prs=[pr(checks="none")]), "checks"), (row(*self.ALL, prs=[pr(checks="running")]), "checks"),
                        (row(*self.ALL, prs=[pr(mergeable="UNKNOWN")]), "cleanly"), (row(*self.ALL, prs=[pr(hand=True)]), "by hand")):
            self.assertIn(said, "; ".join(r.why_not(w)))
        one = note("hub", r.review_note(["docs"], ["DAEMONS@abc1234"]), 1)
        self.assertIn("fewer than 2", "; ".join(r.why_not(row(one, YES[0], SIGN, SIGNED))))
        self.assertIn("STOP", "; ".join(r.why_not(row(*self.ALL), lambda l: l == "hub")))

    def test_the_rules(self):
        for repo, f in (("DAEMONS", "tools/metronome_brief.md"), ("DAEMONS", "tools/metronome.py"), ("DAEMONS", "tools/reviews.py"), ("DAEMONS", "tools/tickets.py"), ("DAEMONS", "FRM/COMPANY.md"),
                        ("companion", "app/AGENTS.md"), ("companion", "CLAUDE.md"), ("eudaimonia", "src/door.ts"), ("DAEMONS", "tools/harness.py"), ("eudaimonia", "src/harness_walls.ts"), ("eudaimonia", "src/sandbox.ts"), ("praxis", ".github/workflows/test.yml"),
                        ("praxis", "tools/.claude/skills/x/SKILL.md"), ("companion", "app/.mcp.json")):
            self.assertEqual(r.rules_touched(repo, [f]), [f])
        for repo, f in (("DAEMONS", "docs/TODO.md"), ("DAEMONS", "FRM/R1C2F/plan.md"), ("companion", "tools/tickets.py"), ("eudaimonia", "web/ready.js")):
            self.assertEqual(r.rules_touched(repo, [f]), [])

    def test_checks(self):
        self.assertEqual([r.checks_of(x) for x in ([], [{"conclusion": "SUCCESS"}, {"state": "SUCCESS"}], [{"conclusion": "", "status": "IN_PROGRESS"}, {"conclusion": "SUCCESS"}],
                                                  [{"conclusion": "FAILURE"}, {"conclusion": "SUCCESS"}], [{"conclusion": "SUCCESS"}, {"conclusion": "SKIPPED"}])],
                         ["none", "passed", "running", "failed", "passed"])

    def run_turn(self, setting, act=True, notes=ALL, waiting=(), prs=None):
        calls, said, posted = [], [], []
        prs = prs or [pr()]

        def site(rm, base, path, body=None, timeout=30):
            if path == "/api/metronome":
                if setting is None:
                    raise SystemExit("away")
                return {"lanes": "desk", "tickets": [], "merge": setting}
            if path == "/api/ready":
                posted.append(body)
                return {}
            return {"talk": []}
        i = issue(*notes)
        with mock.patch.object(tk, "Redmine", side_effect=lambda l: l), mock.patch.object(tk, "lane_ids", return_value=LANES), mock.patch.object(tk, "site", side_effect=site), \
                mock.patch.object(tk, "find", return_value=({}, i)), mock.patch.object(tk, "waiting_questions", return_value=list(waiting)), mock.patch.object(r, "open_prs", return_value=prs), \
                mock.patch.object(r, "files_of", return_value=["a.py"]), mock.patch.object(r, "wakeable", return_value=(CAN, set())), mock.patch.object(r.org, "SIGNERS", LEADS), \
                mock.patch.object(r.org, "FIELD_OF", FIELD_OF), mock.patch.object(r, "gh", side_effect=lambda *a: calls.append(a) or ""), \
                mock.patch.object(tk, "update", side_effect=lambda rm, key, change, note: said.append((rm, note))), mock.patch("builtins.print"):
            r.turn(act, m.load_state(0))
        return calls, said, posted

    def test_merged_only_while_the_user_says_so(self):
        for setting in ("me", None, "AUTO", ""):
            calls, _, posted = self.run_turn(setting)
            self.assertEqual((calls, posted[0]["rows"][0]["auto"]), ([], []))
        calls, said, posted = self.run_turn("auto")
        self.assertEqual(calls, [("pr", "merge", pr()["url"], "--merge", "--match-head-commit", HEAD)])
        self.assertEqual((posted, said[0][0]), ([{"rows": []}], "ops"))
        self.assertEqual(self.run_turn("auto", act=False), ([], [], []))
        with mock.patch.object(m, "stopped", side_effect=lambda lane=None: lane is None):
            self.assertEqual(self.run_turn("auto")[0], [])

    def test_the_engine_first(self):
        game = pr(repo="engineGba", name="pokefirered-daemons", url="https://github.com/CodeMusic/pokefirered-daemons/pull/2")
        self.assertEqual([c[2] for c in self.run_turn("auto", prs=[pr(), game])[0]], [game["url"], pr()["url"]])

    def test_the_conductor_is_asked_once_and_not_over_a_conflict(self):
        _, said, posted = self.run_turn("auto", notes=self.ALL[:3])
        self.assertEqual([(a, tk.asks(n, LANES)["to"], tk.asks(n, LANES)["choices"]) for a, n in said], [("hub", ["ops"], tk.SIGN_CHOICES)])
        self.assertEqual(posted[0]["rows"][0]["waits"], ["ops"])
        self.assertEqual(self.run_turn("auto", notes=self.ALL[:4])[1], [])
        self.assertEqual(self.run_turn("auto", notes=self.ALL[:3], prs=[pr(mergeable="CONFLICTING")])[1], [])

    def test_a_harness_other_than_claude_signs_nothing(self):   # E-152
        house = {"ops": {"id": "provider-1"}}
        with mock.patch.object(m, "harnessed", return_value=house):
            _, said, _ = self.run_turn("auto", notes=self.ALL[:3])
            self.assertNotIn("ops", tk.asks(said[0][1], LANES)["to"])
            _, said, _ = self.run_turn("auto", notes=self.ALL[:4])   # one asked already, before its harness was changed
            self.assertEqual((len(said), "ops" in tk.asks(said[0][1], LANES)["to"]), (1, False))

    def test_a_stuck_review_is_handed_on_in_its_authors_name(self):
        ask = note("hub", r.review_note(["docs", "app"], ["DAEMONS@abc1234"], ["https://github.com/CodeMusic/DAEMONS/pull/1"]), 1)
        i = issue(ask, YES[0])
        q = next(q for q in tk.questions(i, BY_USER, LANES) if q["to"] == "app")
        _, said, _ = self.run_turn("me", notes=(ask, YES[0]), waiting=[("T-1", i, q)])
        self.assertEqual(len(said), 1)
        self.assertEqual(said[0][0], "hub")
        self.assertNotIn(tk.asks(said[0][1], LANES)["to"][0], ("app", "docs", "hub", "ops"))
        self.assertIn("In place of: app.", said[0][1])
        self.assertIn("pull/1", said[0][1])


if __name__ == "__main__":
    unittest.main()
