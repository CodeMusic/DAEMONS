#!/usr/bin/env python3
"""python3 tools/test_crashtriage.py -- a crash's fingerprint and what becomes of it, with no Redmine and no real report."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import crashtriage as c  # noqa: E402
import testhome  # noqa: E402


def setUpModule():
    testhome.isolate()   # a home of its own, only while this file's tests run (T-910)


BUNDLE = "ca.example.companion"


def ips(build="992", frames=None, offset=100, last=None, kind="EXC_BAD_ACCESS", incident="A-1", app="Companion"):
    """Apple's report: a line of JSON, then the report."""
    frames = frames or [(1, "abort"), (0, "DaemonTab.openIndex()"), (0, "DaemonTab.body.getter"), (2, "UIApplicationMain")]
    body = {"bundleInfo": {"CFBundleIdentifier": BUNDLE, "CFBundleVersion": build, "CFBundleShortVersionString": "1.4"},
            "exception": {"type": kind, "signal": "SIGSEGV"}, "faultingThread": 1, "modelCode": "iPhone17,1",
            "termination": {"indicator": "words a person typed"},
            "usedImages": [{"name": app, "CFBundleIdentifier": BUNDLE}, {"name": "libsystem_c.dylib"}, {"name": "UIKitCore"}],
            "threads": [{"frames": [{"imageIndex": 2, "symbol": "idle", "imageOffset": 1}]},
                        {"triggered": True, "frames": [{"imageIndex": i, "symbol": s, "imageOffset": offset + n}
                                                       for n, (i, s) in enumerate(frames)]}]}
    if last:
        body["lastExceptionBacktrace"] = [{"imageIndex": i, "symbol": s, "imageOffset": 7} for i, s in last]
    head = {"app_name": app, "bundleID": BUNDLE, "build_version": build, "app_version": "1.4", "incident_id": incident,
            "timestamp": "2026-12-08 20:12:25.00 -0500"}
    return json.dumps(head) + "\n" + json.dumps(body, indent=1)


def own(build="992", line=10, incident="J-1"):
    return json.dumps({"id": incident, "app": "Companion", "bundle": BUNDLE, "build": build, "version": "1.4",
                       "when": "2026-12-08T20:12:25Z", "kind": "TypeError", "message": "words a person typed",
                       "stack": f"TypeError: words a person typed\n    at openIndex (address at index.bundle:{line}:22)\n"
                                f"    at anonymous (address at index.bundle:{line + 1}:5)\n    at render@index.bundle:3:1"})


class Reading(unittest.TestCase):
    def read(self, text, name="a.ips"):
        p = Path(tempfile.mkdtemp()) / name
        p.write_text(text)
        return c.read(p)

    def test_apple_report(self):
        crash = self.read(ips())
        self.assertEqual((crash["app"], crash["build"], crash["version"]), ("Companion", "992", "1.4"))
        self.assertEqual(crash["kind"], "EXC_BAD_ACCESS (SIGSEGV)")
        # ours before the system's: abort() is how it died, openIndex is where
        self.assertEqual(c.signature(crash), ["Companion DaemonTab.openIndex()", "Companion DaemonTab.body.getter"])

    def test_same_crash_in_another_build_is_one_crash(self):
        a, b = self.read(ips()), self.read(ips(build="1004", offset=90000, incident="A-2"))
        self.assertEqual(c.fingerprint(a), c.fingerprint(b))

    def test_another_place_is_another_crash(self):
        a = self.read(ips())
        b = self.read(ips(frames=[(1, "abort"), (0, "Meetings.load()")]))
        self.assertNotEqual(c.fingerprint(a), c.fingerprint(b))

    def test_another_app_in_the_same_system_call_is_another_crash(self):
        sysframes = [(1, "__sigsuspend_nocancel")]
        a = self.read(ips(frames=sysframes))
        b = json.loads(ips(frames=sysframes).split("\n", 1)[0])
        b["bundleID"] = "ca.example.other"
        other = self.read(json.dumps(b) + "\n" + ips(frames=sysframes).split("\n", 1)[1])
        self.assertEqual(c.signature(a), ["libsystem_c.dylib __sigsuspend_nocancel"])
        self.assertNotEqual(c.fingerprint(a), c.fingerprint(other))

    def test_a_thrown_exception_is_known_by_where_it_was_thrown(self):
        crash = self.read(ips(last=[(2, "objc_exception_throw"), (0, "Songs.play(_:)")]))
        self.assertEqual(c.signature(crash), ["Companion Songs.play(_:)"])

    def test_no_symbols_still_reads(self):
        crash = self.read(ips(frames=[(0, None), (0, None)]))
        self.assertEqual(c.signature(crash)[0], "Companion <unsymbolicated>")

    def test_the_apps_own_report(self):
        a, b = self.read(own(), "a.json"), self.read(own(build="1004", line=4000, incident="J-2"), "b.json")
        self.assertEqual(c.signature(a), ["openIndex", "render"])
        self.assertEqual(c.fingerprint(a), c.fingerprint(b))

    def test_a_ticket_never_carries_the_reports_own_words(self):
        for crash in (self.read(ips()), self.read(own(), "a.json")):
            words = c.title(crash) + c.body(crash, c.fingerprint(crash))
            self.assertNotIn("typed", words)
            self.assertNotIn("iPhone17", words)
            self.assertNotIn(" | ", words)
            self.assertNotIn("\n", words)

    def test_json_that_is_not_a_report(self):
        with self.assertRaises(ValueError):
            self.read('{"name": "package"}', "package.json")


