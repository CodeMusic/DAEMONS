#!/usr/bin/env python3
"""python3 tools/test_testhome.py -- T-910: testhome.isolate() knows every home a tool fixes when first imported,
points each where the tool itself would, and keeps both to the calling file's tests. Each tool is imported in a child
whose home is a scratch folder: nothing here reaches the real ~/.daemons."""
import ast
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
    """Python in a child, its home a fresh scratch folder and no $DAEMONS_HOME of ours: returns the run and that home."""
    home = Path(tempfile.mkdtemp())
    keep = {k: v for k, v in os.environ.items() if k not in ("DAEMONS_HOME", "REDMINE_ENV", "PYTHONPATH")}
    run = subprocess.run([sys.executable, *args], cwd=cwd, capture_output=True, text=True, timeout=120,
                         env={**keep, "HOME": str(home), "PYTHONPATH": str(TOOLS), **env})
    return run, home


def fixed_at_import():
    """(tool, name) for each name a tool sets at its top level from $DAEMONS_HOME, or from another tool's fixed home."""
    trees = {p.stem: ast.parse(p.read_text(), str(p)) for p in sorted(TOOLS.glob("*.py")) if not p.stem.startswith("test")}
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
                reads = any(isinstance(n, ast.Constant) and n.value == "DAEMONS_HOME" for n in parts) or any(
                    isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name)
                    and (aliases[tool].get(n.value.id), n.attr) in found for n in parts)
                for t in (node.targets if isinstance(node, ast.Assign) else [node.target]):
                    if reads and isinstance(t, ast.Name) and (tool, t.id) not in found:
                        found.add((tool, t.id))
                        grew = True
    return found


class Isolate(unittest.TestCase):
    def test_it_knows_every_home_a_tool_fixes_when_first_imported(self):
        self.assertEqual(fixed_at_import(), set(th.FIXED))

    def test_it_points_each_where_the_tool_itself_would(self):
        given = Path(tempfile.mkdtemp())
        code = (f"import json, importlib; print(json.dumps({{f'{{t}}.{{n}}': str(getattr(importlib.import_module(t), n))"
                f" for t, n in {sorted(th.FIXED)!r}}}))")
        run, home = child(["-c", code], DAEMONS_HOME=str(given))
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(json.loads(run.stdout), {f"{t}.{n}": str(at(given)) for (t, n), at in th.FIXED.items()})
        self.assertEqual(list(home.iterdir()), [])

    def test_its_home_lasts_only_until_the_calling_files_last_test(self):
        d = Path(tempfile.mkdtemp())
        (d / "test_first.py").write_text(textwrap.dedent("""\
            import os, unittest
            from unittest import mock
            import caretaker, metronome, testhome

            def setUpModule():
                global HOME
                HOME = testhome.isolate()

            class First(unittest.TestCase):
                def test_a_stopall_in_a_test(self):   # test_caretaker and test_crashtriage stop all their patches so
                    mock.patch.stopall()

                def test_its_own_home_still(self):
                    self.assertEqual((os.environ["DAEMONS_HOME"], metronome.HOME, caretaker.HOME), (str(HOME), HOME, HOME))
            """))
        (d / "test_later.py").write_text(textwrap.dedent("""\
            import os, unittest
            from pathlib import Path
            import caretaker, metronome

            class Later(unittest.TestCase):
                def test_the_real_home_again(self):
                    self.assertIsNone(os.environ.get("DAEMONS_HOME"))   # never assertNotIn: it prints the whole environment
                    self.assertEqual((metronome.HOME, caretaker.HOME), (Path.home() / ".daemons",) * 2)
            """))
        run, home = child(["-m", "unittest", "-v", "test_first", "test_later"], cwd=d)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn("Ran 3 tests", run.stderr)
        self.assertEqual(list(home.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
