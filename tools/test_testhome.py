#!/usr/bin/env python3
"""python3 tools/test_testhome.py -- T-910, T-911: testhome knows every name a tool fixes when first imported from a
variable the test files set through it, points each where the tool itself would, and keeps them all to the calling
file's tests. Each tool is imported in a child whose home is a scratch folder: nothing here reaches the real one."""
import ast
import functools
import json
import os
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import testhome as th  # noqa: E402


def child(args, cwd=None, **env):
    """Python in a child, its home a fresh scratch folder and none of our variables: returns the run and that home."""
    home = Path(tempfile.mkdtemp())
    keep = {k: v for k, v in os.environ.items() if k not in {*set_through_testhome(), "PYTHONPATH"}}
    run = subprocess.run([sys.executable, *args], cwd=cwd, capture_output=True, text=True, timeout=120,
                         env={**keep, "HOME": str(home), "PYTHONPATH": str(TOOLS), **env})
    return run, home


@functools.cache
def set_through_testhome():
    """Every variable a test file sets through testhome: environ()'s names, and isolate()'s home."""
    found = {"DAEMONS_HOME"}
    for p in TOOLS.glob("test_*.py"):
        for n in ast.walk(ast.parse(p.read_text(), str(p))):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "environ" \
                    and isinstance(n.func.value, ast.Name) and n.func.value.id == "testhome":
                found |= {k.arg for k in n.keywords}
    return found


@functools.cache
def tools_parsed():
    """Every tool's syntax tree, parsed once: {its name: its tree}."""
    return {p.stem: ast.parse(p.read_text(), str(p)) for p in sorted(TOOLS.glob("*.py")) if not p.stem.startswith("test")}


def fixed_at_import(variable):
    """(tool, name) for each name a tool sets at its top level from $variable, or from a name fixed so: its own, or
    another tool's."""
    trees = tools_parsed()
    aliases = {tool: {a.asname or a.name: a.name for n in tree.body if isinstance(n, ast.Import) for a in n.names}
               for tool, tree in trees.items()}
    found, grew = set(), True
    while grew:
        grew = False
        for tool, tree in trees.items():
            for node in tree.body:
                if not isinstance(node, (ast.Assign, ast.AnnAssign)) or node.value is None:
                    continue
                parts = list(ast.walk(node.value))
                reads = any(isinstance(n, ast.Constant) and n.value == variable for n in parts) or any(
                    isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name)
                    and (aliases[tool].get(n.value.id), n.attr) in found for n in parts) or any(
                    isinstance(n, ast.Name) and (tool, n.id) in found for n in parts)
                for t in (node.targets if isinstance(node, ast.Assign) else [node.target]):
                    if reads and isinstance(t, ast.Name) and (tool, t.id) not in found:
                        found.add((tool, t.id))
                        grew = True
    return found


def whole_environment_copies():
    """(tool, name) for each dict a tool copies at its top level from the whole of os.environ."""
    def is_environ(n):
        return isinstance(n, ast.Attribute) and n.attr == "environ" and isinstance(n.value, ast.Name) and n.value.id == "os"
    found = set()
    for tool, tree in tools_parsed().items():
        for node in tree.body:
            if not isinstance(node, (ast.Assign, ast.AnnAssign)) or node.value is None:
                continue
            copies = any(isinstance(n, ast.Dict) and any(k is None and is_environ(v) for k, v in zip(n.keys, n.values))
                         or isinstance(n, ast.Call) and (isinstance(n.func, ast.Name) and n.func.id == "dict" and any(map(is_environ, n.args))
                                                         or isinstance(n.func, ast.Attribute) and n.func.attr == "copy" and is_environ(n.func.value))
                         for n in ast.walk(node.value)) or is_environ(node.value)
            for t in (node.targets if isinstance(node, ast.Assign) else [node.target]):
                if copies and isinstance(t, ast.Name):
                    found.add((tool, t.id))
    return found


