<p align="center"><img src="assets/kiss-wordmark.svg" width="880" alt="KISS — Simplicity by Design" /></p>

# KISS

An engineering mindset for AI agents: introduce only the complexity necessary to solve the real problem, preserve required guarantees, and operate the result.

> As simple as possible. As complex as necessary.

KISS is not code golf. A shorter diff, fewer dependencies or fewer tokens are useful signals, not proof of a simpler or safer system.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Validate KISS](https://github.com/mikusher/kiss/actions/workflows/test.yml/badge.svg)](https://github.com/mikusher/kiss/actions/workflows/test.yml)

## Quick start

For a no-hook distribution, download the verified-revision portable ZIP and its checksum from [GitHub releases](https://github.com/mikusher/kiss/releases) (starting with v0.4.0), or use the skills-only installer below. Native plugins are optional.

```sh
npx skills add mikusher/kiss
```

Hermes Agent:

```sh
hermes skills tap add mikusher/kiss
hermes skills install mikusher/kiss/skills/kiss
```

Claude Code, Codex, Hermes and other agents have installation options in [INSTALL.md](INSTALL.md). See the [host compatibility matrix](docs/agent-portability.md) for what is prepared versus tested. No hooks are required for portable skills. The optional native plugins add session modes for Hermes, Claude Code and Codex. See [session modes](docs/session-modes.md). No telemetry. Use one installation method per host.

| Skill | Use when |
| --- | --- |
| [kiss](skills/kiss/SKILL.md) | Implementing or simplifying a solution |
| [kiss-design](skills/kiss-design/SKILL.md) | Choosing an architecture or significant design |
| [kiss-review](skills/kiss-review/SKILL.md) | Reviewing a proposed change |
| [kiss-audit](skills/kiss-audit/SKILL.md) | Assessing complexity across a repository |
| [kiss-debt](skills/kiss-debt/SKILL.md) | Tracking deliberate tradeoffs and simplification debt |
| [kiss-help](skills/kiss-help/SKILL.md) | Quick reference and activation |
| [kiss-gain](skills/kiss-gain/SKILL.md) | Evidence-based evaluation, not fabricated savings |
| [kiss-task-to-pr](skills/kiss-task-to-pr/SKILL.md) | Bounded implementation and authorized PR workflow |

## Use KISS in a session

| Agent | Activate mode | Run a specialized skill |
| --- | --- | --- |
| Hermes plugin | `/kiss strict` | `/kiss-review` |
| Claude Code plugin | `kiss mode strict` | `/kiss:kiss-review` |
| Codex plugin | `kiss mode strict` | Select `$kiss-review` |

Use [session modes](docs/session-modes.md) for all commands and host-specific boundaries. See the [Hermes opt-in setting](INSTALL.md#optional-automatic-skill-dispatch-gateway) for automatic gateway dispatch.

## The decision ladder

1. Understand the requirement, existing behavior and invariants.
2. Eliminate unnecessary work.
3. Reuse an adequate existing solution.
4. Prefer mature native primitives or appropriate dependencies.
5. Implement directly when necessary.
6. Abstract when there is a concrete benefit.
7. Verify required behavior and relevant failure paths.

Choose the least complex **sufficient** option, not blindly the first or shortest. Consider comprehension, implementation, architecture, security, operations, maintenance and verification.

## Examples

- Prefer a database uniqueness constraint over a racy application-only existence check; handle constraint failures correctly.
- Prefer established authentication and cryptographic implementations over homegrown mechanisms.
- Keep a clear authorization abstraction when it enforces a shared invariant; do not remove it merely because it has one implementation.
- Prefer a modular monolith to speculative service decomposition when deployment, isolation and scaling requirements permit it.

See [worked examples](examples/README.md) and [evaluation protocol](benchmarks/README.md).

## Status

Version 0.4.2 is a preview; see [GitHub releases](https://github.com/mikusher/kiss/releases) for published revisions. Eight portable skills and versioned distribution manifests are prepared. Ten benchmark scenarios are prepared (eight executable code tasks and two review-only decisions), with a driver-based experiment runner and acceptance reporter. Final validation is tracked in [the release gate](docs/final-validation.md). Hermes v0.4.0 has a maintainer-reported runtime GO; complete evidence review, other live hosts and comparative benchmark results are pending. Optional runtime candidates cover Hermes, Claude Code and Codex; other hosts use portable skills or manifests. Preview releases are driven by an explicit reviewed release plan and gated by the test matrix.

See [roadmap](ROADMAP.md), [changelog](CHANGELOG.md), [contributing](CONTRIBUTING.md), [security](SECURITY.md), [release process](docs/releases.md) [upstream maintenance](docs/upstream.md) and [catalog readiness](docs/catalogs.md).

## Attribution

Derived from [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail), upstream snapshot [542ac6b](https://github.com/DietrichGebert/ponytail/commit/542ac6b59d2a178360218b27d3a4cd438fcea19e). The original MIT copyright and license are preserved in [LICENSE](LICENSE). KISS has its own instructions and evaluation methodology; upstream results are not KISS results.
