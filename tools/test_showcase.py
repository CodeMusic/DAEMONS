#!/usr/bin/env python3
"""Tests for the ShowCase (T-930): which finished tickets each channel presents, and which are only listed."""
import contextlib
import datetime
import io
import json
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import demopage  # noqa: E402
import showcase as s  # noqa: E402
import testhome  # noqa: E402
import tickets as tk  # noqa: E402


def setUpModule():
    testhome.isolate()   # a home of its own, only while this file's tests run (T-910)
    testhome.environ(DAEMONS_ORG="first")   # the org as first named, never the site's (T-911)


def f(ticket, lead="game", estimate="", title=None):
    return {"ticket": ticket, "title": title or ticket, "lead": lead, "estimate": estimate}


class Chosen(unittest.TestCase):
    def test_two_a_channel_pictures_first(self):
        shown, also = s.chosen([f("T-1"), f("T-2"), f("T-3"), f("E-9", "hub")], {"T-3"})
        self.assertEqual([x["ticket"] for x in shown], ["T-3", "T-1", "E-9"])
        self.assertEqual([x["ticket"] for x in also], ["T-2"])

    def test_then_the_larger_estimate(self):
        shown, _ = s.chosen([f("T-1", estimate="2"), f("T-2", estimate="13"), f("T-3", estimate="5")], set())
        self.assertEqual([x["ticket"] for x in shown], ["T-2", "T-3"])

    def test_a_tie_goes_by_ticket_order(self):          # Review Focus 5
        every = [f("C-4"), f("T-30"), f("T-4"), f("E-1")]
        self.assertEqual([x["ticket"] for x in s.chosen(every, set())[0]], ["T-4", "T-30"])
        self.assertEqual(s.chosen(every, set()), s.chosen(list(reversed(every)), set()))

    def test_no_channel_is_only_listed(self):
        shown, also = s.chosen([f("T-1", lead=None)], {"T-1"})
        self.assertEqual((shown, [x["ticket"] for x in also]), ([], ["T-1"]))

    def test_an_estimate_that_is_no_number_counts_as_none(self):
        shown, _ = s.chosen([f("T-1", estimate="?"), f("T-2", estimate="1"), f("T-3")], set())
        self.assertEqual([x["ticket"] for x in shown], ["T-2", "T-1"])

    def test_a_key_with_no_letter_sorts_last(self):
        every = [f("X-1"), f("12"), f("odd"), f(""), f("B-9"), f("T-2")]
        self.assertEqual([x["ticket"] for x in sorted(every, key=s.order)],
                         ["T-2", "B-9", "odd", "", "X-1", "12"])

    def test_a_showcases_own_title(self):
        self.assertEqual(s.SUBJECT.match("ShowCase R2C1F: what the cycle finished").group(1), "R2C1F")
        self.assertEqual(s.SUBJECT.match("ShowCase R3L: what").group(1), "R3L")
        self.assertIsNone(s.SUBJECT.match("The ShowCase page"))


class Listing(unittest.TestCase):
    def test_what_is_presented_and_what_is_also_finished(self):
        demo = types.ModuleType("demoaudio")   # a stand-in: the real one needs numpy and the companion
        demo.features = lambda cy: [f("T-1"), f("T-2"), f("T-3"), f("C-5", "docs"), f("E-9", None)]
        demo.pictures = lambda ticket: ["a.png"] if ticket in ("T-3", "C-5") else []
        demo.daemon_of = lambda lane: None if lane == "docs" else ("NAME", 1)
        with mock.patch.dict(sys.modules, {"demoaudio": demo}):
            got = s.listing({"name": "R2C1F"})
        self.assertEqual(got, {"cycle": "R2C1F", "presented": ["T-3", "T-1"], "also": [
            {"ticket": "T-2", "title": "T-2", "lane": "game"},
            {"ticket": "C-5", "title": "C-5", "lane": "docs"},   # its channel has no daemon: listed, still its own
            {"ticket": "E-9", "title": "E-9", "lane": None}]})


