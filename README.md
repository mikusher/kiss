# KISS

**Simplicity by Design.**

An engineering mindset for AI agents: introduce only the complexity necessary to solve the real problem, preserve required guarantees, and operate the result.

> As simple as possible. As complex as necessary.

KISS is not code golf. A shorter diff, fewer dependencies or fewer tokens are useful signals, not proof of a simpler or safer system.

## Start here

Install or load the individual [Agent Skills](https://agentskills.io/) directories using your host's documented mechanism. See [installation](INSTALL.md). No hooks, runtime extension, telemetry, package installation or credentials are required.

| Skill | Use when |
| --- | --- |
| [kiss](skills/kiss/SKILL.md) | Implementing or simplifying a solution |
| [kiss-design](skills/kiss-design/SKILL.md) | Choosing an architecture or significant design |
| [kiss-review](skills/kiss-review/SKILL.md) | Reviewing a proposed change |
| [kiss-audit](skills/kiss-audit/SKILL.md) | Assessing complexity across a repository |
| [kiss-debt](skills/kiss-debt/SKILL.md) | Tracking deliberate tradeoffs and simplification debt |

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

Initial foundation, pre-release. No KISS performance or effectiveness results are claimed yet. Host-specific plugins, automatic installers, task-to-PR automation and publishing are intentionally out of scope until independently reviewed.

## Attribution

Derived from [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail), upstream snapshot [542ac6b](https://github.com/DietrichGebert/ponytail/commit/542ac6b59d2a178360218b27d3a4cd438fcea19e). The original MIT copyright and license are preserved in [LICENSE](LICENSE). KISS has its own instructions and evaluation methodology; upstream results are not KISS results.
