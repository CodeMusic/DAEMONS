#!/usr/bin/env python3
"""python3 tools/test_resonance.py -- RESONANCE's numbers and the LINER NOTES' check (T-851, T-854, T-858) on made-up
tickets: no Redmine, no model."""
import datetime
import json
import os
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

os.environ["DAEMONS_ORG"] = "first"   # the org as first named, never the site's
sys.path.insert(0, str(Path(__file__).resolve().parent))
import resonance as rs  # noqa: E402
import tickets as tk  # noqa: E402


def setUpModule():
    """No key while this file's tests run, and only then (T-909): a call that is not mocked fails here, and never
    reaches PRAXIS or the site. Test files share one process and are all imported before any runs, so a key blanked at
    import would be blank for every other file's tests too, and hide what they reach."""
    for blank in (mock.patch.object(tk, "ENV", Path(os.devnull)), mock.patch.dict(os.environ, {"REDMINE_ENV": os.devnull})):
        blank.start()
        unittest.addModuleCleanup(blank.stop)


class NoKey(unittest.TestCase):
    def test_it_has_no_key_while_its_tests_run(self):
        self.assertEqual((tk.ENV, os.environ["REDMINE_ENV"]), (Path(os.devnull), os.devnull))


CY = tk.frm_named("R1C2F")                 # 7 to 13 December 2026
VERSIONS = {1: "R1C1F", 2: "R1C2F"}
ST = {"In progress": 2, "Closed": 6, "Superseded": 7, "Backlog": 8, "Code Review": 12, "Awaiting Feedback": 13}
NOW = datetime.datetime(2026, 12, 13, 20, tzinfo=datetime.timezone.utc)


def at(day, hour=9):
    return f"2026-12-{day:02d}T{hour:02d}:00:00Z"


def issue(n, lane, title, created, status, moves=(), version=None, closed=None):
    """moves: (time, old status, new status) or (time, 'version', old name, new name)"""
    journals = []
    for m in moves:
        if m[1] == "version":
            inv = {v: k for k, v in VERSIONS.items()}
            d = {"name": "fixed_version_id", "property": "attr", "old_value": str(inv[m[2]]) if m[2] else None,
                 "new_value": str(inv[m[3]]) if m[3] else None}
        else:
            d = {"name": "status_id", "property": "attr", "old_value": str(ST[m[1]]), "new_value": str(ST[m[2]])}
        journals.append({"created_on": m[0], "details": [d]})
    return {"id": n, "subject": f"T-{n} {title}", "created_on": created, "closed_on": closed,
            "status": {"id": ST[status], "name": status}, "assigned_to": {"name": f"Lane {lane}"} if lane else None,
            "fixed_version": {"id": [k for k, v in VERSIONS.items() if v == version][0], "name": version} if version else None,
            "custom_fields": [{"name": "Ticket", "value": f"T-{n}"}], "journals": journals}