class Fake:
    """issues by project; versions by project; in_version by version id."""
    def __init__(self, issues=(), versions=("R2C1F", "R2C2F"), done=2, statuses=None):
        self._issues, self._versions = list(issues), versions
        self._held = ["Done"] * done if statuses is None else statuses   # what version 1's tickets are
    def issues(self, ident): return self._issues if ident == "daemons" else []
    def versions(self, ident): return {n: k for k, n in enumerate(self._versions, 1)}
    def in_version(self, vid): return [issue(f"T-{n}", st) for n, st in enumerate(self._held, 1)] if vid == 1 else []
    def statuses(self): return {"Ready for Development": 7}


def issue(key, status="Backlog", version=None, lane="game", title=None):
    return {"id": int(key[2:]), "subject": f"{key} {title or 'about it'}", "status": {"name": status},
            "assigned_to": {"name": f"Lane {lane}"}, "fixed_version": {"name": version} if version else None,
            "custom_fields": [{"name": "Ticket", "value": key}]}


DAY = datetime.date(2027, 1, 4)                         # R2C2F's first day; R2C1F ended the day before
CONDUCTORS = {"Worlds": ["game"], "Companions": ["app"], "Platform": ["ops"], "Voices": ["writer"]}
FIELDS = {"Worlds": ["game", "story"], "Companions": ["app"], "Platform": ["hub", "ops"], "Voices": ["writer"]}


class Org(unittest.TestCase):
    """The org as these tests have it, and no cycle with a page."""
    def setUp(self):
        for where, name, value in ((s.org, "FIELDS", FIELDS), (s.org, "SIGNERS", CONDUCTORS), (s.org, "WORKERS", {}),
                                   (s, "has_page", lambda cy: False)):
            p = mock.patch.object(where, name, value)
            p.start()
            self.addCleanup(p.stop)


class Turn(Org):
    def test_the_first_cycle_has_none_before_it(self):
        self.assertIsNone(s.previous(tk.frm_named("R1C1F")))
        self.assertEqual(s.previous(tk.frm_named("R2C2F"))["name"], "R2C1F")

    def test_conductors_claude_works_and_never_writer(self):
        self.assertEqual(s.makers(FIELDS, CONDUCTORS, {"app": "openrouter"}), ["game", "ops"])

    def test_only_a_channel_the_metronome_wakes(self):
        self.assertEqual(s.makers(FIELDS, CONDUCTORS, {}, "desk"), ["game", "ops"])   # app is no desk channel
        for mode in ("every", "manual"):
            self.assertEqual(s.makers(FIELDS, CONDUCTORS, {}, mode), ["game", "app", "ops"], mode)

    def test_never_made_first_then_longest_ago(self):
        self.assertEqual(s.turn(["game", "app", "ops"], []), "game")
        self.assertEqual(s.turn(["game", "app", "ops"], ["game"]), "app")
        self.assertEqual(s.turn(["game", "app", "ops"], ["game", "app", "ops", "game"]), "app")
        self.assertIsNone(s.turn([], ["game"]))


