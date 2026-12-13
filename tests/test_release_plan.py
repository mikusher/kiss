"""Preview publication plan contract tests; no GitHub write operations."""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("release_plan", Path(__file__).resolve().parents[1] / "scripts/release_plan.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
OLD = "a" * 40
HEAD = "b" * 40


class ReleasePlanTests(unittest.TestCase):
    def resolve(self, plan):
        return module.resolve(plan, HEAD, {OLD: "0.1.0", HEAD: "0.2.0"}.__getitem__,
                              lambda sha, head: sha in {OLD, HEAD} and head == HEAD)

    def test_ordered_pinned_releases(self):
        self.assertEqual(self.resolve([{"version": "0.1.0", "revision": OLD},
                                       {"version": "0.2.0", "revision": "current"}]),
                         [{"version": "0.1.0", "sha": OLD},
                          {"version": "0.2.0", "sha": HEAD}])

    def test_invalid_plans(self):
        for plan in ([], [{"version": "1.0.0", "revision": HEAD}],
                     [{"version": "0.2.0", "revision": OLD}],
                     [{"version": "0.1.0", "revision": "main"}],
                     [{"version": "0.1.0", "revision": "c" * 40}],
                     [{"version": "0.2.0", "revision": HEAD}, {"version": "0.1.0", "revision": OLD}],
                     [{"version": "0.1.0", "revision": OLD}, {"version": "0.1.0", "revision": OLD}]):
            with self.subTest(plan=plan), self.assertRaises(ValueError):
                self.resolve(plan)
