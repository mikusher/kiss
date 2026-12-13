"""Collect every planned run after external isolation and independent review."""
import argparse
import json
from pathlib import Path

from experiment import directory, key, read_plan, validate_plan
from fixtures import TASKS
from run import evaluate


def collect(rows, root, reviews, timeout=15):
    validate_plan(rows)
    outcomes = []
    for row in rows:
        task_id, config, run = key(row)
        name = directory(row)
        job = root / name
        task = TASKS[task_id]
        labels = set(task["checks"]) | set(task.get("review", {}))
        record = job / "execution.json"
        if record.is_file():
            execution = json.loads(record.read_text(encoding="utf-8"))
            if key(execution) != key(row):
                raise ValueError(f"Mismatched execution identity: {name}")
        else:
            execution = dict(row, status="missing_record")
        status = execution.get("status")
        if status not in {"completed", "failed", "timeout", "launch_failed", "missing_record"}:
            raise ValueError(f"Unknown execution status: {name}")
        workspace = job / "candidate"
        artifact = workspace / task.get("artifact", "app.py")
        if status != "completed" or not artifact.is_file():
            reason = status if status != "completed" else "missing_artifact"
            result = dict(row, checks={label: False for label in sorted(labels)},
                          diagnostics={"run_failure": reason})
        else:
            review = None
            if task.get("review"):
                path = reviews / (name + ".json")
                if not path.is_file():
                    raise ValueError(f"Independent review is missing: {name}")
                review = json.loads(path.read_text(encoding="utf-8"))
            result = evaluate(task_id, workspace, config, run, timeout, review)
        result["execution"] = execution
        outcomes.append(result)
    return outcomes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("experiment", type=Path)
    parser.add_argument("reviews", type=Path)
    parser.add_argument("--timeout", type=int, default=15)
    parser.add_argument("--trusted-disposable-environment", action="store_true", required=True,
                        help="Acknowledge candidate execution requires external isolation")
    args = parser.parse_args()
    for row in collect(read_plan(args.plan), args.experiment, args.reviews, args.timeout):
        print(json.dumps(row))


if __name__ == "__main__":
    main()