class Due(Org):
    def test_owed(self):
        d = s.due(DAY, Fake())
        self.assertEqual((d["cycle"], d["into"], d["do"], d["maker"]), ("R2C1F", "R2C2F", "open", "game"))

    def test_no_old_cycle_is_backfilled(self):
        d = s.due(datetime.date(2026, 12, 28), Fake(versions=("R1C3H", "R2C1F")))   # R2C1F running, R1C3H owed
        self.assertEqual((d["do"], d["cycle"]), (None, "R1C3H"))
        self.assertIn("R2C1F", d["why"])

    def test_the_page_is_there(self):
        with mock.patch.object(s, "has_page", lambda cy: True):
            self.assertIsNone(s.due(DAY, Fake())["do"])

    def test_one_ticket_a_cycle_even_a_cancelled_one(self):
        for status in ("In progress", "Done", "Cancelled"):
            had = issue("T-940", status, "R2C2F", title="ShowCase R2C1F: what the cycle finished")
            d = s.due(DAY, Fake([had]))
            self.assertEqual((d["do"], d["ticket"]), (None, "T-940"), status)

    def test_opened_but_never_made_ready(self):          # Review Focus 2
        had = issue("T-940", "Backlog", None, title="ShowCase R2C1F: what the cycle finished")
        d = s.due(DAY, Fake([had]))
        self.assertEqual((d["do"], d["ticket"]), ("ready", "T-940"))
        with mock.patch.object(s.tk, "new_ticket") as new, mock.patch.object(s.tk, "update") as update:
            self.assertEqual(s.act(d, Fake([had])), "T-940")
        new.assert_not_called()
        self.assertEqual(update.call_args[0][1:3], ("T-940", {"status_id": 7, "fixed_version_id": 2}))

    def test_opened_but_the_running_cycle_is_not_in_the_tracker(self):   # Review Focus 1 and 2
        had = issue("T-940", "Backlog", None, title="ShowCase R2C1F: what the cycle finished")
        d = s.due(DAY, Fake([had], versions=("R2C1F",)))
        self.assertEqual((d["do"], d["ticket"]), (None, "T-940"))
        self.assertIn("R2C2F", d["why"])

    def test_the_running_cycle_is_not_in_the_tracker(self):   # Review Focus 1
        d = s.due(DAY, Fake(versions=("R2C1F",)))
        self.assertIsNone(d["do"]); self.assertIn("R2C2F", d["why"])

    def test_nothing_was_finished(self):                  # Review Focus 3
        self.assertIsNone(s.due(DAY, Fake(done=0))["do"])

    def test_open_and_cancelled_tickets_are_not_finished(self):   # Review Focus 3
        self.assertIsNone(s.due(DAY, Fake(statuses=["In progress", "Cancelled"]))["do"])

    def test_an_earlier_showcase_is_not_a_finished_feature(self):   # Review Focus 3
        rm = Fake(done=1)
        rm.in_version = lambda vid: [issue("T-900", "Done", title="ShowCase R1C3H: what the cycle finished")] if vid == 1 else []
        self.assertIsNone(s.due(DAY, rm)["do"])

    def test_no_conductor_known(self):                    # Review Focus 4
        with mock.patch.object(s.org, "SIGNERS", {}):
            d = s.due(DAY, Fake())
        self.assertIsNone(d["do"]); self.assertIn("Conductor", d["why"])

    def test_the_turn_reads_earlier_tickets(self):
        had = issue("T-900", "Done", "R2C1F", lane="game", title="ShowCase R1C3H: what the cycle finished")
        self.assertEqual(s.due(DAY, Fake([had]))["maker"], "app")

    def test_on_desk_channels_only_the_turn_passes_app_by(self):
        had = issue("T-900", "Done", "R2C1F", lane="game", title="ShowCase R1C3H: what the cycle finished")
        self.assertEqual(s.due(DAY, Fake([had]), mode="desk")["maker"], "ops")

    def test_a_cancelled_showcase_counts_as_its_channels_turn(self):   # skipped, not handed on to it again
        had = issue("T-900", "Cancelled", "R2C1F", lane="game", title="ShowCase R1C3H: what the cycle finished")
        self.assertEqual(s.due(DAY, Fake([had]))["maker"], "app")

    def test_an_issue_with_no_ticket_field(self):
        bare = {**issue("T-900", "Done", title="ShowCase R2C1F: what the cycle finished"), "custom_fields": []}
        d = s.due(DAY, Fake([bare]))                  # never the ShowCase's ticket
        self.assertEqual((d["do"], d["ticket"]), ("open", None))
        rm = Fake(done=1)
        rm.in_version = lambda vid: [bare] if vid == 1 else []
        self.assertIsNone(s.due(DAY, rm)["do"])       # nor finished work to show

    def test_the_command_takes_the_schedulers_setting(self):
        for settings, mode in (({"lanes": "every"}, "every"), ({}, "desk")):
            said = io.StringIO()
            with mock.patch.object(s.org, "refresh"), mock.patch.object(s.tk, "Redmine"), \
                    mock.patch.object(s.metronome, "settings", return_value=settings), \
                    mock.patch.object(s, "due", return_value={"cycle": "R2C1F", "into": "R2C2F", "do": None, "why": "w"}) as due, \
                    contextlib.redirect_stdout(said):
                s.due_command(False)
            self.assertEqual(due.call_args[0][2], mode)
            self.assertIn(mode, said.getvalue().splitlines()[0])


