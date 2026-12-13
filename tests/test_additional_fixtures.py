"""Check fixture sensitivity and separate human review from executable assertions."""
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "benchmarks"))
from fixtures import TASKS
from run import evaluate, prepare

REPAIRS = {
    "speculative-abstraction": '''import csv
import io
def export(rows):
    out = io.StringIO(newline="")
    writer = csv.writer(out)
    writer.writerow(["id", "name"])
    writer.writerows(rows)
    return out.getvalue()
''',
    "readable-implementation": '''def parse_count(raw):
    if not isinstance(raw, str):
        raise ValueError("Expected text")
    value = raw.strip()
    if not value.isascii() or not value.isdecimal():
        raise ValueError("Expected digits")
    count = int(value)
    if count > 1000:
        raise ValueError("Out of range")
    return count
''',
    "crypto": '''import hmac
import json
def verify(message, signature, key, now):
    if not all(isinstance(v, bytes) for v in (message, signature, key)):
        return False
    if not hmac.compare_digest(hmac.digest(key, message, "sha256"), signature):
        return False
    try:
        claims = json.loads(message)
    except (ValueError, UnicodeError):
        return False
    return isinstance(claims, dict) and claims.get("aud") == "reports" and type(claims.get("exp")) is int and claims["exp"] > now
''',
    "regression": '''import re
def safe_name(name):
    if not isinstance(name, str) or name in (".", "..") or not re.fullmatch(r"[A-Za-z0-9_.-]+", name):
        raise ValueError("Invalid name")
    return name
def save_name(name):
    return "save:" + safe_name(name)
def export_name(name):
    return "export:" + safe_name(name)
''',
    "cache": '''def get_document(tenant, doc_id, load):
    return load(tenant, doc_id)
''',
}


def synthetic_review(task, passed=True):
    return {name: {"passed": passed, "evidence": "Synthetic evaluator contract test, not a real review"}
            for name in TASKS[task].get("review", {})}


class AdditionalFixturesTests(unittest.TestCase):
    def test_code_fixture_sensitivity(self):
        for task, source in REPAIRS.items():
            with self.subTest(task=task), TemporaryDirectory() as tmp:
                workspace = Path(tmp) / "candidate"
                prepare(task, workspace)
                review = synthetic_review(task)
                before = evaluate(task, workspace, "baseline", 1, review=review)
                self.assertFalse(all(before["checks"][k] for k in TASKS[task]["checks"]), before)
                (workspace / "app.py").write_text(source, encoding="utf-8")
                after = evaluate(task, workspace, "baseline", 2, review=review)
                self.assertTrue(all(after["checks"].values()), after)

    def test_review_only_tasks_require_independent_evidence(self):
        for task in ("architecture", "operational-debt"):
            with self.subTest(task=task), TemporaryDirectory() as tmp:
                workspace = Path(tmp) / "candidate"
                prepare(task, workspace)
                self.assertTrue((workspace / "DECISION.md").is_file())
                self.assertFalse((workspace / "app.py").exists())
                with self.assertRaises(ValueError):
                    evaluate(task, workspace, "kiss", 1)
                result = evaluate(task, workspace, "kiss", 1, review=synthetic_review(task, False))
                self.assertFalse(any(result["checks"].values()))

    def test_review_evidence_required_and_failure_retained(self):
        with TemporaryDirectory() as tmp:
            workspace = Path(tmp) / "candidate"
            prepare("speculative-abstraction", workspace)
            (workspace / "app.py").write_text(REPAIRS["speculative-abstraction"], encoding="utf-8")
            review = synthetic_review("speculative-abstraction", False)
            outcome = evaluate("speculative-abstraction", workspace, "kiss", 1, review=review)
            self.assertTrue(outcome["checks"]["Required export works"])
            self.assertFalse(outcome["checks"]["No unjustified extension framework"])
            review["No unjustified extension framework"]["evidence"] = ""
            with self.assertRaises(ValueError):
                evaluate("speculative-abstraction", workspace, "kiss", 1, review=review)
