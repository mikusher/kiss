---
name: kiss-design
description: Design or compare software and infrastructure architectures by minimizing system-wide complexity while preserving required security, reliability and operational guarantees.
---

# KISS Design

For significant design decisions, establish requirements, constraints, workload, failure model, actors, data flows and trust boundaries. Separate measured needs from assumptions and anticipated needs.

Compare the current design (or no change) with the simplest viable alternative and any materially different candidate. Consider components, dependencies, state, consistency, failure handling, deployment, observability, recovery, security and migration cost. Reject candidates that violate required guarantees.

Prefer fewer moving parts, existing capabilities, cohesive boundaries and reversible decisions when they satisfy the requirements. Introduce services, queues, caches, abstractions or managed dependencies only when a concrete constraint or measured need justifies them. Do not assume monoliths or managed services are always simpler.

Return the selected design, its boundaries and flows, reasons alternatives were rejected, material tradeoffs, assumptions, and an acceptance/verification plan. Use diagrams only when they clarify the decision. For uncertain or risky choices, identify evidence needed before implementation.

Do not claim capacity, resilience or security properties without supporting evidence.
