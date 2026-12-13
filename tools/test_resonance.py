#!/usr/bin/env python3
"""python3 tools/test_resonance.py -- RESONANCE (T-851, T-853, T-854, T-858): the numbers on a fixed slice of the export
(tools/fixtures/resonance_slice.json) and on tickets made here, and the LINER NOTES' check. No Redmine, hub or site."""
import datetime
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import liner  # noqa: E402
import resonance as rs  # noqa: E402
import tickets as tk  # noqa: E402

UTC = datetime.timezone.utc
SLICE = Path(__file__).resolve().parent / "fixtures" / "resonance_slice.json"
R1C2F = tk.frm_named("R1C2F")
END = rs.at_end(R1C2F["end"])


def j(at, *changes, notes="", lane="ops"):
    return {"created_on": at, "user": {"name": f"Lane {lane}"}, "notes": notes,
            "details": [{"property": "attr", "name": n, "old_value": o, "new_value": v} for n, o, v in changes]}


def issue(key, lane, status, title, opened, journals=(), closed=None, cycle=None):
    sid = {"Backlog": 9, "In progress": 2, "Code Review": 3, "Closed": 6, "Awaiting Feedback": 5}[status]
    return {"id": int(key.split("-")[1]), "subject": f"{key} {title}", "status": {"id": sid, "name": status},
            "created_on": opened, "closed_on": closed, "assigned_to": {"name": f"Lane {lane}"},
            **({"fixed_version": {"id": 16, "name": cycle}} if cycle else {}), "journals": list(journals),
            "custom_fields": [{"name": "Ticket", "value": key}]}


S = {"Backlog": "9", "In progress": "2", "Code Review": "3", "Closed": "6", "Awaiting Feedback": "5"}
MADE = [
    # T-1: groomed into R1C2F, claimed Monday, closed Wednesday: SUSTAIN two days, RING four
    issue("T-1", "ops", "Closed", "a tidy thing", "2026-12-05T12:00:00Z", closed="2026-12-09T12:00:00Z", cycle="R1C2F", journals=[
        j("2026-12-07T13:10:00Z", ("fixed_version_id", None, "16")),
        j("2026-12-07T12:00:00Z", ("status_id", S["Backlog"], S["In progress"])),
        j("2026-12-09T12:00:00Z", ("status_id", S["In progress"], S["Closed"]))]),
    # T-2: put into the cycle on Thursday (an OVERTONE), closed, opened again (an ECHO), still open at the end (a TIE)
    issue("T-2", "ops", "In progress", "fix the broken thing", "2026-12-01T00:00:00Z", cycle="R1C2F", journals=[
        j("2026-12-10T09:00:00Z", ("fixed_version_id", None, "16"), ("status_id", S["Backlog"], S["In progress"])),
        j("2026-12-10T10:00:00Z", ("status_id", S["In progress"], S["Closed"])),
        j("2026-12-11T10:00:00Z", ("status_id", S["Closed"], S["In progress"]))]),
    # T-3: hub's, asked for review Tuesday 10:00, answered by game (another Field) at 13:00: RESPONSE three hours
    issue("T-3", "hub", "Closed", "a new page", "2026-12-07T09:00:00Z", closed="2026-12-08T14:00:00Z", journals=[
        j("2026-12-07T09:30:00Z", ("status_id", S["Backlog"], S["In progress"])),
        j("2026-12-08T10:00:00Z", ("status_id", S["In progress"], S["Code Review"])),
        j("2026-12-08T13:00:00Z", notes="**Approve** -- right", lane="game"),
        j("2026-12-08T14:00:00Z", ("status_id", S["Code Review"], S["Closed"]))]),
    # T-4: rests on an answer from Tuesday
    issue("T-4", "app", "Awaiting Feedback", "which colour", "2026-11-20T00:00:00Z", journals=[
        j("2026-12-08T10:00:00Z", ("status_id", S["Backlog"], S["Awaiting Feedback"]))]),
    # T-5: so that every status's id is known (a ticket names its current status by id and name)
    issue("T-5", "docs", "Code Review", "a manual page", "2026-12-13T00:00:00Z"),
]
DATA = {"projects": {"daemons": {"issues": MADE, "versions": [{"id": 16, "name": "R1C2F"}]}}}


