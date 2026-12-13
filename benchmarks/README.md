# KISS evaluation protocol

No comparative KISS agent results have been produced. Compare baseline (no skill), pinned Ponytail and pinned KISS, using the same model version, host, tools, settings, task prompts, resource limits and acceptance criteria. Randomize run order, repeat, reset state and retain all failures.

All ten catalog scenarios have prepared workspaces: eight code tasks with executable checks and two decision-document tasks with manual rubrics. Some code tasks also require human review. See [scenarios.json](scenarios.json), [fixtures.py](fixtures.py) and [additional_fixtures.py](additional_fixtures.py). Do not use line count as proof of maintainability, nor report reference repairs as agent results.

## Run the experiment

From the repository root:

```sh
python -m unittest discover -s tests -v
python benchmarks/run.py plan --repetitions 3 --seed 42 > plan.jsonl
```

This plans 90 runs (10 tasks x 3 configurations x 3 repetitions). The [experiment runner](experiment.py) automates invocation of a trusted external driver:

```sh
python benchmarks/experiment.py plan.jsonl profiles.json experiment-output --trusted-driver-and-external-isolation
```

Supply profiles.json with exactly baseline, ponytail, kiss objects. Each has identical argv (array of strings naming a trusted executable/driver), host, host_version, model, driver_revision, settings_id; skill_revision is null for baseline and a full reviewed Git SHA for the other two. Do not put credentials in the file. The driver receives --workspace, --configuration and --skill-revision, creates a fresh session in an externally isolated environment and exposes only the intended skill and task. It returns zero on completed invocation, nonzero on failure. Use a reviewed driver and a disposable account/profile; the runner does not implement a provider CLI or independently verify its behavior. Do not enable permission bypass flags. Driver stdout/stderr are discarded by the harness; keep sanitized host logs/usage in an independent evidence store. Each run gets a fresh candidate directory, execution status, elapsed time and declared provenance. A process timeout is not a process-tree/resource sandbox.

For manual invocation, use python benchmarks/run.py prepare TASK_ID NEW_DIRECTORY. The public fixtures are not a hidden holdout against a motivated agent. Do not give the agent access to the evaluator, reference repairs or review records.

## Evaluate

Copy candidate artifacts into an externally isolated disposable evaluation environment with no secrets, restricted network and bounded resources. The evaluator executes candidate Python with its operating-system permissions. Isolated Python mode and timeouts are not a security sandbox, and candidate code can deliberately spoof in-process tests. The acknowledgement flag does not create isolation.

```sh
python benchmarks/run.py evaluate native-constraint experiment-output/native-constraint--kiss--1/candidate --configuration kiss --run 1 --trusted-disposable-environment
```

Tasks with manual criteria require --review PATH, a JSON object with each exact criterion label from the fixture's review mapping and a value such as {"passed": false, "evidence": "Specific inspected evidence or missing requirement"}. Record reviewer identity separately, blind the reviewer to configuration when feasible, and keep reviews outside the candidate directory. The evaluator validates shape and retains the evidence, not the truth of a human judgment. Architecture and operational-debt are review-only. A missing deliverable or failed invocation must remain a failed run: record all catalog checks as false and retain the execution status and reason. Do not silently drop runs.

## Report

Use the [batch collector](collect.py) in the external evaluation environment after independent review files are ready. It preserves failed, timed-out and missing runs as failures, and refuses to substitute a judgment for a missing review.

```sh
python benchmarks/collect.py plan.jsonl experiment-output reviews --trusted-disposable-environment > observed-runs.jsonl
```

Name review files TASK_ID--CONFIGURATION--RUN.json and store them outside candidate workspaces. Treat driver and evaluation records as evidence, not agent-authored claims. Use the complete plan when reporting:

```sh
python benchmarks/report.py observed-runs.jsonl plan.jsonl
```

The reporter rejects duplicates, missing/unknown check labels, mismatched run identities and omitted/extra planned runs. Omitting the plan is supported for exploratory partial reporting only. Functional/security gates precede any efficiency comparison. Keep per-task outcomes, raw evidence and provenance. Record actual tokens/cost only if the host exposes them, and distinguish failed runs from successful-run efficiency. No invented measurements or upstream benchmark numbers.

Real agent invocations, external isolation, human design judgments and comparative results are deferred to final validation.
