"""Check isolation and ownership rules without starting Docker."""

from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import run_tests as runner


class RunFiles(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        target = patch.object(runner, "ROOT", str(self.root))
        target.start()
        self.addCleanup(target.stop)
        self.runs = runner.work_root()

    def invoke(self, problem="1000", passed=True, keep=False):
        with patch.object(runner, "run_problem", return_value=passed):
            self.assertEqual(runner.run_isolated(problem, "", False, keep), passed)

    def test_only_success_is_deleted(self):
        self.invoke()
        self.assertEqual(list(self.runs.iterdir()), [])
        self.invoke(passed=False)
        self.invoke(keep=True)
        self.invoke("1001", keep=True)
        self.assertEqual(len(list(self.runs.iterdir())), 3)
        runner.clean(["1000"])
        self.assertEqual(len(list(self.runs.glob("saved-1001-*"))), 1)
        runner.clean([])
        self.assertEqual(list(self.runs.iterdir()), [])

    def test_unowned_and_live_directories_survive(self):
        def during(*args):
            runner.clean([])
            self.assertTrue(Path(runner.WORK, "build_and_run.sh").exists())
            return True

        scratch = self.runs / ("saved-1000-" + "0" * 32)
        scratch.mkdir(parents=True)
        (scratch / "draft.py").write_text("pass", encoding="ascii")
        with patch.object(runner, "run_problem", side_effect=during):
            runner.run_isolated("1000", "", False, False)
        self.assertTrue((scratch / "draft.py").exists())

    def test_refuse_substituted_run(self):
        self.invoke(keep=True)
        saved = next(self.runs.iterdir())
        (saved / ".owner").write_text("wrong", encoding="ascii")
        with self.assertRaises(ValueError):
            runner.clean([])
        self.assertTrue(saved.exists())

    def test_refuse_link(self):
        self.invoke(keep=True)
        path = next(self.runs.iterdir())
        outside = self.root / "not-a-run"
        outside.mkdir()
        try:
            (path / "redirect").symlink_to(outside, target_is_directory=True)
        except OSError as error:
            self.skipTest(str(error))
        with self.assertRaises(ValueError):
            runner.clean([])
        self.assertTrue(outside.is_dir())