def world():
    return [
        # refined into the cycle before it began, claimed Monday 9:00, closed Monday 13:00 (SUSTAIN 4h)
        issue(1, "game", "the bridge's music", at(1), "Closed", [(at(6), "version", None, "R1C2F"),
              (at(7, 9), "Backlog", "In progress"), (at(7, 13), "In progress", "Closed")], "R1C2F", at(7, 13)),
        # refined, never closed: PITCH 1 of 2
        issue(2, "game", "the pier", at(1), "In progress", [(at(6), "version", None, "R1C2F"),
              (at(8), "Backlog", "In progress")], "R1C2F"),
        # joined after it began (an OVERTONE), a bug, closed, then opened again (an ECHO) and closed again
        issue(3, "story", "fix the wrong name on the sign", at(9), "Closed", [(at(9, 10), "version", None, "R1C2F"),
              (at(9, 11), "Backlog", "In progress"), (at(9, 12), "In progress", "Closed"),
              (at(10), "Closed", "In progress"), (at(10, 15), "In progress", "Closed")], "R1C2F", at(10, 15)),
        # carried over from the cycle before (a TIE), through Code Review (RESPONSE 6h), closed
        issue(4, "hub", "the wiki page for the door", at(2), "Closed", [(at(3), "version", None, "R1C1F"),
              (at(4), "Backlog", "In progress"), (at(7, 8), "version", "R1C1F", "R1C2F"),
              (at(11, 9), "In progress", "Code Review"), (at(11, 15), "Code Review", "Closed")], "R1C2F", at(11, 15)),
        # waiting on an answer now (a REST)
        issue(5, "hub", "which port", at(8), "Awaiting Feedback", [(at(8, 10), "Backlog", "Awaiting Feedback")]),
        # held at once by app: CHORD 3 against a dial of 2
        *[issue(n, "app", "a screen", at(8), "In progress", [(at(8, 10), "Backlog", "In progress")]) for n in (6, 7, 8)],
        # the sessions' own: no lane, not counted
        issue(9, None, "a session's own", at(8), "Closed", [(at(8, 10), "Backlog", "Closed")], None, at(8, 10)),
    ]


def build(issues=None, dial=2):
    vs, sts = dict(VERSIONS), {v: k for k, v in ST.items()}
    return rs.resonance(issues or world(), vs, sts, CY, NOW, dial)


class Numbers(unittest.TestCase):
    def setUp(self):
        self.r = build()
        self.u = self.r["unified"]

    def test_phrase_counts_closes_in_the_cycle_by_lanes_only(self):
        self.assertEqual(sorted(self.u["phrase"]["tickets"]), ["T-1", "T-3", "T-4"])

    def test_sustain_ring_response(self):
        self.assertEqual(self.r["lanes"]["game"]["sustain"]["hours"], 4.0)
        self.assertEqual(self.r["lanes"]["hub"]["response"]["hours"], 6.0)
        self.assertEqual(self.r["lanes"]["game"]["ring"]["days"], round((6 * 24 + 4) / 24, 1))

    def test_pitch_overtones_ties(self):
        self.assertEqual(sorted(self.u["pitch"]["refined"]), ["T-1", "T-2"])
        self.assertEqual(self.u["pitch"]["share"], 0.5)
        self.assertEqual(self.u["overtones"]["tickets"], ["T-3", "T-4"])  # T-4 moved in on Monday morning, after it began
        self.assertEqual(self.u["ties"]["in"], ["T-4"])

    def test_echoes_rests_chord_timbre(self):
        self.assertEqual(self.u["echoes"]["tickets"], ["T-3"])
        self.assertEqual(self.u["rests"]["tickets"], ["T-5"])
        self.assertEqual(self.r["lanes"]["app"]["chord"]["most"], 3)
        self.assertTrue(self.r["fields"]["Companions"]["chord"]["over"])
        self.assertEqual(self.u["timbre"], {"features": 1, "bugs": 1, "docs": 1, "debt": 0})

    def test_the_swell_rises_day_by_day(self):
        s = self.u["swell"]
        self.assertEqual(s[0]["day"], "2026-12-07")
        self.assertEqual((s[0]["scope"], s[0]["done"]), (3, 1))
        self.assertEqual((s[-1]["scope"], s[-1]["done"]), (4, 3))

    def test_the_swells_pace_is_refinements_own_and_never_made_up(self):
        tix = [rs.Ticket(i, dict(VERSIONS), {v: k for k, v in ST.items()}) for i in world()]
        self.assertNotIn("pace", rs.swell(tix, CY, NOW)[0])                   # no refinement, no line
        s = rs.swell(tix, CY, NOW, 14)
        self.assertEqual([d["pace"] for d in s], [2, 4, 6, 8, 10, 12, 14])    # its whole load by the last day

    def test_the_revolution_and_the_year_add_the_cycles_up(self):
        rev, year = self.r["ranges"]["revolution"], self.r["ranges"]["year"]
        self.assertEqual((rev["start"], rev["end"], rev["cycles"]), (tk.frm_cycle(0)["start"].isoformat(), "2026-12-13", 2))
        self.assertEqual(sorted(rev["unified"]["phrase"]["tickets"]), ["T-1", "T-3", "T-4"])
        self.assertEqual(rev["unified"]["sustain"]["hours"], self.u["sustain"]["hours"])
        self.assertEqual(rev["unified"]["ties"]["in"], ["T-4"])
        self.assertEqual(set(rev["fields"]), set(rs.FIELDS))
        self.assertEqual(year["unified"]["phrase"], rev["unified"]["phrase"])  # the FRM is younger than a year
        for span in (rev, year):
            self.assertNotIn("lanes", span)                                     # a range never holds a lane's numbers

    def test_a_year_is_a_year(self):
        cy = tk.frm_cycle(40)
        tix = [rs.Ticket(i, dict(VERSIONS), {v: k for k, v in ST.items()}) for i in world()]
        now = datetime.datetime.combine(cy["end"], datetime.time(20), datetime.timezone.utc)
        year = rs.ranges(tix, cy, now, 2)["year"]
        self.assertLessEqual((cy["end"] - datetime.date.fromisoformat(year["start"])).days, 364)
        self.assertEqual(year["unified"]["phrase"]["count"], 0)

    def test_health_says_why(self):
        self.assertEqual(self.r["fields"]["Worlds"]["health"], "TENSE")       # PITCH 50%: not under half
        self.assertIn("PITCH", self.r["fields"]["Worlds"]["why"])
        self.assertEqual(self.r["fields"]["Companions"]["health"], "TENSE")   # CHORD 3 over a dial of 2

    def test_quiet_lanes(self):
        self.assertTrue(self.r["lanes"]["game"]["quiet"])                     # one close in four weeks

    def test_no_rank_of_lanes_anywhere(self):
        self.assertEqual(list(self.r["lanes"]), sorted(self.r["lanes"]))
        keys = set()
        def walk(v):
            if isinstance(v, dict):
                keys.update(v)
                [walk(x) for x in v.values()]
            elif isinstance(v, list):
                [walk(x) for x in v]
        walk(self.r)
        self.assertFalse({k for k in keys if re.search(r"rank|top|best|order|leader|score", k, re.I)})


