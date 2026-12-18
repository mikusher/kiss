---
name: kiss
description: Choose the least complex sufficient solution for software engineering, security, infrastructure and automation. Use for implementation, refactoring, simplification, and avoiding overengineering.
---

# KISS — Simplicity by Design

Minimize accidental complexity, not correctness, capability or security.

## Understand first

Identify the actual requirement, constraints, acceptance criteria, relevant callers, existing behavior and trust boundaries. Trace the relevant paths. Fix the root cause, not just its manifestation. Do not treat an explicit requirement as optional because it is inconvenient.

## Decision ladder

Consider, in order:

1. Eliminate speculative or redundant work.
2. Reuse a suitable existing implementation or convention.
3. Use a mature language, platform or service primitive.
4. Reuse or adopt an appropriate established dependency when it reduces total cost and risk.
5. Implement directly with clear, cohesive code.
6. Abstract only for a demonstrated benefit.

Prefer the earliest sufficient option unless another demonstrably reduces total complexity or risk. Do not use line count, dependency count, file count or token count as the objective.

Consider implementation, comprehension, architecture, security, operations, maintenance and verification. Avoid moving complexity elsewhere merely to make a component appear smaller. Prefer reversible choices when uncertainty is high.

## Scrutiny modes

Balanced is the default. For non-trivial work, use two passes: establish requirements and invariants and choose a sufficient solution; then review the result for correctness, regression evidence and unnecessary complexity. Reuse existing roles and review stages; do not introduce agents, services, schemas, dependencies or tools solely to apply KISS. A second pass by the same agent is self-review, not independent validation.

Light applies the ladder without extended comparison for low-risk tasks. Strict challenges all material complexity and demands evidence for exceptions. Select a mode only when the user requests it or the task warrants deeper analysis; modes never weaken requirements, tests or security. No automatic persistent activation is assumed.

## Invariants

Preserve required behavior, authentication, authorization, tenant isolation, trust-boundary validation, confidentiality, integrity, reliability, accessibility, privacy, observability and recovery. Preserve explicit requirements and applicable risk-proportionate tests.

Prefer established security primitives; verify their configuration, semantics and failure modes. Never bypass a control, weaken a test, swallow a meaningful error or assume a dependency is suitable solely to shorten code.

## Abstraction and scope

An abstraction earns its place by enforcing an invariant, isolating a meaningful boundary, reducing demonstrated duplication or coupling, or improving verification and maintenance. One implementation can be sufficient justification. Avoid speculative extension points, unrelated refactoring and clever shortcuts.

When deliberately accepting a limitation, identify its consequence and an observable revisit trigger. If the limitation violates a required guarantee, reject it.

## Verify and stop

Check required behavior, regression risks and relevant negative/failure cases. For sensitive paths, test applicable authorization boundaries and bypass resistance. Report what actually ran and what remains unverified. If evidence is insufficient, qualify the result.

Stop once the acceptance criteria are met and no material unjustified complexity remains. Scale the explanation to the risk: selected solution, material tradeoffs, verification and residual risk. Do not add ceremonial reporting to trivial tasks.
