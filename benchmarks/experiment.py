"""Run a balanced plan via an explicitly supplied external agent driver.

This orchestrates trusted local commands; it is not a sandbox or a provider API.
The driver must arrange disposable isolation, fresh sessions and matched settings.
"""
import argparse
import hashlib
import json
import re
import subprocess
import time
from pathlib import Path

from fixtures import TASKS
from run import CONFIGS, prepare


def read_plan(path):
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    return validate_plan(rows)


def key(row):
    task, config, run = row["task_id"], row["configuration"], row["run"]
    if task not in TASKS or config not in CONFIGS or type(run) is not int or run < 1:
        raise ValueError("Invalid run identity")
    return task, config, run


def validate_plan(rows):
    keys = [key(row) for row in rows]
    if not keys or len(set(keys)) != len(keys):
        raise ValueError("Empty plan or duplicate runs")
    tasks = set(task for task, _, _ in keys)
    for task in tasks:
        groups = [{run for t, c, run in keys if t == task and c == config} for config in CONFIGS]
        if not groups[0] or any(g != groups[0] for g in groups):
            raise ValueError(f"Unmatched planned runs for {task}")
    return rows


def directory(row):
    task, config, run = key(row)
    return f"{task}--{config}--{run}"


def validate_profiles(profiles):
    if set(profiles) != set(CONFIGS):
        raise ValueError("Provide exactly baseline, ponytail and kiss profiles")
    common = ("host", "host_version", "model", "driver_revision", "settings_id")
    for profile in profiles.values():
        for field in common:
            if not isinstance(profile.get(field), str) or not profile[field].strip():
                raise ValueError(f"Missing profile field: {field}")
        argv = profile.get("argv")
        if not isinstance(argv, list) or not argv or any(not isinstance(x, str) or not x for x in argv):
            raise ValueError("Driver argv must be a non-empty array of strings")
    for field in (*common, "argv"):
        if any(profiles[c][field] != profiles["baseline"][field] for c in CONFIGS):
            raise ValueError(f"Unmatched experiment profile: {field}")
    if profiles["baseline"].get("skill_revision") is not None:
        raise ValueError("Baseline must declare no skill revision")
    for config in ("ponytail", "kiss"):
        rev = profiles[config].get("skill_revision")
        if not isinstance(rev, str) or not re.fullmatch(r"[0-9a-f]{40}", rev):
            raise ValueError("Pin skill revisions to full Git commit SHAs")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def execute(rows, profiles, root, timeout):
    validate_plan(rows)
    validate_profiles(profiles)
    if timeout <= 0:
        raise ValueError("Timeout must be positive")
    root.mkdir(parents=True, exist_ok=False)
    for row in rows:
        task, config, run = key(row)
        job = root / directory(row)
        workspace = job / "candidate"
        prepare(task, workspace)
        profile = profiles[config]
        # The driver is trusted and receives only the explicitly selected profile.
        # It is responsible for a fresh isolated session and exact skill revision.
        started = time.monotonic()
        result = {"task_id": task, "configuration": config, "run": run,
                  "profile": {k: profile.get(k) for k in ("host", "host_version", "model", "driver_revision", "settings_id", "skill_revision")},
                  "task_sha256": digest(workspace / "TASK.md")}
        try:
            completed = subprocess.run(
                [*profile["argv"], "--workspace", str(workspace.resolve()),
                 "--configuration", config, "--skill-revision", profile.get("skill_revision") or "none"],
                cwd=workspace, timeout=timeout, check=False,
                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            result.update(status="completed" if completed.returncode == 0 else "failed",
                          exit_code=completed.returncode)
        except subprocess.TimeoutExpired:
            result["status"] = "timeout"
        except OSError:
            result["status"] = "launch_failed"
        result["elapsed_seconds"] = round(time.monotonic() - started, 6)
        (job / "execution.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("profiles", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--timeout", type=int, default=900)
    parser.add_argument("--trusted-driver-and-external-isolation", action="store_true", required=True,
                        help="Acknowledge this runner executes trusted drivers, not isolated by Python")
    args = parser.parse_args()
    execute(read_plan(args.plan), json.loads(args.profiles.read_text(encoding="utf-8")), args.output, args.timeout)


if __name__ == "__main__":
    main()
