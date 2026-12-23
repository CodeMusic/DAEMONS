#!/usr/bin/env python3
"""T-875: the tools read the org from EUDAIMONIA, else as it last said, else as first named."""
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import org  # noqa: E402
import resonance  # noqa: E402
import retro  # noqa: E402
import syncup  # noqa: E402
import testhome  # noqa: E402


def setUpModule():
    testhome.isolate()   # a home of its own, only while this file's tests run (T-910)


NOW = {"daemons": {"game": "BOOTROM"}, "workers": {"art": "tiiny", "game": "claude"}, "fields": [{"name": "Worlds", "lanes": ["game", "story", "audio"], "conductor": "game"},
                  {"name": "Forms", "lanes": ["art"], "conductor": None},
                  {"name": "Intake", "lanes": []}]}


class TheOrg(unittest.TestCase):
    def setUp(self):
        self.was = os.environ.pop("DAEMONS_ORG", None)
        org.kept().unlink(missing_ok=True)
        org.use((org.FIRST, {}))

    def tearDown(self):
        org.use((org.FIRST, {}))
        if self.was is not None:
            os.environ["DAEMONS_ORG"] = self.was

    def site(self, answer):
        does = {"side_effect": answer} if isinstance(answer, BaseException) else {"return_value": answer}
        return mock.patch.multiple(org.tk, Redmine=mock.Mock(), site=mock.Mock(**does))

    def test_every_tool_sees_a_lane_moved(self):
        with self.site(NOW):
            self.assertEqual(org.refresh(), "site")
        for tool in (syncup, retro, resonance):
            self.assertEqual(tool.FIELDS, {"Worlds": ["game", "story", "audio"], "Forms": ["art"]})
        self.assertEqual((resonance.FIELD_OF["art"], syncup.field_of("forms"), org.CONDUCTORS), ("Forms", "Forms", {"Worlds": "game"}))
        self.assertEqual(org.SIGNERS, {"Worlds": ["game"]})   # a site that says only one
        self.assertEqual(org.WORKERS["art"], "tiiny")
        self.assertEqual((org.who("game"), org.who("art")), ("BOOTROM (game)", "art"))
        org.use(org.read({"fields": [{"name": "Worlds", "lanes": ["game", "story"], "conductor": "game", "conductors": ["game", "story", "ops"]}]}))   # E-149
        self.assertEqual((org.CONDUCTORS, org.SIGNERS), ({"Worlds": "game"}, {"Worlds": ["game", "story"]}))

    def test_away_it_is_as_last_said_then_as_first_named(self):
        with self.site(SystemExit(3)):
            self.assertEqual((org.refresh(), org.FIELDS), ("first", org.FIRST))
        with self.site(NOW):
            org.refresh()
        org.use((org.FIRST, {}))
        with self.site(SystemExit(3)):
            self.assertEqual((org.refresh(), org.FIELD_OF["art"]), ("kept", "Forms"))

    def test_the_harnesses_and_what_is_not_known_with_the_site_away(self):   # E-152
        free, paid = {"id": "provider-1", "name": "House", "runs": True, "why": "", "costs": False}, {"id": "provider-2", "name": "Far", "runs": True, "why": "", "costs": True}
        with self.site({**NOW, "harnesses": [free, paid]}):
            org.refresh()
        self.assertEqual(org.HARNESSES, {"provider-1": free, "provider-2": paid})
        with self.site(SystemExit(3)):
            org.refresh()
        self.assertEqual([(h["runs"], h["why"][:10]) for h in org.HARNESSES.values()], [(True, ""), (False, "EUDAIMONIA")])
        with self.site(NOW):
            org.refresh()
        self.assertEqual(org.HARNESSES, {})        # a site from before them

    def test_the_bands_with_a_lane_and_their_lanes(self):   # E-130
        said = {**NOW, "bands": [{"id": "band-1", "name": "Engineering"}, {"id": "band-2", "name": "Design"}, {"id": "band-3", "name": "Product"}],
                "fields": [{**f, "band": b} for f, b in zip(NOW["fields"], ("band-1", "band-2", "band-3"))]}
        with self.site(said):
            org.refresh()
        want = [{"id": "band-1", "name": "Engineering", "lanes": ["game", "story", "audio"]}, {"id": "band-2", "name": "Design", "lanes": ["art"]}]
        self.assertEqual(org.BANDS, want)          # Product's only Field has no lane: nothing to refine
        with self.site(NOW):
            org.refresh()
        self.assertEqual(org.BANDS, [])            # a site that names no bands

    def test_what_cannot_be_an_org_changes_nothing(self):
        bad = [{}, {"fields": []}, {"fields": [{"name": "A/B", "lanes": ["art"]}]}, {"fields": [{"name": "..", "lanes": ["art"]}]},
               {"fields": [{"name": "A", "lanes": ["art"]}, {"name": "B", "lanes": ["art"]}]}, {"fields": [{"name": "A", "lanes": ["../x"]}]}]
        for said in bad:
            with self.site(said):
                self.assertEqual((org.refresh(), org.FIELDS), ("first", org.FIRST), said)


if __name__ == "__main__":
    unittest.main()