class Numbers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.res = rs.make(MADE, DATA, R1C2F, END)
        cls.c = cls.res["ranges"]["cycle"]

    def test_sustain_and_ring(self):
        ops = self.c["lanes"]["ops"]
        self.assertEqual(ops["SUSTAIN"]["value"], 2.0)
        self.assertEqual(ops["RING"]["value"], 4.0)
        self.assertEqual(ops["SUSTAIN"]["tickets"], ["T-1"])

    def test_overtone_echo_tie(self):
        ops = self.c["lanes"]["ops"]
        self.assertEqual(ops["OVERTONES"]["tickets"], ["T-2"])
        self.assertEqual(ops["ECHOES"]["tickets"], ["T-2"])
        self.assertEqual(ops["TIES"]["tickets"], ["T-2"])

    def test_pitch(self):
        p = self.c["lanes"]["ops"]["PITCH"]
        self.assertEqual((p["groomed"], p["landed"], p["value"]), (["T-1"], ["T-1"], 1.0))

    def test_response_both_ways(self):
        self.assertEqual(self.c["lanes"]["hub"]["RESPONSE"]["value"], 3.0)
        given = self.c["lanes"]["game"]["RESPONSE"]["given to other Fields"]
        self.assertEqual((given["value"], given["tickets"]), (3.0, ["T-3"]))

    def test_rest_and_chord(self):
        self.assertEqual(self.c["lanes"]["app"]["RESTS"]["now"], ["T-4"])
        self.assertEqual(self.c["lanes"]["ops"]["CHORD"]["per lane"], {"ops": 1})

    def test_timbre(self):
        t = self.c["lanes"]["ops"]["TIMBRE"]
        self.assertEqual(t["debt"]["tickets"], ["T-1"])

    def test_quiet(self):
        self.assertTrue(self.c["lanes"]["ops"]["quiet"])     # two closes: fewer than five
        self.assertIn("away", rs.make(MADE, DATA, R1C2F, END, away={"hub": "time off"})["ranges"]["cycle"]["lanes"]["hub"]["quiet"])

    def test_verdicts(self):
        self.assertEqual(rs.verdict("SUSTAIN", 4.0, 2.0), "helped")
        self.assertEqual(rs.verdict("TEMPO", 10, 10.5), "no change")
        self.assertEqual(rs.verdict("PITCH", 0.8, 0.4), "worse")
        self.assertEqual(rs.verdict("RING", None, 2), "not yet known")


class Slice(unittest.TestCase):
    """The real tickets of R1C1F and R1C2F, as the export held them on 13 December."""
    @classmethod
    def setUpClass(cls):
        data = json.loads(SLICE.read_text())
        cls.issues = [i for p in data["projects"].values() for i in p["issues"]]
        cls.res = rs.make(cls.issues, data, R1C2F, END)

    def test_three_ranges_every_field_and_lane(self):
        self.assertEqual(set(self.res["ranges"]), {"cycle", "revolution", "year"})
        for r in self.res["ranges"].values():
            self.assertEqual(list(r["fields"]), list(rs.su.FIELDS))
            self.assertEqual(list(r["lanes"]), [l for ls in rs.su.FIELDS.values() for l in ls])

    def test_no_field_orders_lanes(self):
        """COMPANY.md's anti-goal: lanes are in COMPANY.md's order in every range, whatever the numbers say."""
        text = json.dumps(self.res)
        for word in ("rank", "top", "best", "leader"):
            self.assertNotIn(f'"{word}', text)
        for r in self.res["ranges"].values():
            self.assertEqual(list(r["lanes"]), liner.LANES)

    def test_every_number_carries_its_tickets(self):
        for r in self.res["ranges"].values():
            for scope in [r["unified"], *r["fields"].values(), *r["lanes"].values()]:
                for m in rs.METRICS:
                    if m == "TIMBRE":
                        self.assertTrue(all("tickets" in v for v in scope[m].values()))
                    else:
                        self.assertIn("tickets", scope[m], m)

    def test_swell_and_health(self):
        c = self.res["ranges"]["cycle"]
        self.assertEqual(len(c["swell"]["unified"]), 7)
        self.assertGreater(c["swell"]["unified"][-1]["scope"], 50)
        for f in [*rs.su.FIELDS, "Unified"]:
            self.assertIn(c["health"][f]["state"], ("CONSONANT", "TENSE", "DISSONANT"))
            self.assertTrue(c["health"][f]["why"])

    def test_the_grooming_batch_is_not_an_overtone(self):
        u = self.res["ranges"]["cycle"]["unified"]
        self.assertGreater(len(u["PITCH"]["groomed"]), 50)
        self.assertLess(u["OVERTONES"]["value"], 10)


