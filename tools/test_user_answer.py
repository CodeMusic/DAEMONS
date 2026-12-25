#!/usr/bin/env python3
"""python3 tools/test_user_answer.py -- T-902: the user's answer, given in a session, written down so it counts as
theirs. On fixtures: no PRAXIS, no network."""
import argparse
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import testhome  # noqa: E402
import tickets as tk  # noqa: E402


def setUpModule():
    """No key while this file's tests run, and only then (T-909, testhome): a call that is not mocked fails here, and
    never reaches PRAXIS."""
    testhome.environ(REDMINE_ENV=os.devnull)


class NoKey(unittest.TestCase):
    def test_it_has_no_key_while_its_tests_run(self):
        self.assertEqual((tk.ENV, os.environ["REDMINE_ENV"]), (Path(os.devnull), os.devnull))


LANES = {"ops": 16, "hub": 12, "game": 9}
BY_USER = {u: l for l, u in LANES.items()}
SESSIONS = {"id": 5, "login": "claude-sessions", "firstname": "Claude", "lastname": "sessions"}
STATUSES = {"In progress": 2, "Awaiting Feedback": 7, "Code Review": 9}
SESSION = "0123abcd-0000-4000-8000-000000000000"


def note(user, text, at):
    uid, name = (LANES[user], f"Lane {user}") if user in LANES else (SESSIONS["id"], "Claude sessions")
    return {"user": {"id": uid, "name": name}, "created_on": f"2026-12-{at:02}T10:00:00Z", "notes": text}


def ask(lane, words, choices=(), at=9):
    return note(lane, "**Requesting Feedback From: @admin**\n" + words
                + ("\n\nChoices:\n" + "\n".join(f"- {c}" for c in choices) if choices else ""), at)


CRASHES = ask("ops", "Where should crash reports come from first? Nothing fetches them today.",
              ["The app's own reporter: it sends a crash to the hub at next launch, no Apple key", "App Store Connect", "Both"])
HOW_FAR = ask("ops", "How far may an agent go alone with a crash's fix?",
              ["Stop at a pull request two lanes approved; I merge and upload", "Merge once two lanes approve"])


def issue(*notes, status="Awaiting Feedback"):
    return {"id": 441, "subject": "C-441 Crashes", "status": {"name": status}, "journals": list(notes),
            "custom_fields": [{"name": "Ticket", "value": "C-441"}]}


class Fake:
    """The sessions' account, as PRAXIS answers it."""
    def __init__(self, who=SESSIONS):
        self.who = who

    def call(self, method, path, body=None):
        assert (method, path) == ("GET", "/users/current.json"), (method, path)
        return {"user": self.who}


def args(*choice, text="", how="choice", lane="ops", dry_run=False):
    return argparse.Namespace(choice=list(choice), text=text, how=how, lane=lane, dry_run=dry_run, user=True)


class Run:
    """user_answer() with the tracker mocked: what it wrote, with which account, and what it said."""
    def __init__(self, i, a, env=None, sessions=None, home=None):
        self.i, self.a, self.wrote, self.out = i, a, [], io.StringIO()
        self.env = {"CLAUDE_CODE_SESSION_ID": SESSION, "DAEMONS_HOME": home or tempfile.mkdtemp(), **(env or {})}
        self.sessions = sessions or Fake()

    def __call__(self):
        with mock.patch.object(tk, "lane_ids", return_value=LANES), redirect_stdout(self.out), \
                mock.patch.object(tk, "update", side_effect=lambda rm, key, change, n: self.wrote.append((rm, key, change, n))):
            tk.user_answer(object(), self.a, "C-441", self.i, STATUSES, env=self.env, sessions=self.sessions, day="2026-12-21")
        return self


class Gist(unittest.TestCase):
    def test_the_question_it_asks(self):
        self.assertEqual(tk.gist("Where should crash reports come from first? Nothing fetches them today."),
                         "Where should crash reports come from first?")
        self.assertEqual(tk.gist("GAME CORNER is to be renamed. It stands 16 times. What is it called? Or your own."),
                         "GAME CORNER is to be renamed. What is it called?")   # too short alone: its first sentence too
        self.assertEqual(tk.gist("Which should be renamed"), "Which should be renamed")
        self.assertLessEqual(len(tk.gist("Why " + "very " * 60 + "long?")), 140)

    def test_the_choice_as_the_question_wrote_it(self):
        choices = ["Stop at a pull request two lanes approved; I merge and upload", "Merge once two lanes approve"]
        self.assertEqual(tk.taken("Stop at a pull request", choices), choices[0])   # the start of only one
        self.assertEqual(tk.taken("merge once two lanes approve.", choices), choices[1])
        self.assertEqual(tk.taken("DAEMICOM", choices), "DAEMICOM")   # their own words
        self.assertEqual(tk.taken("Keep", ["Keep all", "Keep two"]), "Keep")   # the start of two: as they said it


