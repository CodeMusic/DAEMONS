#!/usr/bin/env python3
"""python3 tools/test_harness.py -- E-152: a job as another harness's run is given it, its start, and its beat. No PRAXIS, no site, no model."""
import contextlib
import io
import json
import os
import sys
import tempfile
import time
import types
import unittest
from pathlib import Path
from unittest import mock

os.environ["DAEMONS_ORG"] = "first"   # the org as first named, never the site's
sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness as h  # noqa: E402
import metronome as m  # noqa: E402
import reviews  # noqa: E402
import testhome  # noqa: E402
import tickets as tk  # noqa: E402


def setUpModule():
    """A home of its own (T-910) and no key (T-909) while this file's tests run, and only then: a call that is not
    mocked fails here, and never reaches PRAXIS. Test files share one process and are all imported before any runs,
    so a home or a key set at import (as $REDMINE_ENV before tickets was first imported) would be every file's."""
    testhome.isolate()
    for blank in (mock.patch.object(tk, "ENV", Path(os.devnull)), mock.patch.dict(os.environ, {"REDMINE_ENV": os.devnull})):
        blank.start()
        unittest.addModuleCleanup(blank.stop)


class NoKey(unittest.TestCase):
    def test_it_has_no_key_while_its_tests_run(self):
        self.assertEqual((tk.ENV, os.environ["REDMINE_ENV"]), (Path(os.devnull), os.devnull))


LANES = {"docs": 1, "hub": 2, "ops": 3}
BY_USER = {u: l for l, u in LANES.items()}
ROW = {"id": "provider-1", "name": "House", "kind": "lmstudio", "url": "http://localhost:1234/v1", "model": "small", "code": True, "most": 0,
       "price": None, "tested": "2026-12-21T10:00:00Z", "out": False, "runs": True, "why": "", "costs": False, "left": 0}


def note(lane, text, at):
    return {"user": {"id": LANES.get(lane, 99), "name": lane}, "created_on": f"2026-12-21T{at:02}:00:00Z", "notes": text}


def issue(*notes):
    return {"id": 1, "subject": "E-9 Adding takes away", "status": {"name": "Awaiting Feedback"}, "description": "It should say 3.", "journals": list(notes),
            "custom_fields": [{"name": "Ticket", "value": "E-9"}, {"name": "Where", "value": "src/add.ts"}, {"name": "Commits", "value": "x"}]}


def job(i, kind="question", lane="hub"):
    q = next(iter(tk.questions(i, BY_USER, LANES)), None)
    c = {"lane": lane, "ticket": "E-9", "kind": kind, "key": m.question_key("E-9", q) if q else "ready:E-9:R1C2F", "engine": False}
    return h.job(c, i, BY_USER, LANES, ROW, "before", "")


class Job(unittest.TestCase):
    def test_a_question(self):
        j = job(issue(note("user", "Mind the zero.", 1), note("docs", "**Requesting Feedback From: @lane-hub**\nWhich one?\n\nChoices:\n- A\n- B", 2)))
        self.assertEqual((j["asked"]["kind"], j["asked"]["from"], j["asked"]["choices"], j["asked"]["prs"]), ("question", "docs", ["A", "B"], []))
        self.assertIn("Which one?", j["asked"]["words"])
        self.assertEqual([n["by"] for n in j["notes"]], ["the user", "channel docs"])
        self.assertEqual((j["title"], j["fields"], j["description"]), ("Adding takes away", {"Where": "src/add.ts"}, "It should say 3."))
        self.assertEqual(sorted(j["harness"]), ["code", "id", "kind", "model", "most", "name", "price", "tested", "url"])
        json.dumps(j)

    def test_a_review_names_its_pull_requests(self):
        url = "https://github.com/CodeMusic/daemons-eudaimonia/pull/3"
        j = job(issue(note("docs", reviews.review_note(["hub", "ops"], ["eudaimonia@abc1234"], [url]), 1)))
        self.assertEqual((j["asked"]["kind"], j["asked"]["choices"], j["asked"]["prs"]), ("review", tk.REVIEW_CHOICES, [url]))

    def test_answered_since_or_not_asked(self):
        asked = note("docs", "**Requesting Feedback From: @lane-hub**\nWhich one?", 1)
        with self.assertRaises(SystemExit):
            job(issue(asked, note("hub", "A", 2)))
        self.assertIsNone(job(issue(), "ready")["asked"])