class Notes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        data = json.loads(SLICE.read_text())
        cls.res = rs.make([i for p in data["projects"].values() for i in p["issues"]], data, R1C2F, END)
        cls.facts = rs.facts(cls.res)
        cls.loud = [l for l, n in cls.res["ranges"]["cycle"]["lanes"].items() if not n["quiet"]]
        cls.quiet = [l for l, n in cls.res["ranges"]["cycle"]["lanes"].items() if n["quiet"]]

    def line(self, part, text, cites, daemons=(), **kw):
        return {"part": part, "text": text, "cites": list(cites), "tickets": [], "field": kw.get("field"),
                "daemons": list(daemons), "dial": kw.get("dial"), "ask": kw.get("ask")}

    def test_parse(self):
        got = liner.parse("SOLOS | ops held each note well | cites: cycle/ops/SUSTAIN | tickets: T-1 | field: - | daemons: ops | dial: - | ask: -\n"
                          "chatter\nTUNING | Companions ties over | cites: cycle/Companions/TIES | field: Companions | dial: carried | ask: What would split them?")
        self.assertEqual([g["part"] for g in got], ["SOLOS", "TUNING"])
        self.assertEqual(got[0]["daemons"], ["ops"])
        self.assertEqual(got[1]["dial"], "carried")

    def test_a_line_citing_nothing_is_dropped(self):
        kept, dropped = liner.check([self.line("OPEN NOTES", "All is well.", ["cycle/Nowhere/TEMPO"])], self.res)
        self.assertEqual((kept, dropped[0]["why"]), ([], "it cites nothing in the numbers"))

    def test_a_solo_citing_only_a_count_is_dropped(self):
        lane = self.loud[0]
        kept, dropped = liner.check([self.line("SOLOS", f"{lane} closed so many.", [f"cycle/{lane}/TEMPO"], [lane])], self.res)
        self.assertEqual(dropped[0]["why"], "a SOLO that cites only a count")
        kept, _ = liner.check([self.line("SOLOS", f"{lane} held each one briefly.", [f"cycle/{lane}/SUSTAIN", f"cycle/{lane}/TEMPO"], [lane])], self.res)
        self.assertEqual(len(kept), 1)
        self.assertEqual(set(kept[0]["routes"]) >= {f"oneone:{lane}", f"hr:{lane}", f"social:{lane}", "navigator"}, True)

    def test_a_ranking_is_dropped(self):
        a, b = self.loud[0], "game"
        for text in (f"{a} is the top lane this cycle.", f"Ranked: {a}, then {b}.", f"{a} was faster than every other lane.",
                     f"{a} is the best daemon we have."):
            kept, dropped = liner.check([self.line("SOLOS", text, [f"cycle/{a}/SUSTAIN"], [a])], self.res)
            self.assertEqual(dropped[0]["why"], "it ranks lanes or daemons", text)

    def test_a_quiet_lane_is_never_named(self):
        q = self.quiet[0]
        self.assertNotIn(f"cycle/{q}/SUSTAIN", self.facts)
        kept, dropped = liner.check([self.line("OPEN NOTES", f"Spare a thought for {q}.", ["cycle/Unified/TEMPO"])], self.res)
        self.assertEqual(dropped[0]["why"], "it names a lane that is quiet in these numbers")

    def test_tuning_about_one_daemon_goes_only_to_it_and_its_conductor(self):
        lane = self.loud[0]
        kept, _ = liner.check([self.line("TUNING", "Its reviews wait long.", [f"cycle/{lane}/RESPONSE"], [lane], dial="reviewers")], self.res)
        self.assertEqual(kept[0]["routes"], [f"conductor:{rs.field_of(lane)}", f"oneone:{lane}"])
        self.assertIsNone(kept[0]["dial"])                    # reviewers is a person's dial (rule 3)
        self.assertTrue(kept[0]["ask"].endswith("?"))

    def test_tuning_naming_a_dial_is_a_proposal(self):
        kept, _ = liner.check([self.line("TUNING", "Companions carry too much over.", ["cycle/Companions/TIES"],
                                         field="Companions", dial="carried")], self.res)
        self.assertIn("finetuning", kept[0]["routes"])
        self.assertIn("conductor:Companions", kept[0]["routes"])

    def test_secret_patterns_drop(self):
        import re
        kept, dropped = liner.check([self.line("OPEN NOTES", "The lobby says xyzzy.", ["cycle/Unified/TEMPO"])], self.res, [re.compile("xyzzy")])
        self.assertEqual(dropped[0]["why"], "it matches a secret pattern")

    def test_did_it_help_lines(self):
        res = dict(self.res, watch=[{"what": "carried: split to keep", "by": "the user", "made": "2026-12-03", "metric": "TIES",
                                     "scope": "Unified", "from": "dial", "before cycle": "R1C1F", "before": 54, "after": 75,
                                     "verdict": "worse"}])
        out = liner.notes(res, [self.line("IN RESONANCE", "Platform carried the cycle.", ["cycle/Platform/TEMPO"], field="Platform")])
        self.assertEqual(out["headline"], "Platform carried the cycle.")
        w = [l for l in out["lines"] if l.get("watch")]
        self.assertEqual(w[0]["watch"], "worse")
        self.assertIn("finetuning", w[0]["routes"])


