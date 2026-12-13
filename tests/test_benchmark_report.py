"""Test the reporting contract using synthetic outcomes, not agent measurements."""
import importlib.util
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("kiss_report", Path(__file__).resolve().parents[1] / "benchmarks" / "report.py")
report = importlib.util.module_from_spec(spec)
spec.loader.exec_module(report)
SCENARIOS = [{"id": "example", "checks": ["correct", "secure"]}]


def run(config, secure=True):
    return {"task_id": "example", "configuration": config, "run": 1,
            "checks": {"correct": True, "secure": secure}}


class BenchmarkReportTests(unittest.TestCase):
    def test_failure_is_counted(self):
        result = report.summarize([run("kiss", False), run("baseline"), run("ponytail")], SCENARIOS)
        self.assertEqual(result["totals"]["kiss"], {"passed": 0, "runs": 1})

    def test_missing_group_is_rejected(self):
        with self.assertRaises(ValueError):
            report.summarize([run("kiss"), run("baseline")], SCENARIOS)

    def test_duplicates_are_rejected(self):
        with self.assertRaises(ValueError):
            report.summarize([run("kiss"), run("kiss")], SCENARIOS)

    def test_missing_check_is_rejected(self):
        row = run("kiss")
        del row["checks"]["secure"]
        with self.assertRaises(ValueError):
            report.summarize([row], SCENARIOS)

    def test_complete_plan_required_when_supplied(self):
        rows = [run("kiss"), run("baseline"), run("ponytail")]
        plan = [{k: row[k] for k in ("task_id", "configuration", "run")} for row in rows]
        self.assertEqual(report.summarize(rows, SCENARIOS, plan)["totals"]["kiss"]["runs"], 1)
        with self.assertRaises(ValueError):
            report.summarize(rows, SCENARIOS, plan + [{**plan[0], "run": 2}])

    def test_equal_counts_with_different_run_ids_rejected(self):
        rows = [run("kiss"), run("baseline"), run("ponytail")]
        rows[0]["run"] = 2
        with self.assertRaises(ValueError):
            report.summarize(rows, SCENARIOS)
