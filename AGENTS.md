# Contributing to KISS

Use the smallest complete change. Understand the affected behavior, preserve security and correctness, and verify changed paths. Read skills/kiss/SKILL.md for the decision model.

- Keep skills portable and self-contained. No hidden execution, mandatory runtime, telemetry or network access.
- Do not claim test or benchmark results that were not observed.
- Preserve the original license and attribution.
- Run `python3 -m unittest discover -s tests -v` before proposing changes.
- Do not add a skill if an existing one covers the workflow.
- Distinguish structural checks from agent behavioral evaluations.