class Act(Org):
    def test_opened_for_the_maker_and_made_ready_in_the_running_cycle(self):
        with mock.patch.object(s.tk, "new_ticket", return_value="T-941") as new, mock.patch.object(s.tk, "update") as update:
            self.assertEqual(s.act(s.due(DAY, Fake()), Fake()), "T-941")
        a = new.call_args[0][0]
        self.assertEqual((a.lane, a.project, a.to, a.estimate), ("ops", "daemons", "game", "5"))
        self.assertTrue(s.SUBJECT.match(a.title)); self.assertNotIn("\n", a.body)
        written = tk.subject_of(f"**{a.title}** (*{a.source}*): {a.body}", "T-941")   # as new_ticket writes it:
        self.assertTrue(s.SUBJECT.match(s.title_of(issue("T-941", title=written[6:]))))   # the next day's due finds it
        key, change = update.call_args[0][1], update.call_args[0][2]
        self.assertEqual((key, change), ("T-941", {"status_id": 7, "fixed_version_id": 2}))

    def test_nothing_is_opened_that_cannot_be_made_ready(self):
        d = s.due(DAY, Fake())
        with mock.patch.object(s.tk, "new_ticket") as new, mock.patch.object(s.tk, "update") as update:
            with self.assertRaises(KeyError):           # the running cycle's version is gone: act fails before it opens
                s.act(d, Fake(versions=("R2C1F",)))
        new.assert_not_called(); update.assert_not_called()

    def test_nothing_owed_does_nothing(self):
        with mock.patch.object(s.tk, "new_ticket") as new:
            self.assertIsNone(s.act({"do": None}, Fake()))
        new.assert_not_called()