class Notes(unittest.TestCase):
    def setUp(self):
        self.r = build()
        for lane in ("hub", "story"):
            self.r["lanes"][lane]["quiet"] = False

    def check(self, *lines):
        return rs.check_notes(list(lines), self.r, [re.compile("SECRETWORD")])

    def test_a_cited_line_is_kept_and_routed(self):
        kept, dropped = self.check({"part": "IN RESONANCE", "text": "Platform was in tune.", "cites": ["fields.Platform.pitch"],
                                    "field": "Platform"})
        self.assertFalse(dropped)
        self.assertEqual(kept[0]["routes"], ["navigator", "conductor:Platform", "showcase"])

    def test_a_line_citing_nothing_is_dropped(self):
        _, dropped = self.check({"part": "TUNING", "text": "Worlds feels slow.", "cites": ["fields.Worlds.vibes", "T-999"]})
        self.assertEqual(dropped[0]["why"], "cites nothing the numbers hold")

    def test_a_solo_on_a_count_alone_is_dropped(self):
        _, dropped = self.check({"part": "SOLOS", "text": "hub closed many tickets.", "cites": ["lanes.hub.phrase", "T-4"],
                                 "daemons": ["hub"]})
        self.assertEqual(dropped[0]["why"], "a SOLO resting on a count alone")

    def test_a_solo_on_evidence_goes_to_its_one_to_one_hr_and_social(self):
        kept, _ = self.check({"part": "SOLOS", "text": "hub answered its review in six hours.", "cites": ["lanes.hub.response"],
                              "daemons": ["hub"]})
        self.assertEqual(kept[0]["routes"], ["oneone:hub", "conductor:Platform", "hr:hub", "social:hub"])

    def test_ranking_and_quiet_lanes_and_secrets_are_dropped(self):
        _, dropped = self.check(
            {"part": "OPEN NOTES", "text": "hub is the top lane this cycle.", "cites": ["lanes.hub.response"]},
            {"part": "OPEN NOTES", "text": "game held the pier.", "cites": ["lanes.game.chord"]},
            {"part": "OPEN NOTES", "text": "SECRETWORD in a line.", "cites": ["unified.pitch"]})
        self.assertEqual([d["why"] for d in dropped], ["ranks lanes", "names a quiet lane", "matches a secret pattern"])

    def test_tuning_about_one_daemon_reaches_only_its_one_to_one_and_conductor(self):
        kept, _ = self.check({"part": "TUNING", "text": "What would help the story lane avoid an echo?",
                              "cites": ["lanes.story.echoes"], "daemons": ["story"]})
        self.assertEqual(kept[0]["routes"], ["oneone:story", "conductor:Worlds"])

    def test_tuning_with_a_dial_goes_to_fine_tuning(self):
        kept, _ = self.check({"part": "TUNING", "text": "Companions holds three at once.", "cites": ["fields.Companions.chord"],
                              "field": "Companions", "dial": "at-once", "watch": "fields.Companions.chord"})
        self.assertEqual(kept[0]["routes"], ["navigator", "conductor:Companions", "parallax:Companions", "finetuning"])
        self.assertEqual(kept[0]["watch"], "fields.Companions.chord")

    def test_dashes_become_commas(self):
        kept, _ = self.check({"part": "OPEN NOTES", "text": "Steady — for now.", "cites": ["unified.pitch"]})
        self.assertEqual(kept[0]["text"], "Steady, for now.")


