"""Synthetic driver contract tests; no actual agent invocation."""
import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "benchmarks"))
from experiment import execute, validate_plan, validate_profiles
from run import CONFIGS


def profiles(argv):
    return {c: {"argv": argv, "host": "synthetic", "host_version": "1",
                "model": "none", "driver_revision": "test", "settings_id": "same",
                "skill_revision": None if c == "baseline" else ("a" if c == "kiss" else "b") * 40}
            for c in CONFIGS}


def rows():
    return [{"task_id": "cache", "configuration": c, "run": 1} for c in CONFIGS]


class ExperimentTests(unittest.TestCase):
    def test_matched_profiles_and_plan(self):
        validate_plan(rows())
        with self.assertRaises(ValueError):
            validate_plan(rows()[:-1])
        with self.assertRaises(ValueError):
            validate_plan(rows() + rows())
        data = profiles(["driver"])
        data["kiss"]["model"] = "different"
        with self.assertRaises(ValueError):
            validate_profiles(data)

    def test_driver_failures_retained_and_workspaces_distinct(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            driver = root / "driver.py"
            driver.write_text(
                "import sys, pathlib\n"
                "assert pathlib.Path('TASK.md').is_file()\n"
                "assert pathlib.Path('app.py').is_file()\n"
                "config = sys.argv[sys.argv.index('--configuration') + 1]\n"
                "raise SystemExit(7 if config == 'kiss' else 0)\n", encoding="utf-8")
            output = root / "experiment"
            execute(rows(), profiles([sys.executable, str(driver)]), output, 10)
            records = [json.loads(p.read_text(encoding="utf-8")) for p in output.glob("*/execution.json")]
            self.assertEqual(len(records), 3)
            self.assertEqual({r["configuration"]: r["status"] for r in records},
                             {"baseline": "completed", "ponytail": "completed", "kiss": "failed"})
            self.assertEqual(len(list(output.glob("*/candidate/TASK.md"))), 3)
            with self.assertRaises(FileExistsError):
                execute(rows(), profiles([sys.executable, str(driver)]), output, 10)
