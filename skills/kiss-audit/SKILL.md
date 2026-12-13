---
name: kiss-audit
description: Assess accidental complexity across a repository or system and prioritize evidence-based simplifications by impact, risk, feasibility and verification cost.
---

# KISS Audit

Establish scope and access. Map major components, entry points, dependencies, data ownership, deployment and operational boundaries. Inspect representative execution paths and relevant tests. State coverage and exclusions.

Identify duplicated mechanisms, speculative flexibility, unused components, unnecessary dependencies, fragmented policies, operational burden and complexity transferred between services. Do not infer dead code from a single search result: account for dynamic callers, public APIs and configuration.

For each candidate record evidence, affected scope, complexity dimension, proposed simpler solution, guarantees to preserve, migration/rollback implications, and validation plan. Separate confirmed waste from hypotheses and intentional tradeoffs.

Prioritize correctness/security issues, then high-confidence improvements with meaningful lifecycle benefit. Avoid fabricated savings or rankings based solely on lines removed. Recommend bounded changes, not blanket rewrites.

Return a prioritized list and coverage limitations. Do not perform destructive changes or claim a full security audit.