class Loop(unittest.TestCase):
    """Stage 4: the notes into the briefs (T-855), PARALLAX (T-856), Fine-Tuning (T-857) and the 1:1s' promises (T-858)."""
    NOTES = {"cycle": "R1C2F", "lines": [
        {"part": "IN RESONANCE", "text": "Platform carried the cycle.", "routes": ["navigator", "conductor:Platform"]},
        {"part": "SOLOS", "text": "ops held every ticket briefly.", "daemons": ["ops"],
         "routes": ["navigator", "conductor:Platform", "oneone:ops", "hr:ops", "social:ops"]},
        {"part": "TUNING", "text": "game's reviews wait.", "ask": "What would get game's reviews seen sooner?", "daemons": ["game"],
         "routes": ["conductor:Worlds", "oneone:game"]},
        {"part": "TUNING", "text": "Companions carry too much over.", "field": "Companions", "dial": "carried", "daemons": [],
         "routes": ["navigator", "conductor:Companions", "finetuning"]}]}

    def test_briefs_take_their_routes(self):
        import brief as br
        nav = br.notes_for("navigator", self.NOTES)
        self.assertEqual([l["part"] for l in nav], ["IN RESONANCE", "SOLOS", "TUNING"])     # never the one about game
        eng = br.said(br.notes_for("oneone:game", self.NOTES), "engineer")
        self.assertIn("A question to talk over: What would get game's reviews seen sooner?", eng)
        self.assertNotIn("Platform carried", eng)
        self.assertIn("Kudos: ops held", br.said(br.notes_for("oneone:ops", self.NOTES), "engineer"))
        cond = br.said(br.notes_for("conductor:Worlds", self.NOTES), "conductor")
        self.assertIn("to ask: What would get", cond)

    def test_fine_tuning_proposals(self):
        import retro
        from unittest import mock
        with mock.patch("liner.latest", return_value=self.NOTES):
            got = retro.proposals(tk.frm_named("R1C3H"), {"Worlds": {}, "Companions": {}, "Platform": {}})
        self.assertEqual(list(got), ["Companions"])
        self.assertTrue(got["Companions"][0].startswith("Turn the dial 'A ticket carried over twice'"), got)

    def test_parallax_prefers_and_seeds_a_contrast(self):
        import parallax as px
        fields = {"Worlds": {"SUSTAIN": {"value": 2.1}, "RESPONSE": {"value": None}, "PITCH": {"value": 0.3}},
                  "Platform": {"SUSTAIN": {"value": 0.4}, "RESPONSE": {"value": 3.0}, "PITCH": {"value": 0.4}},
                  "Companions": {"SUSTAIN": {"value": 0.5}, "RESPONSE": {"value": 3.5}, "PITCH": {"value": 0.35}}}
        c = px.contrast("Worlds", "Platform", fields)
        self.assertEqual((c["metric"], c["strong"], c["weak"]), ("SUSTAIN", "Platform", "Worlds"))
        self.assertIsNone(px.contrast("Companions", "Platform", fields))
        self.assertIsNone(px.contrast("Worlds", "Worlds", fields))
        self.assertIn("What might Worlds borrow?", px.seed(c))
        self.assertEqual(px.seed(None), px.QUESTIONS[1])

    def test_a_commitment_names_its_number(self):
        import oneone as oo
        got = oo.moves(["game: split big tickets before they tie over [TIES]", "hub: keep going"], ("hub", "game"))
        self.assertEqual(got, [{"who": "game", "metric": "TIES", "text": "game: split big tickets before they tie over"}])

    def test_promises_from_dials(self):
        got = rs.promises([{"dial": "at-once", "from": 2, "to": 1, "why": "to shorten SUSTAIN", "at": "2026-12-03T10:00:00Z", "by": "user"}])
        self.assertIn({"what": "at-once: 2 to 1 (to shorten SUSTAIN)", "by": "user", "made": "2026-12-03", "metric": "SUSTAIN",
                       "scope": "Unified", "from": "dial"}, got)

    def test_watch_before_and_after(self):
        items = [{"what": "x", "by": "ops", "made": "2026-12-02", "metric": "TEMPO", "scope": "ops", "from": "1:1"}]
        got = rs.watch(items, [rs.Ticket(i, rs.status_names(MADE), rs.version_names(DATA)) for i in MADE], R1C2F, END, [], 2, rs.field_of)
        self.assertEqual((got[0]["before cycle"], got[0]["before"], got[0]["verdict"]), ("R1C1F", 0.0, "helped"))


if __name__ == "__main__":
    unittest.main()