class Runs(unittest.TestCase):
    C = {"lane": "hub", "ticket": "E-9", "kind": "ready", "key": "k", "engine": False, "run": "r1"}

    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        m.write(m.kept("hub"), {"at": time.time() - 60, **self.C, "harness": "provider-1"})
        for p in (mock.patch.dict(os.environ, EUDAIMONIA_ROOT=str(self.dir)), mock.patch.object(h, "job_for", return_value={"ticket": "E-9"})):
            p.start()
            self.addCleanup(p.stop)

    def bind(self, does):
        (self.dir / "bindEudaimonia.sh").write_text(f"#!/bin/bash\n{does}\n")

    def test_it_is_left_going_with_its_job(self):
        self.bind('cp "$3" got; echo "$1 $2" > how; sleep 5')
        t = time.time()
        self.assertIsNone(h.start(self.C, ROW, wait=1))
        self.assertLess(time.time() - t, 4)
        self.assertEqual((json.loads((self.dir / "got").read_text()), (self.dir / "how").read_text()), ({"ticket": "E-9"}, "harness --job\n"))
        self.assertEqual((m.HOME / "metronome" / "jobs" / "hub.json").stat().st_mode & 0o777, 0o600)

    def test_one_that_could_not_start_says_so(self):
        self.assertIn("daemons-eudaimonia is not at", h.start(self.C, ROW))
        self.bind("exit 69")
        self.assertIn("ended at once with 69", h.start(self.C, ROW))
        m.kept("hub").unlink()   # it began, and let its own lock go
        self.assertIsNone(h.start(self.C, ROW))
        h.job_for.side_effect = SystemExit("E-9: 0 tickets in PRAXIS carry this id")
        self.assertIn("0 tickets", h.start(self.C, ROW))

    def beat(self, harness="provider-1", came="site", workers=None, run="r1"):
        out = io.StringIO()
        with mock.patch.object(h.org, "refresh", return_value=came), mock.patch.dict(h.org.HARNESSES, {"provider-1": ROW}, clear=True), \
                mock.patch.dict(h.org.WORKERS, {"hub": "provider-1"} if workers is None else workers, clear=True), contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            h.beat(types.SimpleNamespace(lane="hub", harness=harness, run=run))
        return json.loads(out.getvalue())

    def test_a_beat_keeps_the_lock_and_says_the_harness_as_it_is_now(self):
        self.assertEqual(self.beat(), ROW)
        self.assertGreater(m.read(m.kept("hub"), {})["at"], time.time() - 5)
        self.assertIsNone(self.beat(came="kept"))            # EUDAIMONIA away: it goes on with what it knew
        self.assertEqual(self.beat(workers={"hub": "claude"})["tested"], "")   # the channel was given to another

    def test_stop_and_a_lock_that_is_not_its_own(self):
        def code(**o):
            with self.assertRaises(SystemExit) as e:
                self.beat(**o)
            return e.exception.code
        self.assertEqual(code(harness="provider-2"), 5)
        self.assertEqual(code(run="r0"), 5)                    # the same harness, woken again since
        lock = m.read(m.kept("hub"), None)
        m.write(m.kept("hub"), {**lock, "at": time.time() - m.STALE})
        self.assertEqual(code(), 5)                            # the Mac slept: it is not taken up again
        self.assertEqual(m.read(m.kept("hub"), None)["at"] < time.time() - 60, True)
        m.write(m.kept("hub"), lock)
        (m.HOME / "STOP-hub").write_text("")
        self.addCleanup((m.HOME / "STOP-hub").unlink)
        self.assertEqual(code(), 4)

    def test_a_run_lets_go_of_its_own_lock_and_no_other(self):
        go = lambda run: m.release(types.SimpleNamespace(lane="hub", not_started=False, run=run))   # noqa: E731
        with contextlib.redirect_stdout(io.StringIO()):
            go("r0")
            self.assertTrue(m.kept("hub").exists())
            go("r1")
        self.assertFalse(m.kept("hub").exists())


if __name__ == "__main__":
    unittest.main()
