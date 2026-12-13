"""Resolve an explicit, reviewed preview release plan against the main commit."""
import json
import re
import subprocess
from pathlib import Path


def resolve(plan, head, version_at, is_ancestor):
    if not isinstance(plan, list) or not plan:
        raise ValueError("Expected a non-empty release plan")
    if not re.fullmatch(r"[0-9a-f]{40}", head):
        raise ValueError("Invalid main commit")
    resolved = []
    previous = None
    for entry in plan:
        version = entry["version"]
        revision = entry["revision"]
        if not isinstance(version, str) or not re.fullmatch(r"0\.(0|[1-9]\d*)\.(0|[1-9]\d*)", version):
            raise ValueError("Only exact preview versions are accepted")
        number = tuple(map(int, version.split(".")))
        if previous is not None and number <= previous:
            raise ValueError("Versions must be unique and ascending")
        previous = number
        if revision == "current":
            revision = head
        if not isinstance(revision, str) or not re.fullmatch(r"[0-9a-f]{40}", revision):
            raise ValueError("Require a full commit SHA or current")
        if not is_ancestor(revision, head):
            raise ValueError(f"{revision} is not reachable from reviewed main")
        if version_at(revision) != version:
            raise ValueError(f"VERSION mismatch at {revision}")
        resolved.append({"version": version, "sha": revision})
    return resolved


def git(*args):
    return subprocess.check_output(["git", *args], text=True, encoding="utf-8").strip()


def ancestor(revision, head):
    return subprocess.run(["git", "merge-base", "--is-ancestor", revision, head],
                          check=False).returncode == 0


if __name__ == "__main__":
    plan = json.loads(Path(".github/release-plan.json").read_text(encoding="utf-8"))
    print(json.dumps(resolve(plan, git("rev-parse", "HEAD"),
                             lambda revision: git("show", f"{revision}:VERSION"),
                             ancestor), separators=(",", ":")))