class DidItHelp(unittest.TestCase):
    def test_lower_is_better_for_chord_and_higher_for_pitch(self):
        before = {"fields": {"Companions": {"chord": {"mean": 3}, "pitch": {"share": 0.5}}}}
        now = {"fields": {"Companions": {"chord": {"mean": 2}, "pitch": {"share": 0.4}}}}
        notes = {"lines": [{"text": "a", "watch": "fields.Companions.chord"}, {"text": "b", "watch": "fields.Companions.pitch"},
                           {"text": "c"}]}
        out = rs.followups(now, before, notes)
        self.assertEqual([(f["before"], f["after"], f["verdict"]) for f in out], [(3, 2, "helped"), (0.5, 0.4, "worse")])

    def test_writer_output_is_checked(self):
        r = build()
        r["lanes"]["hub"]["quiet"] = False
        said = json.dumps([{"part": "IN RESONANCE", "text": "Platform held its line.", "cites": ["fields.Platform.pitch"],
                            "field": "Platform"},
                           {"part": "SOLOS", "text": "hub is the best.", "cites": ["lanes.hub.response"], "daemons": ["hub"]}])
        notes = rs.write_notes(r, lambda system, user: "Here:\n" + said)
        self.assertEqual(notes["headline"], "Platform held its line.")
        self.assertEqual([d["why"] for d in notes["dropped"]], ["ranks lanes"])


class CommitmentHelp(unittest.TestCase):
    def test_a_commitment_that_named_a_number_is_followed_up(self):
        import tempfile
        before = {"lanes": {"game": {"sustain": {"days": 6}}}}
        now = {"lanes": {"game": {"sustain": {"days": 4}}}}
        with tempfile.TemporaryDirectory() as d:
            Path(d, "cadence-game.json").write_text(json.dumps({"manager": "cadence", "report": "game", "watch": [
                {"commitment": "game will split the big tickets", "watch": "lanes.game.sustain"}]}))
            Path(d, "cadence-audio.json").write_text(json.dumps({"manager": "cadence", "report": "audio"}))
            out = rs.commitment_followups(now, before, d)
        self.assertEqual(len(out), 1)
        self.assertEqual((out[0]["verdict"], out[0]["before"], out[0]["after"], out[0]["oneone"]),
                         ("helped", 6, 4, "cadence-game"))
        self.assertIn("split the big tickets", out[0]["line"])

    def test_no_folder_no_followups(self):
        self.assertEqual(rs.commitment_followups({}, {}, "/nonexistent/oneones"), [])


