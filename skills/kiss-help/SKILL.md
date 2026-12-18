---
name: kiss-help
description: Explain KISS skills, activation modes, installation choices and limitations when a user asks for help with KISS.
---

# KISS Help

Available workflows:

- kiss: implementation and simplification.
- kiss-design: architecture and design decisions.
- kiss-review: change review.
- kiss-audit: repository-wide complexity audit.
- kiss-debt: deliberate tradeoffs and simplification debt.
- kiss-task-to-pr: bounded, authorized implementation and PR workflow.
- kiss-gain: evidence-based evaluation of KISS effectiveness.
- kiss-help: this reference.

Ask for the relevant workflow by name. Use native skill selection or slash commands only when the host exposes them. For the main skill, request light, balanced (default), or strict scrutiny. All modes preserve the same guarantees. No mode persists automatically across tasks.

Use the project's INSTALL.md for host-specific installation and updating. Do not invent a command or claim an installed adapter works if it has not been tested on that host. Never report benchmark savings without actual evidence.

If a skill is not discoverable, distinguish a missing installation from a file that is accessible but not registered. Read the canonical SKILL.md from a reviewed revision if available and apply it to the current task; explicitly report manual loading rather than native activation. If only KISS.md is available, use it as compact project guidance. If neither is accessible, report the limitation and do not claim KISS was loaded.
