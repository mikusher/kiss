"""Summarize observed runs; this does not execute agents or infer missing results."""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

CONFIGS = {"baseline", "ponytail", "kiss"}


def summarize(rows, scenarios):
    expected = {s["id"]: set(s["checks"]) for s in scenarios}
    groups = defaultdict(list)
    seen = set()
    for row in rows:
        key = (row["task_id"], row["configuration"], row["run"])
        if key in seen or key[0] not in expected or key[1] not in CONFIGS:
            raise ValueError(f"Duplicate or unknown run: {key}")
        seen.add(key)
        checks = row["checks"]
        if set(checks) != expected[key[0]] or any(type(v) is not bool for v in checks.values()):
            raise ValueError(f"Missing, unknown or invalid check outcomes: {key}")
        groups[(key[0], key[1])].append(all(checks.values()))
    if not groups:
        raise ValueError("No observed runs")
    tasks = sorted({task for task, _ in groups})
    for task in tasks:
        counts = [len(groups.get((task, config), [])) for config in sorted(CONFIGS)]
        if not counts[0] or len(set(counts)) != 1:
            raise ValueError(f"Unmatched configuration run counts for {task}")
    totals = Counter()
    passes = Counter()
    per_task = {}
    for (task, config), outcomes in sorted(groups.items()):
        totals[config] += len(outcomes)
        passes[config] += sum(outcomes)
        per_task.setdefault(task, {})[config] = {"passed": sum(outcomes), "runs": len(outcomes)}
    return {
        "scope": "Observed acceptance outcomes only; not a controlled comparison by itself",
        "tasks": per_task,
        "totals": {c: {"passed": passes[c], "runs": totals[c]} for c in sorted(CONFIGS)},
    }


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python benchmarks/report.py observed-runs.jsonl")
    scenarios = json.loads(Path(__file__).with_name("scenarios.json").read_text(encoding="utf-8"))
    rows = [json.loads(line) for line in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if line.strip()]
    print(json.dumps(summarize(rows, scenarios), indent=2))


if __name__ == "__main__":
    main()
