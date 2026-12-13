# Evaluation protocol

No KISS benchmark results have been produced. This protocol defines how to evaluate, not a claim of effectiveness.

Compare three configurations: no skill, pinned Ponytail, and pinned KISS. Use the same model version, agent host, tools, resource limits, starting repository snapshots, task prompts and acceptance tests. Record all revisions and settings. Randomize run order, repeat runs, reset state and retain failed runs. Avoid exposing hidden tests to the agent.

The synthetic scenario catalog in [scenarios.json](scenarios.json) contains ten scenarios. Three have executable fixtures in [fixtures.py](fixtures.py); the remaining seven are design/evaluation candidates, not executable benchmarks.

Evaluate functional and security acceptance gates first. Report failures separately; never count a broken solution as a successful simplification. Measure relevant complexity dimensions, changed lines, dependencies, architecture changes, test quality and operational burden. Record token usage, wall time and actual costs only where the host exposes them. Do not treat these proxies as equivalent to maintainability.

Use a documented human rubric or independent checks for clarity and design tradeoffs; blind reviewers to configuration where feasible. Report per-task outcomes, run counts, uncertainty and limitations. Do not cherry-pick or reuse upstream numbers.

Future work: extend executable coverage, automate supported agent invocations in isolated environments, and collect reproducible results before publishing comparative claims.

## Reporting observed runs

After executing real tasks with independent acceptance checks, record each run as one JSON object per line with task_id, configuration (baseline, ponytail or kiss), run (unique within task/configuration), and checks (a mapping of exact scenario check labels to booleans). Keep experiment provenance and raw evidence alongside the input. Run:

```sh
python benchmarks/report.py observed-runs.jsonl
```

The reporter rejects missing checks, duplicates and unequal run counts across configurations for each included task. It reports pass counts, not invented scores or savings. It does not prove that the environments were matched or that acceptance checks were independently executed. The current harness covers three tasks; it does not invoke agents automatically.

## Run the initial executable suite

The standard-library harness in [run.py](run.py) covers registration uniqueness, tenant authorization and transactional writes. It produces acceptance outcomes compatible with report.py. Run its fixture self-tests from the repository root:

```sh
python -m unittest discover -s tests -p test_fixtures.py -v
python benchmarks/run.py plan --repetitions 3 --seed 42 > plan.jsonl
```

For each planned row, prepare a **new** candidate directory outside the benchmark checkout:

```sh
python benchmarks/run.py prepare native-constraint /tmp/kiss-candidate-001
```

Give the selected agent only the candidate directory and TASK.md. Use a fresh session with the planned configuration and record model, host, skill revisions, tools, budget and elapsed time. Do not expose the evaluator or reference repairs to the agent. The fixtures are public; this is not a hidden holdout against a motivated agent.

After the agent finishes, copy the candidate into a disposable isolated evaluation environment with no secrets, restricted network and bounded resources. The harness executes candidate Python code with the evaluator's operating-system permissions. Python isolated mode and subprocess timeouts are **not a security sandbox**; they do not prevent arbitrary file access, subprocess creation, network access or deliberate test tampering. The acknowledgement flag does not create isolation.

```sh
python benchmarks/run.py evaluate native-constraint /tmp/kiss-candidate-001 --configuration kiss --run 1 --trusted-disposable-environment >> observed-runs.jsonl
python benchmarks/report.py observed-runs.jsonl
```

The reporter requires equal run counts for all three configurations per included task. Retain all failures, including failed agent runs; if no candidate can be evaluated, record all task checks as false and separately preserve the execution failure and provenance. Do not report the fixture self-tests as agent benchmark results. The current runner prepares and evaluates workspaces; agent invocation, environmental isolation and independent human review are explicit external steps.
