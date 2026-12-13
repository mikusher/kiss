"""Batch collection tests with synthetic execution records."""
import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "benchmarks"))
from collect import collect
from experiment import directory
from fixtures import TASKS
from run import CONFIGS, prepare


class CollectTests(unittest.TestCase):
    def test_failed_missing_and_reviewed_runs_retained(self):
        rows = [{"task_id": "architecture", "configuration": c, "run": 1} for c in CONFIGS]
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            reviews = root / "reviews"
            reviews.mkdir()
            for row, status in zip(rows[:2], ("failed", "completed")):
                job = root / directory(row)
                prepare(row["task_id"], job / "candidate")
                (job / "execution.json").write_text(json.dumps(dict(row, status=status)), encoding="utf-8")
            with self.assertRaises(ValueError):
                collect(rows, root, reviews)
            review = {k: {"passed": False, "evidence": "Synthetic failed review"}
                      for k in TASKS["architecture"]["review"]}
            (reviews / (directory(rows[1]) + ".json")).write_text(json.dumps(review), encoding="utf-8")
            results = collect(rows, root, reviews)
            self.assertEqual(len(results), 3)
            self.assertEqual([r["execution"]["status"] for r in results],
                             ["failed", "completed", "missing_record"])
            self.assertTrue(all(not any(r["checks"].values()) for r in results))
            self.assertEqual(results[1]["review"], review)
