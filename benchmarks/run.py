"""Prepare clean workspaces and evaluate candidate code; not a security sandbox."""
import argparse
import json
import random
import subprocess
import sys
from pathlib import Path

from fixtures import TASKS

CONFIGS = ("baseline", "ponytail", "kiss")
PASS = "KISS_ACCEPTANCE_CHECK_PASSED"


def prepare(task_id, workspace):
    task = TASKS[task_id]
    workspace.mkdir(parents=True, exist_ok=False)
    (workspace / task.get("artifact", "app.py")).write_text(task["starter"], encoding="utf-8")
    (workspace / "TASK.md").write_text(task["prompt"] + "\n", encoding="utf-8")


def plan(repetitions, seed):
    if repetitions < 1:
        raise ValueError("Repetitions must be positive")
    rows = [{"task_id": task, "configuration": config, "run": run}
            for task in sorted(TASKS) for config in CONFIGS
            for run in range(1, repetitions + 1)]
    random.Random(seed).shuffle(rows)
    return rows


def evaluate(task_id, workspace, configuration, run, timeout=15, review=None):
    task = TASKS[task_id]
    artifact = task.get("artifact", "app.py")
    if not (workspace / artifact).is_file():
        raise ValueError(f"Candidate workspace must contain {artifact}")
    criteria = task.get("review", {})
    review = {} if review is None else review
    if not isinstance(review, dict) or set(review) != set(criteria):
        raise ValueError("Provide exact independent review outcomes for this task")
    for item in review.values():
        if not isinstance(item, dict) or type(item.get("passed")) is not bool or not isinstance(item.get("evidence"), str) or not item["evidence"].strip():
            raise ValueError("Review outcomes require a boolean passed and nonempty evidence")
    if configuration not in CONFIGS or run < 1 or timeout <= 0:
        raise ValueError("Invalid configuration, run or timeout")
    checks = {}
    diagnostics = {}
    for label, script in TASKS[task_id]["checks"].items():
        source = "import sys, os\nsys.path.insert(0, os.getcwd())\n" + script + f"\nprint({PASS!r})\n"
        try:
            result = subprocess.run([sys.executable, "-I", "-B", "-"], input=source,
                                    cwd=workspace, capture_output=True, text=True,
                                    encoding="utf-8", errors="replace", timeout=timeout)
            checks[label] = result.returncode == 0 and PASS in result.stdout.splitlines()
            if not checks[label]:
                diagnostics[label] = {"exit_code": result.returncode, "stderr": result.stderr[-2000:]}
        except subprocess.TimeoutExpired:
            checks[label] = False
            diagnostics[label] = {"timeout_seconds": timeout}
    checks.update({label: item["passed"] for label, item in review.items()})
    return {"task_id": task_id, "configuration": configuration, "run": run,
            "checks": checks, "diagnostics": diagnostics, "review": review}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    make = sub.add_parser("prepare")
    make.add_argument("task", choices=sorted(TASKS))
    make.add_argument("workspace", type=Path)
    schedule = sub.add_parser("plan")
    schedule.add_argument("--repetitions", type=int, default=3)
    schedule.add_argument("--seed", type=int, default=42)
    check = sub.add_parser("evaluate")
    check.add_argument("task", choices=sorted(TASKS))
    check.add_argument("workspace", type=Path)
    check.add_argument("--configuration", required=True, choices=CONFIGS)
    check.add_argument("--run", required=True, type=int)
    check.add_argument("--timeout", type=int, default=15)
    check.add_argument("--review", type=Path, help="Independent review JSON outside candidate workspace")
    check.add_argument("--trusted-disposable-environment", action="store_true", required=True,
                       help="Confirm candidate code will execute in an externally isolated environment")
    args = parser.parse_args()
    if args.command == "prepare":
        prepare(args.task, args.workspace)
    elif args.command == "plan":
        for row in plan(args.repetitions, args.seed):
            print(json.dumps(row))
    else:
        review = json.loads(args.review.read_text(encoding="utf-8")) if args.review else None
        print(json.dumps(evaluate(args.task, args.workspace, args.configuration, args.run, args.timeout, review)))


if __name__ == "__main__":
    main()
