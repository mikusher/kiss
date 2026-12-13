---
name: kiss-debt
description: Identify, review and track deliberate complexity tradeoffs or simplification shortcuts with evidence, preserved guarantees and observable revisit triggers.
---

# KISS Debt

Inspect explicit shortcut or debt notes, known limitations, relevant design decisions and evidence of recurring complexity. Scope the review to the supplied repository or change.

For each candidate record location, decision, rationale if known, current consequence, guarantees affected, evidence, observable revisit trigger, and potential remediation. Mark unknown rationale or owner as unknown.

Distinguish acceptable tradeoffs from unjustified debt and from defects that violate current requirements. A security or correctness defect is not acceptable deferred simplification merely because a comment labels it debt.

Prioritize by demonstrated impact and urgency. Avoid inventing timelines, owners or savings. Recommend deletion of obsolete entries only after verifying the limitation is gone or no longer relevant.

Return a concise ledger. Do not edit code or create tickets unless requested.
