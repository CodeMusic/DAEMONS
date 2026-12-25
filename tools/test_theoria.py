#!/usr/bin/env python3
"""python3 tools/test_theoria.py -- E-171: THEORIA's recording: what there is to say, how a clip is named, how a line is handed
to a voice, and which takes are taken again. Nothing is spoken and nothing is asked of the house."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np  # noqa: E402
import theoria as th  # noqa: E402

EP = {"narrator": "orpheus", "scenes": [{"beats": [
    {"say": [{"speaker": "orpheus", "text": "One."}, {"speaker": "uptime", "text": "Two."}]},
    {"sound": "laugh"},
    {"move": "pick", "prompt": "Pick.", "spots": {"a": {"right": True, "then": [{"say": [{"speaker": "uptime", "text": "Yes."}]}]}, "b": {}}},
    {"by": {"pick": "you"}, "say": [{"speaker": "uptime", "text": "You did."}], "else": [{"say": [{"speaker": "uptime", "text": "I did."}]}]},
    {"say": [{"speaker": "orpheus", "text": "One."}]}]}]}


class Theoria(unittest.TestCase):
    def test_every_line_once_and_the_prompts_by_the_narrator(self):
        self.assertEqual(th.spoken(EP), [("orpheus", "One."), ("uptime", "Two."), ("orpheus", "Pick."), ("uptime", "Yes."), ("uptime", "You did."), ("uptime", "I did.")])

    def test_a_clip_is_named_as_the_site_names_it(self):
        self.assertEqual(th.named("orpheus", "This is Half Acre. It's a small farm, and it's yours."), "b5c26fc18ceaa532")
        self.assertNotEqual(th.named("uptime", "One."), th.named("orpheus", "One."))

    def test_a_ticket_is_said_and_heard_as_one(self):
        self.assertEqual(th.aloud("Put HA-12 here."), "Put H A twelve here.")
        self.assertEqual(th.aloud("I'm on HA-15."), "I'm on H A fifteen.")
        self.assertEqual(th.alike("Put HA-12 here.", "Put HA 12 here."), 1)
        self.assertLess(th.alike("We have three.", "The gate is open."), 0.86)

    def test_what_is_taken_again(self):
        good = {"right": 1, "seconds": 1.2, "pitch": 300, "heard": "We have three."}
        self.assertEqual(th.faults(good, "We have three.", 300), [])
        for change in ({"right": 0.5}, {"seconds": 9}, {"seconds": 0.1}, {"pitch": 160}):
            self.assertEqual(len(th.faults({**good, **change}, "We have three.", 300)), 1, change)

    def test_a_pitch_is_measured(self):
        t = np.arange(th.da.SR) / th.da.SR
        self.assertAlmostEqual(th.pitch(np.sin(2 * np.pi * 250 * t)), 250, delta=5)

    def test_every_sound_is_made(self):
        for name, y in th.sounds().items():
            self.assertTrue(np.isfinite(y).all() and 0.1 < len(y) / th.SR < 9, name)

    def test_the_gate_squeaks_a_d_and_the_choir_starts_on_it(self):
        made = th.sounds()
        near = lambda y: min(abs(12 * np.log2(th.pitch(y, th.SR) / th.note(d))) for d in ("D4", "D5"))
        self.assertLess(near(made["squeak"]), 1)
        self.assertLess(near(made["choir"][:int(0.5 * th.SR)]), 1)


if __name__ == "__main__":
    unittest.main()
