#!/usr/bin/env python3
"""A tools test file's own home, only while its own tests run (T-910): call isolate() in its setUpModule.

Some tools fix their home when first imported, from $DAEMONS_HOME or else the real ~/.daemons (FIXED names each, and
tools/test_testhome.py checks it names them all). Test files share one process and are all imported before any test
runs, so a $DAEMONS_HOME set at import was every file's, and a tool imported before it was set kept the real home,
where its tests then wrote. isolate() makes a fresh folder $DAEMONS_HOME and points every fixed home of a tool already
loaded into it, until the calling file's last test; then both are put back."""
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

FIXED = {   # (tool, its name for the home): where the tool points it, given $DAEMONS_HOME
    ("caretaker", "HOME"): lambda home: home,
    ("crashtriage", "LEDGER"): lambda home: home / "crashtriage.json",
    ("metronome", "HOME"): lambda home: home,
    ("reposync", "HOME"): lambda home: home,   # caretaker's, copied when reposync is imported
    ("retro", "KEPT"): lambda home: home / "retro",
    ("throttle", "HOME"): lambda home: home,
}


def isolate():
    """A fresh home for the calling test file's tests, put back after its last one: returns the folder. Entered, not
    started, so a test's mock.patch.stopall (test_caretaker's, test_crashtriage's) cannot put the real home back."""
    home = Path(tempfile.mkdtemp())
    homes = [mock.patch.dict(os.environ, {"DAEMONS_HOME": str(home)})]
    homes += [mock.patch.object(sys.modules[tool], name, at(home)) for (tool, name), at in FIXED.items() if tool in sys.modules]
    for h in homes:
        h.__enter__()
        unittest.addModuleCleanup(h.__exit__, None, None, None)
    return home