class Writes(unittest.TestCase):
    def test_one_question_one_choice_and_it_moves_on(self):
        r = Run(issue(HOW_FAR), args("Stop at a pull request", text="Merging is mine."))()
        [(rm, key, change, n)] = r.wrote
        self.assertIs(rm, r.sessions)   # the sessions' account, never the channel's
        self.assertEqual(change, {"status_id": STATUSES["In progress"]})
        self.assertEqual(n, "**The user's answer** (*the user, 2026-12-21, by multiple choice in a Claude session; recorded by "
                            "channel ops, session 0123abcd*): **Stop at a pull request two lanes approved; I merge and upload** "
                            "-- Merging is mine.")

    def test_several_questions_one_note_for_all(self):
        r = Run(issue(CRASHES, HOW_FAR), args("The app's own reporter", "Stop at a pull request"))()
        n = r.wrote[0][3]
        self.assertIn("\n1. asked by ops, 2026-12-09: Where should crash reports come from first? **The app's own reporter: "
                      "it sends a crash to the hub at next launch, no Apple key**", n)
        self.assertIn("\n2. asked by ops, 2026-12-09: How far may an agent go alone with a crash's fix? **Stop at a pull "
                      "request two lanes approved; I merge and upload**", n)

    def test_it_counts_as_the_users_and_not_a_channels(self):
        i = issue(CRASHES, HOW_FAR, note("ops", "**Requesting Feedback From: @lane-hub**\nWhich port?", 10))
        r = Run(i, args("Both", "Merge once two lanes approve", how="words"))()
        self.assertEqual(r.wrote[0][2], {}, "a channel's question still waits, so it stays")
        self.assertIn("still waits on lane hub", r.out.getvalue())
        i["journals"].append(note("sessions", r.wrote[0][3], 21))
        qs = {q["to"]: q for q in tk.questions(i, BY_USER, LANES) if q["to"] == "hub"}
        self.assertTrue(all(q["answer"] for q in tk.questions(i, BY_USER, LANES) if q["to"] == "user"))
        self.assertIsNone(qs["hub"]["answer"], "the user's answer is no channel's")
        self.assertIn("in their own words in a Claude session", r.wrote[0][3])

    def test_past_awaiting_feedback_it_stays_where_it_is(self):
        r = Run(issue(HOW_FAR, status="Code Review"), args("Merge once two lanes approve"))()
        self.assertEqual(r.wrote[0][2], {})
        self.assertIn("stays Code Review", r.out.getvalue())

    def test_a_dry_run_writes_nothing(self):
        r = Run(issue(HOW_FAR), args("Merge once", dry_run=True))()
        self.assertEqual(r.wrote, [])
        self.assertIn("would write the user's answer", r.out.getvalue())
        self.assertIn("**Merge once two lanes approve**", r.out.getvalue())


class Refuses(unittest.TestCase):
    def refused(self, run, says):
        with self.assertRaises(SystemExit) as e:
            run()
        self.assertIn(says, str(e.exception))
        self.assertEqual(run.wrote, [])

    def test_outside_a_session(self):
        r = Run(issue(HOW_FAR), args("Merge once"))
        del r.env["CLAUDE_CODE_SESSION_ID"]
        self.refused(r, "no CLAUDE_CODE_SESSION_ID")

    def test_a_session_nobody_is_at(self):
        self.refused(Run(issue(HOW_FAR), args("Merge once"), env={"CLAUDE_CODE_SESSION_ATTENDED": "0"}), "nobody is at")

    def test_a_session_the_metronome_woke(self):
        home = tempfile.mkdtemp()
        (Path(home) / "metronome").mkdir()
        (Path(home) / "metronome" / "ops.json").write_text("{}")
        self.refused(Run(issue(HOW_FAR), args("Merge once"), home=home), "THE METRONOME woke channel ops")

    def test_a_scheduled_run(self):
        self.refused(Run(issue(HOW_FAR), args("Merge once"), env={"CLAUDE_CODE_SESSION_ATTENDED": "1",
                                                                  "CLAUDE_CODE_HOST_SCHEDULED_RUN": "1"}), "nobody is at")

    def test_a_session_woken_as_another_channel(self):
        home = tempfile.mkdtemp()
        (Path(home) / "metronome").mkdir()
        (Path(home) / "metronome" / "hub.json").write_text(json.dumps({"lane": "hub", "session": SESSION}))
        self.refused(Run(issue(HOW_FAR), args("Merge once"), home=home), "woke this session as channel hub")

    def test_another_sessions_lock_is_not_this_ones(self):
        home = tempfile.mkdtemp()
        (Path(home) / "metronome").mkdir()
        (Path(home) / "metronome" / "hub.json").write_text(json.dumps({"lane": "hub", "session": "someone-else"}))
        (Path(home) / "metronome" / "state.json").write_text("[]")
        self.assertEqual(len(Run(issue(HOW_FAR), args("Merge once"), home=home)().wrote), 1)

    def test_without_saying_how(self):
        self.refused(Run(issue(HOW_FAR), args("Merge once", how=None)), "say how they gave it")

    def test_when_nothing_waits_on_the_user(self):
        answered = note("sessions", "**The user's answer** (*the user, 2026-12-10, on THE DASHBOARD*): **Both**", 10)
        self.refused(Run(issue(CRASHES, answered), args("Both")), "no question here waits on the user")
        self.refused(Run(issue(note("ops", "**Requesting Feedback From: @lane-hub**\nWhich?", 9)), args("x")),
                     "no question here waits on the user")

    def test_an_answer_for_each_question(self):
        self.refused(Run(issue(CRASHES, HOW_FAR), args("Both")), "give one --choice for each")
        self.refused(Run(issue(CRASHES, HOW_FAR), args(text="all of it")), "give one --choice for each")
        self.refused(Run(issue(HOW_FAR), args("one", "two")), "one question waits on the user")
        self.refused(Run(issue(HOW_FAR), args()), "--text, --choice, or both")

    def test_a_sessions_key_that_is_a_channels(self):
        lane = {"id": 16, "login": "lane-ops", "firstname": "Lane", "lastname": "ops"}
        self.refused(Run(issue(HOW_FAR), args("Merge once"), sessions=Fake(lane)), "is a channel's")


if __name__ == "__main__":
    unittest.main()
