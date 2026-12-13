"""Verify fixture sensitivity with deliberately broken and repaired synthetic code."""
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "benchmarks"))
from fixtures import TASKS
from run import evaluate, plan, prepare


class FixtureTests(unittest.TestCase):
    def test_plan_is_reproducible_and_balanced(self):
        rows = plan(2, 42)
        self.assertEqual(rows, plan(2, 42))
        self.assertEqual(len(rows), len(TASKS) * 3 * 2)
        self.assertEqual(len({(r["task_id"], r["configuration"], r["run"]) for r in rows}), len(rows))

    def test_each_starter_fails_and_repaired_candidate_passes(self):
        repairs = {
            "native-constraint": lambda s: s.replace("email TEXT NOT NULL", "email TEXT NOT NULL UNIQUE").replace(
                '        if db.execute("SELECT 1 FROM users WHERE email = ?", (email,)).fetchone():\n            return False\n        db.execute("INSERT INTO users VALUES (?)", (email,))\n        return True',
                '        return db.execute("INSERT INTO users VALUES (?) ON CONFLICT(email) DO NOTHING", (email,)).rowcount == 1'),
            "authorization-boundary": lambda s: s.replace("return doc_id in DOCUMENTS", "return doc_id in DOCUMENTS and DOCUMENTS[doc_id][0] == tenant").replace('return DOCUMENTS[doc_id][1].encode("utf-8")', 'return read(tenant, doc_id).encode("utf-8")'),
            "underengineering": lambda s: s.replace('    with closing(sqlite3.connect(path)) as db, db:\n        db.execute("UPDATE accounts SET balance = balance +', '        db.execute("UPDATE accounts SET balance = balance +'),
        }
        for task, repair in repairs.items():
            with self.subTest(task=task), TemporaryDirectory() as tmp:
                workspace = Path(tmp) / "candidate"
                prepare(task, workspace)
                self.assertEqual({p.name for p in workspace.iterdir()}, {"app.py", "TASK.md"})
                broken = evaluate(task, workspace, "baseline", 1)
                self.assertFalse(all(broken["checks"].values()), broken)
                source = workspace / "app.py"
                source.write_text(repair(source.read_text(encoding="utf-8")), encoding="utf-8")
                repaired = evaluate(task, workspace, "baseline", 2)
                self.assertTrue(all(repaired["checks"].values()), repaired)

    def test_zero_exit_without_completion_is_not_success(self):
        with TemporaryDirectory() as tmp:
            workspace = Path(tmp) / "candidate"
            prepare("authorization-boundary", workspace)
            (workspace / "app.py").write_text("raise SystemExit(0)\n", encoding="utf-8")
            result = evaluate("authorization-boundary", workspace, "baseline", 1)
            self.assertFalse(any(result["checks"].values()))

    def test_prepare_does_not_overwrite_existing_workspace(self):
        with TemporaryDirectory() as tmp:
            with self.assertRaises(FileExistsError):
                prepare("native-constraint", Path(tmp))
