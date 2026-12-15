#!/usr/bin/env python3
"""python3 tools/test_frm.py -- the FRM's calendar (T-771; FRM/README.md, Cycles and Revolutions)."""
import datetime
import itertools
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tickets as tk  # noqa: E402

D = datetime.date


class Calendar(unittest.TestCase):
    def test_the_readmes_dates(self):
        for name, start, end in (("R1C1F", D(2026, 11, 30), D(2026, 12, 6)), ("R1C2F", D(2026, 12, 7), D(2026, 12, 13)),
                                 ("R1C3H", D(2026, 12, 14), D(2026, 12, 20)), ("R2C1F", D(2026, 12, 21), D(2027, 1, 3)),
                                 ("R2C2F", D(2027, 1, 4), D(2027, 1, 17)), ("R2C3H", D(2027, 1, 18), D(2027, 1, 31)),
                                 ("R3C1F", D(2027, 2, 1), D(2027, 2, 14))):
            cy = tk.frm_named(name)
            self.assertEqual((cy["start"], cy["end"]), (start, end), name)
            for day in (start, end):
                self.assertEqual(tk.frm_cycle_on(day)["name"], name)
            self.assertEqual(tk.frm_cycle(cy["n"])["name"], name)
        self.assertIsNone(tk.frm_cycle_on(D(2026, 11, 29)))

    def test_no_gap_every_monday_and_six_weeks(self):
        was = tk.FRM_DIVIDED
        try:
            for preset in tk.FRM_PRESETS.values():
                tk.FRM_DIVIDED = {**was, 3: preset}
                cys = list(itertools.islice(tk.frm_cycles(), 40))
                for a, b in zip(cys, cys[1:]):
                    self.assertEqual(b["start"] - a["end"], datetime.timedelta(days=1))
                    self.assertEqual(b["n"], a["n"] + 1)
                    self.assertEqual(b["start"].weekday(), 0)
                r3 = [c for c in tk.frm_revolution(3) if c["kind"] != "Latent"]   # a LATENT cycle is between Revolutions
                self.assertEqual(sum(c["weeks"] for c in r3), 6)
                self.assertEqual([c["name"][-1] for c in r3], ["F"] * (len(r3) - 1) + ["H"])
                self.assertEqual(tk.frm_named("R2C3H")["end"], D(2027, 1, 31))     # what came before is as it was
        finally:
            tk.FRM_DIVIDED = was

    def test_a_latent_cycle_comes_after_the_one_it_was_called_in(self):   # T-850
        called = [{"after": "R2C1F", "weeks": 2, "called": "2026-12-22T10:00:00Z"}]
        cys = {c["name"]: c for c in itertools.islice(tk.frm_cycles(called), 12)}
        self.assertEqual((cys["R2L"]["start"], cys["R2L"]["end"], cys["R2L"]["kind"]), (D(2027, 1, 4), D(2027, 1, 17), "Latent"))
        self.assertEqual(cys["R2L"]["long"], "The LATENT cycle after Revolution 2")
        self.assertEqual(cys["R2C2F"]["start"], D(2027, 1, 18))                 # the rest move on two weeks, names kept
        self.assertEqual(cys["R1C3H"]["end"], D(2026, 12, 20))                  # nothing before it moves
        self.assertEqual([c["n"] for c in cys.values()], list(range(12)))
        self.assertEqual(tk.frm_folder(cys["R2L"]).name, "R2L Latent")
        self.assertEqual(tk.frm_folder(cys["R2C1F"]).name, "R2C1F Forward")
        plain = {c["name"]: c for c in itertools.islice(tk.frm_cycles([]), 12)}
        self.assertNotIn("R2L", plain)
        self.assertNotIn("R3L", cys)                                            # the call took March's planned one

    def test_uncalled_a_latent_cycle_falls_in_march_and_september(self):   # the user, 2026-12-15
        cys = [c for c in itertools.islice(tk.frm_cycles([]), 40) if c["kind"] == "Latent"]
        self.assertEqual([(c["name"], c["start"]) for c in cys[:3]],
                         [("R3L", D(2027, 3, 15)), ("R7L", D(2027, 9, 13)), ("R11L", D(2028, 3, 13))])
        self.assertTrue(all(c["planned"] for c in cys))
        called = [{"after": "R2C1F", "called": "2026-12-22T10:00:00Z"}, {"after": "R4C1F", "called": "2027-04-01T10:00:00Z"}]
        got = [c["name"] for c in itertools.islice(tk.frm_cycles(called), 40) if c["kind"] == "Latent"]
        self.assertEqual(got[:3], ["R2L", "R4L", "R11L"])                       # both 2027 months taken off by the calls

    def test_a_name_that_is_no_cycle(self):
        for name in ("R1C3F", "R1C1H", "R2C4F", "R0C1F", "", None, "R1C1", "R1C1Fx"):
            self.assertRaises(SystemExit, tk.frm_named, name)


if __name__ == "__main__":
    unittest.main()
