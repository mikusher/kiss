# Changelog

All notable KISS changes are recorded here. Versions follow Semantic Versioning.

## [0.4.2] - Preview

- Clarify skill discovery and task-local manual loading; distinguish both from native session activation.
- Make balanced review use the existing workflow for correctness and complexity checks, without introducing roles or infrastructure solely for KISS.
- Strengthen adapter contract tests to verify the canonical core instructions are injected intact; add pending live behavioral cases.

## [0.4.1] - Preview

- Explain the optional Hermes gateway injection permission in installation and runtime guidance; include actionable refusal feedback without changing authorization or routing.
- Clarify official CLI lifecycle versus manual discovery.
- Record maintainer-reported v0.4.0 live Hermes GO with full evidence review pending.

## [0.4.0] - Preview

- Publish a reproducible data-only portable skills ZIP with SHA-256 integrity file; no hooks or native manifests in the ZIP.
- Add explicit lifecycle and rollback guidance, catalog readiness checklist, and read-only weekly upstream comparison.
- Keep host verification and comparative benchmarks for final validation.

## [0.3.0] - Preview

- Prepare all ten benchmark scenarios: eight code tasks with executable acceptance and two review-only engineering decisions.
- Require explicit evidence for human review criteria; add balanced driver orchestration with pinned skill revisions and retained execution failures.
- Validate observed run identities against the experiment plan; no comparative agent results yet.

## [0.2.0] - Preview

- Add optional Claude Code and Codex session-mode hooks with exact prompt activation, session isolation and cleanup.
- Add contract tests and a monochrome project wordmark.
- Register all seven specialized Hermes commands; document native Claude/Codex skill invocation without duplicated command bodies.
- Publish ordered preview versions from a reviewed release plan after exact-revision cross-platform checks.
- Keep native host compatibility explicitly unverified until real-host smoke tests are recorded.

## [0.1.0] - Preview foundation

- Introduce the KISS engineering principle and eight portable skills.
- Add installable manifests for multiple agent hosts, including Hermes, Claude Code, Codex and Gemini CLI.
- Add an explicit update, rollback and upstream review process.
- Add structural validation, version consistency, Hermes adapter contract tests and an observed-run acceptance reporter.
- Add three executable acceptance fixtures, deterministic balanced run planning and a workspace evaluator with explicit isolation requirements.
- Add optional Hermes session-local activation with light, balanced, strict and off modes, plus regression tests.
- Add manual CI execution and test-gated GitHub preview publication.
- Replace inherited Ponytail runtime behavior and benchmark claims with KISS-specific evaluation criteria.

This is a release candidate, not an assertion that a Git tag, published package or host smoke test exists.
