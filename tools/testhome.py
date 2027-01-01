#!/usr/bin/env python3
"""What a tools test file sets, only while its own tests run (T-910, T-911): call isolate() or environ() in its
setUpModule.

    def setUpModule():
        testhome.isolate()                                              # a home of its own
        testhome.environ(REDMINE_ENV=os.devnull, DAEMONS_ORG="first")   # no key; the org as first named

Test files share one process and are all imported before any test runs, so a variable set at import was every file's,
and hid what the others reached. Some tools also fix a name from a variable when first imported -- their home from
$DAEMONS_HOME, else the real ~/.daemons; tickets its key from $REDMINE_ENV; push its state from $PUSH_STATE -- and a
tool imported before the variable was set kept the real one, where its tests then wrote; reposync copies the whole
environment for its git and checks (T-912). environ() sets each variable, points every such name of a tool already
loaded the same way and puts the value in every such copy (FIXED and COPIES name them, and tools/test_testhome.py
checks they name them all), until the calling file's last test; then all are put back."""
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

FIXED = {   # $VARIABLE: {(tool, the name it fixes from it when first imported): where the tool points it, given the value}
    "DAEMONS_HOME": {
        ("caretaker", "HOME"): lambda v: Path(v),
        ("crashtriage", "LEDGER"): lambda v: Path(v) / "crashtriage.json",
        ("editorial", "STATE"): lambda v: Path(v) / "editorial.json",
        ("metronome", "HOME"): lambda v: Path(v),
        ("reposync", "HOME"): lambda v: Path(v),   # caretaker's, copied when reposync is imported
        ("retro", "KEPT"): lambda v: Path(v) / "retro",
        ("throttle", "HOME"): lambda v: Path(v),
    },
    "PUSH_STATE": {
        ("push", "STATE"): lambda v: Path(v),
    },
    "REDMINE_ENV": {
        ("presence_beat", "ENV"): lambda v: Path(v),
        ("tickets", "ENV"): lambda v: Path(v),
    },
}
COPIES = {   # (tool, a dict it copies from the whole environment when first imported): what its subprocesses are given
    ("reposync", "ENV"),
}


def environ(**values):
    """Each variable set, each name a loaded tool fixed from it pointed the same way, and each value put in every copy a
    loaded tool made of the environment, for the calling test file's tests only. Entered, not started, so a test's
    mock.patch.stopall (test_caretaker's, test_crashtriage's) cannot put them back early."""
    patches = [mock.patch.dict(os.environ, values)]
    patches += [mock.patch.object(sys.modules[tool], name, at(value)) for var, value in values.items()
                for (tool, name), at in FIXED.get(var, {}).items() if tool in sys.modules]
    patches += [mock.patch.dict(getattr(sys.modules[tool], name), values) for tool, name in sorted(COPIES) if tool in sys.modules]
    for p in patches:
        p.__enter__()
        unittest.addModuleCleanup(p.__exit__, None, None, None)


def isolate():
    """A fresh home for the calling test file's tests, put back after its last one: returns the folder."""
    home = Path(tempfile.mkdtemp())
    environ(DAEMONS_HOME=str(home))
    return home