class Fixed(unittest.TestCase):
    def test_it_finds_what_the_test_files_set_through_it(self):
        self.assertLessEqual({"DAEMONS_HOME", "DAEMONS_ORG", "REDMINE_ENV", "GIT_CONFIG_GLOBAL", "PUSH_STATE"}, set_through_testhome())

    def test_it_knows_every_copy_a_tool_makes_of_the_whole_environment_when_first_imported(self):
        self.assertEqual(whole_environment_copies(), set(th.COPIES))

    def test_it_knows_every_name_a_tool_fixes_from_each_when_first_imported(self):
        for variable in sorted(set_through_testhome()):
            with self.subTest(variable):
                self.assertEqual(fixed_at_import(variable), set(th.FIXED.get(variable, {})))

    def test_it_points_each_where_the_tool_itself_would(self):
        given = Path(tempfile.mkdtemp())
        values = {v: str(given / v.lower()) for v in th.FIXED}
        names = sorted((t, n) for v in values for t, n in th.FIXED[v])
        code = f"import json, importlib; print(json.dumps({{f'{{t}}.{{n}}': str(getattr(importlib.import_module(t), n)) for t, n in {names!r}}}))"
        run, home = child(["-c", code], **values)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(json.loads(run.stdout), {f"{t}.{n}": str(at(values[v])) for v in values for (t, n), at in th.FIXED[v].items()})
        self.assertEqual(list(home.iterdir()), [])

    def test_each_copy_is_of_the_environment_as_the_tool_was_imported(self):
        code = (f"import json, importlib; print(json.dumps({{f'{{t}}.{{n}}': getattr(importlib.import_module(t), n).get('TESTHOME_PROBE')"
                f" for t, n in {sorted(th.COPIES)!r}}}))")
        run, home = child(["-c", code], TESTHOME_PROBE="seen")
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(json.loads(run.stdout), {f"{t}.{n}": "seen" for t, n in th.COPIES})
        self.assertEqual(list(home.iterdir()), [])


class OnlyWhileItsTestsRun(unittest.TestCase):
    def test_all_it_set_is_put_back_after_the_calling_files_last_test(self):
        d = Path(tempfile.mkdtemp())
        (d / "test_first.py").write_text(textwrap.dedent("""\
            import os, unittest
            from pathlib import Path
            from unittest import mock
            import caretaker, metronome, reposync, testhome, tickets

            def setUpModule():
                global HOME
                HOME = testhome.isolate()
                testhome.environ(REDMINE_ENV=os.devnull, DAEMONS_ORG="first", GIT_AUTHOR_NAME="t")

            class First(unittest.TestCase):
                def test_a_stopall_in_a_test(self):   # test_caretaker and test_crashtriage stop all their patches so
                    mock.patch.stopall()

                def test_all_of_it_still(self):
                    self.assertEqual([os.environ.get(v) for v in ("DAEMONS_HOME", "REDMINE_ENV", "DAEMONS_ORG")], [str(HOME), os.devnull, "first"])
                    self.assertEqual((metronome.HOME, caretaker.HOME, tickets.ENV), (HOME, HOME, Path(os.devnull)))
                    self.assertEqual([reposync.ENV.get(v) for v in ("DAEMONS_HOME", "GIT_AUTHOR_NAME")], [str(HOME), "t"])
            """))
        (d / "test_later.py").write_text(textwrap.dedent("""\
            import os, unittest
            from pathlib import Path
            import caretaker, metronome, reposync, tickets

            class Later(unittest.TestCase):
                def test_none_of_it_again(self):   # never assertNotIn(..., os.environ): it prints the whole environment
                    NAMES = ("DAEMONS_HOME", "REDMINE_ENV", "DAEMONS_ORG", "GIT_AUTHOR_NAME")
                    self.assertEqual([os.environ.get(v) for v in NAMES] + [reposync.ENV.get(v) for v in NAMES], [None] * 8)
                    self.assertEqual((metronome.HOME, caretaker.HOME, tickets.ENV), (Path.home() / ".daemons",) * 2 + (Path.home() / ".redmine.env",))
            """))
        run, home = child(["-m", "unittest", "-v", "test_first", "test_later"], cwd=d)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("Ran 3 tests", run.stderr)
        self.assertEqual(list(home.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
