# Evaluation protocol

No KISS benchmark results have been produced. This protocol defines how to evaluate, not a claim of effectiveness.

Compare three configurations: no skill, pinned Ponytail, and pinned KISS. Use the same model version, agent host, tools, resource limits, starting repository snapshots, task prompts and acceptance tests. Record all revisions and settings. Randomize run order, repeat runs, reset state and retain failed runs. Avoid exposing hidden tests to the agent.

Use the synthetic scenario catalog in [scenarios.json](scenarios.json) to construct executable fixtures and independent acceptance tests. A scenario catalog is not an executable benchmark.

Evaluate functional and security acceptance gates first. Report failures separately; never count a broken solution as a successful simplification. Measure relevant complexity dimensions, changed lines, dependencies, architecture changes, test quality and operational burden. Record token usage, wall time and actual costs only where the host exposes them. Do not treat these proxies as equivalent to maintainability.

Use a documented human rubric or independent checks for clarity and design tradeoffs; blind reviewers to configuration where feasible. Report per-task outcomes, run counts, uncertainty and limitations. Do not cherry-pick or reuse upstream numbers.

Future work: create fixtures, an isolated runner, independent assertions and reproducible reports before publishing comparative results.