class Deciding(unittest.TestCase):
    def test_new_note_again(self):
        fp = "0123456789"
        self.assertEqual(c.decide(fp, [("C-1", False, "crash:aaaaaaaaaa")]), ("new", None))
        self.assertEqual(c.decide(fp, [("C-1", True, f"x crash:{fp}."), ("C-2", False, f"crash:{fp}, y")]), ("note", "C-2"))
        self.assertEqual(c.decide(fp, [("C-1", True, f"crash:{fp}"), ("C-3", False, None)]), ("again", "C-1"))


class Running(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        c.LEDGER = self.dir / "ledger" / "crashtriage.json"
        (self.dir / "in").mkdir()
        self.acts = []
        mock.patch.object(c, "redmine_tickets", side_effect=lambda lane, project: list(self.known)).start()
        mock.patch.object(c, "act", side_effect=self.act).start()
        self.addCleanup(mock.patch.stopall)
        self.known = []

    def act(self, what, key, crash, fp, a):
        self.acts.append((what, key, fp))
        return key if what == "note" else f"C-{900 + len(self.acts)}"

    def put(self, name, text):
        (self.dir / "in" / name).write_text(text)

    def run_it(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = c.main([str(self.dir / "in"), *args])
        return code, out.getvalue()

    def test_a_report_does_nothing_without_write(self):
        self.put("a.ips", ips())
        code, out = self.run_it()
        self.assertEqual((code, self.acts), (0, []))
        self.assertIn("-> a new ticket", out)
        self.assertFalse(c.LEDGER.exists())

    def test_two_reports_of_one_crash_open_one_ticket(self):
        self.put("a.ips", ips())
        self.put("b.ips", ips(build="1004", incident="A-2"))
        self.run_it("--act")
        self.assertEqual([(w, k) for w, k, _ in self.acts], [("new", None), ("note", "C-901")])

    def test_a_file_is_triaged_once(self):
        self.put("a.ips", ips())
        self.run_it("--act")
        self.run_it("--act")
        self.assertEqual(len(self.acts), 1)
        seen = json.loads(c.LEDGER.read_text())["seen"]["A-1"]
        self.assertEqual((seen["ticket"], seen["reason"]), ("C-901", "words a person typed"))   # kept here, off the ticket

    def test_known_open_ticket_gets_a_note_and_a_closed_one_comes_back(self):
        self.put("a.ips", ips())
        fp = c.fingerprint(c.read(self.dir / "in" / "a.ips"))
        self.known = [("C-440", False, f"crash:{fp}")]
        self.run_it("--act")
        self.put("b.ips", ips(incident="A-2"))
        self.known = [("C-440", True, f"crash:{fp}")]
        self.run_it("--act")
        self.assertEqual([(w, k) for w, k, _ in self.acts], [("note", "C-440"), ("again", "C-440")])

    def test_bundle_filter_and_unread_files(self):
        self.put("a.ips", ips())
        self.put("broken.ips", "not a report")
        code, out = self.run_it("--bundle", "com.apple", "--offline")
        self.assertEqual(code, 1)
        self.assertIn("broken.ips: not read", out)
        self.assertIn("0 to triage, 1 not read", out)


if __name__ == "__main__":
    unittest.main()
