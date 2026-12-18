---
name: kiss-review
description: Review a code or configuration diff for unnecessary complexity, unsafe simplification, scope creep and simpler sufficient alternatives without sacrificing required guarantees.
---

# KISS Review

Read the diff, requirement, affected callers, relevant contracts and tests. Distinguish observed behavior from assumptions. Review both introduced complexity and removed safeguards.

Review in two passes within the existing review workflow:

1. Correctness: identify changes that weaken required behavior, validation, authorization, consistency, recovery or tests.
2. Complexity: look for speculative functionality, redundant layers, inappropriate dependencies, duplicated invariants, avoidable state, hidden coupling, needless distributed behavior and clever code.

Do not introduce a separate reviewer or review stage solely for KISS. Report self-review as such.

For each material finding provide severity or priority, location, evidence, impact, a sufficient alternative, and verification needed. Flag missing evidence instead of asserting an unsupported defect. Do not treat every abstraction or additional line as a finding.

Prioritize correctness and security blockers over optional simplification. Report no findings if justified, with scope and unverified areas. Do not change files unless asked. A KISS review is not a comprehensive security audit.
