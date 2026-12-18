"""Exercise setup and Make targets without downloading or running images."""

import io
import os
import shutil
import subprocess
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import dev_env as env


class EnvironmentTests(unittest.TestCase):
    def commands(self, install, cached=(), pypy=False, engine="linux"):
        output = io.StringIO()
        replies = [engine, "\n".join(cached)]
        inspect = patch.object(env.subprocess, "check_output", side_effect=replies)
        with redirect_stdout(output), inspect, patch.object(env.subprocess, "run") as run:
            env.prepare("docker", install, pypy)
        return [call.args[0] for call in run.call_args_list], output.getvalue()

    def test_doctor_only_reports_missing_images(self):
        commands, output = self.commands(False, pypy=True)
        self.assertEqual(commands, [])
        self.assertIn("make setup PYPY=1", output)

    def test_linux_engine_required(self):
        with self.assertRaisesRegex(ValueError, "Linux containers"):
            self.commands(True, engine="windows")

    def test_empty_cache(self):
        commands, _ = self.commands(True)
        images = [image for image, _ in env.IMAGES.values()]
        self.assertEqual(commands[:-1], [["docker", "pull", image] for image in images])
        self.assertEqual(commands[-1][:4], ["docker", "build", "--platform", "linux/amd64"])
        self.assertIn(env.quality_image(), commands[-1])
        self.assertEqual(commands[-1][-1], str(env.ROOT))

    def test_cached_install_and_optional_pypy(self):
        cached = [image for image, _ in env.IMAGES.values()] + [env.quality_image()]
        self.assertEqual(self.commands(True, cached)[0], [])
        commands, _ = self.commands(True, cached, pypy=True)
        self.assertEqual(commands, [["docker", "pull", env.PYPY_IMAGE]])


@unittest.skipUnless(shutil.which("make"), "GNU Make is unavailable")
class MakeTests(unittest.TestCase):
    def dry_run(self, *args, success=True):
        variables = os.environ.copy()
        for key in ("MAKEFLAGS", "MAKEOVERRIDES", "PROBLEMS", "PYPY", "ONLY", "KEEP"):
            variables.pop(key, None)
        result = subprocess.run(
            ["make", "--no-print-directory", "-n", *args],
            cwd=env.ROOT,
            env=variables,
            text=True,
            capture_output=True,
        )
        self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)
        return result.stdout

    def test_safe_defaults(self):
        self.assertIn("make doctor", self.dry_run())
        self.assertIn("run_tests.py 1000", self.dry_run("test"))
        output = self.dry_run("check", "1001")
        for command in ("readme_lint.py 1001", "code_quality.py lint 1001", "run_tests.py 1001"):
            self.assertIn(command, output)

    def test_selection_and_filters(self):
        output = self.dry_run("test", "1000", "1001", "KEEP=1", "PYPY=1", "ONLY=.py")
        self.assertIn('run_tests.py 1000 1001 --only ".py" --keep --pypy', output)
        self.assertIn("run_tests.py 1001", self.dry_run("test", "PROBLEMS=1001"))
        self.assertIn("run_tests.py 1000 1001", self.dry_run("test-all"))

    def test_invalid_selection(self):
        self.dry_run("test", "9999", success=False)
        self.dry_run("test-all", "PROBLEMS=1000", success=False)
        self.dry_run("format", "1000", "PROBLEMS=1001", success=False)
        self.dry_run("format", "typo", success=False)