class Loop(unittest.TestCase):
    RES = {"fields": {"Worlds": {"pitch": {"share": 0.5}, "sustain": {"hours": 4}, "response": {"hours": 9}},
                      "Companions": {"pitch": {"share": 0.9}, "sustain": {"hours": 4}, "response": {"hours": 9}},
                      "Platform": {"pitch": {"share": 0.6}, "sustain": {"hours": 2}, "response": {"hours": 2}}}}

    def test_contrasts_are_between_fields_only(self):
        c = rs.contrasts(self.RES)
        self.assertIn("Companions' PITCH is 90% where Worlds' is 50%", c[("Companions", "Worlds")])
        self.assertIn("Platform's SUSTAIN is 2 hours where Worlds' is 4 hours", c[("Platform", "Worlds")])
        self.assertTrue(all(a in rs.FIELDS and b in rs.FIELDS for a, b in c))

    def test_parallax_pairs_and_seeds_across_a_contrast(self):
        import parallax as px
        near = px.nearness([], ["game", "app", "hub"], rs.contrasts(self.RES))
        self.assertEqual(near[("app", "game")], 0.5)            # Companions and Worlds differ in PITCH
        self.assertIn("PITCH", px.seed("game", "app", None, self.RES))
        self.assertIsNone(px.seed("game", "story", None, self.RES))   # one Field: nothing to contrast

    def test_fine_tuning_gets_dial_proposals_and_did_it_help(self):
        import retro
        import tempfile
        cy = {"name": "R1C3H"}
        d = Path(tempfile.mkdtemp())
        old = rs.folder
        rs.folder = lambda c: d
        try:
            (d / "liner.json").write_text(json.dumps({"lines": [
                {"part": "TUNING", "text": "Companions holds three at once.", "field": "Companions", "dial": "at-once",
                 "routes": ["navigator", "finetuning"]},
                {"part": "TUNING", "text": "Worlds rests.", "field": "Worlds", "routes": ["navigator"]},
                {"part": "TUNING", "text": "Fewer reviewers would be faster.", "field": "Companions", "dial": "reviewers",
                 "routes": ["finetuning"]}]}))
            (d / "resonance.json").write_text(json.dumps({"followups": [
                {"line": "Split big tickets.", "watch": "fields.Companions.ties", "before": 4, "after": 1, "verdict": "helped",
                 "dial": "carried"}]}))
            cards = retro.resonance_cards(cy, "Companions")
            self.assertEqual(cards[0], "RESONANCE proposes turning at-once: Companions holds three at once.")
            self.assertEqual(cards[1], "Did it help? Split big tickets. Companions' TIES was 4, now 1: helped.")
            self.assertEqual(len(retro.resonance_cards(cy, "Worlds")), 1)   # the Band's follow-up only
            self.assertEqual(len(cards), 2)       # THE DIALS' rule 3: who reviews is a person's dial, never proposed
        finally:
            rs.folder = old


class OnTheExport(unittest.TestCase):
    @unittest.skipUnless(rs.EXPORT.exists(), "no export here")
    def test_the_real_export_counts_without_trouble(self):
        issues, vs, sts = rs.load_export()
        r = rs.resonance(issues, vs, sts, CY, NOW, 2)   # the dial given: never asked of the site, nor kept in ~/.daemons
        self.assertEqual(set(r["fields"]), set(rs.FIELDS))
        json.dumps(r)


if __name__ == "__main__":
    unittest.main()