class Page(unittest.TestCase):
    def test_a_latent_cycle_has_its_folder(self):
        self.assertEqual(demopage.folder({"name": "R3L", "kind": "Latent"}).name, "R3L Latent")
        self.assertEqual(demopage.folder(tk.frm_named("R2C3H")).name, "R2C3H Horizon")

    def test_what_was_also_finished_is_listed(self):
        cy = tk.frm_named("R2C1F")
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(demopage, "FRM", Path(tmp) / "FRM"), mock.patch.object(demopage, "ROOT", Path(tmp)):
            demopage.folder(cy).mkdir(parents=True)
            (demopage.folder(cy) / "showcase.json").write_text(json.dumps({"cycle": "R2C1F", "presented": [], "also": [
                {"ticket": "E-70", "title": "THE MACHINES", "lane": None}, {"ticket": "T-822", "title": "Two dreams <b>", "lane": "game"}]}))
            html = demopage.demo(cy, [], demopage.from_folder)
        self.assertIn("Also finished", html); self.assertIn("Two dreams &lt;b&gt;", html)
        self.assertIn(f'href="{demopage.SITE}T-822"', html); self.assertIn("E-70", html)
        self.assertIn("<h3>No channel</h3>", html)
        self.assertLess(html.index("<h3>game</h3>"), html.index("<h3>No channel</h3>"))

    def built(self, listed, fs=()):
        """R2C1F's page with showcase.json holding `listed` (text as it is, else as JSON; None: no file), and stderr."""
        cy, said = tk.frm_named("R2C1F"), io.StringIO()
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(demopage, "FRM", Path(tmp) / "FRM"), mock.patch.object(demopage, "ROOT", Path(tmp)):
            demopage.folder(cy).mkdir(parents=True)
            if listed is not None:
                (demopage.folder(cy) / "showcase.json").write_text(listed if isinstance(listed, str) else json.dumps(listed))
            with contextlib.redirect_stderr(said):
                return demopage.demo(cy, list(fs), demopage.from_folder), said.getvalue()

    def test_a_presented_ticket_is_not_also_listed(self):
        feature = {"tickets": ["T-822"], "name": "two dreams", "feature": "Two dreams", "lead": "NAME", "lane": "game",
                   "with": [], "shows": [], "lines": [], "audio": "T-822.mp3"}
        shown = {"ticket": "T-822", "title": "Two dreams", "lane": "game"}
        other = {"ticket": "E-70", "title": "THE MACHINES", "lane": "hub"}
        html = self.built({"also": [shown, other]}, [feature])[0]
        listed = html.split('<section class="also"')[1]
        self.assertIn("E-70", listed); self.assertNotIn("T-822", listed); self.assertNotIn("<h3>game</h3>", listed)
        self.assertNotIn("Also finished", self.built({"also": [shown]}, [feature])[0])

    def test_a_bad_entry_is_skipped(self):
        html, said = self.built({"also": ["T-1", None, {"title": "no ticket"}, {"ticket": "T-2"},
                                          {"ticket": 3, "title": "a number"}, {"ticket": "E-70", "title": "THE MACHINES"}]})
        listed = html.split('<section class="also"')[1]
        self.assertIn("<h3>No channel</h3>", listed); self.assertIn("E-70", listed)
        self.assertEqual((listed.count("<li>"), said), (1, ""))

    def test_a_broken_list_is_said_and_carried_past(self):
        for broken in ("{not json", [], {"also": "T-1"}, {}):
            html, said = self.built(broken)
            self.assertNotIn("Also finished", html, broken)
            self.assertEqual(said.count("\n"), 1, broken); self.assertIn("showcase.json", said, broken)
        self.assertEqual(self.built(None)[1], "")

    def test_no_cycle_before_the_first(self):
        self.assertEqual(demopage.cycles(tk.frm_cycle(0)["start"] - datetime.timedelta(days=1)), [])

    def test_a_cycle_without_the_list_is_as_before(self):
        cy = tk.frm_named("R1C1F")
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(demopage, "FRM", Path(tmp) / "FRM"), mock.patch.object(demopage, "ROOT", Path(tmp)):
            self.assertNotIn("Also finished", demopage.demo(cy, [], demopage.from_folder))

    def test_the_list_is_never_read_as_a_feature(self):
        cy = tk.frm_named("R2C1F")
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(demopage, "FRM", Path(tmp) / "FRM"), mock.patch.object(demopage, "ROOT", Path(tmp)):
            demopage.folder(cy).mkdir(parents=True)
            (demopage.folder(cy) / "showcase.json").write_text(json.dumps({"cycle": "R2C1F", "presented": [], "also": [
                {"ticket": "T-822", "title": "Two dreams", "lane": "game"}]}))
            self.assertEqual(demopage.features(cy), [])

    def test_a_cycle_with_no_folder_hides_none_after_it(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(demopage, "FRM", Path(tmp) / "FRM"), mock.patch.object(demopage, "ROOT", Path(tmp)):
            for name in ("R1C1F", "R2C1F"):                 # R1C2F and R1C3H have none
                demopage.folder(tk.frm_named(name)).mkdir(parents=True)
            self.assertEqual([c["name"] for c in demopage.cycles(datetime.date(2027, 1, 4))], ["R1C1F", "R2C1F"])


if __name__ == "__main__":
    unittest.main()
