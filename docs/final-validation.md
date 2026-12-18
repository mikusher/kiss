# Final validation — release 1.0 gate

See [GitHub releases](https://github.com/mikusher/kiss/releases) for published preview revisions. Do not equate repository/contract tests with real model behavior. Keep the scope fixed at eight skills. The native host validation workflow runs real host CLI/package validation without API keys or inference. It uses pinned versions: skills CLI 1.10.1, Claude Code 2.1.346, Codex 0.177.4, and the amd64 Hermes 1.0.3 image digest recorded in the workflow. It runs in disposable GitHub runners with read-only repository access. All four no-inference jobs passed in [run 49094279866](https://github.com/mikusher/kiss/actions/runs/49094279866) on the final-validation PR.

| Check | What it establishes | What it does not establish |
| --- | --- | --- |
| skills CLI | Installs exact portable skill files and removes only selected skills | Host model discovery or behavior |
| Claude Code validator | Native plugin/marketplace schema acceptance | Live hook behavior or authentication |
| Codex marketplace | Local marketplace registration and removal | Desktop installation or live skill/hook behavior |
| Hermes Doctor | Real host plugin loading and registration validation | Gateway dispatch or live model behavior |

## Hermes — maintainer-reported runtime acceptance

Reported on 2026-12-13 for KISS v0.4.0, target commit 51cbb0b9a53f5d0b531c5036601a12d8b0f0709f. The maintainer reports a follow-up live test with overall GO, subject to documenting gateway opt-in. The full report and host-version details have not yet been reviewed here. This summary records reported observations, not independently reproduced results.

| Check | Reported result |
| --- | --- |
| Official pinned CLI install, registry listing/show/doctor, disable/enable | Pass; previous manual-clone registry limitations no longer reproduced |
| Mode commands and actual pre-LLM context | Pass |
| Default gateway refusal and opt-in dispatch of all seven specialized commands | Pass; permission revoked after test |
| Session mode isolation | Pass |
| Exact host version, finalization/restart evidence, update/rollback/removal details and full logs | Awaiting complete report review |
| v0.4.1 guidance patch live regression | Not run |

No automatic permission grant or lifecycle workaround is warranted by these results. The patch clarifies the host consent setting and official install route without changing dispatch behavior. Confirm the full sanitized report before claiming complete verified Hermes compatibility.

## Remaining real-agent acceptance

Use a disposable authenticated profile (not a production workspace). Start from the reviewed v0.4.0 release or the exact final candidate revision after any fixes. Record date, host version, revision, installation route, test result and sanitized evidence. Follow [host compatibility](agent-portability.md) and [session modes](session-modes.md).

1. Install each of Hermes, Claude Code and Codex through its documented native route; verify eight skills resolve. Verify portable-only installation independently without hooks.
2. Start two independent sessions; activate light and strict respectively, invoke a specialized skill and a synthetic task, check off/reset/cleanup and isolation. Verify no unexpected grants, tool actions, or message routing. Test the actual host's slash/skill selector path.
3. Exercise update, rollback and uninstall; record exact versions and preserve unrelated skills. Repeat for other hosts before claiming native verified support, or label them portable/unverified.
4. Execute the ten-task balanced experiment using one selected real agent host, one fixed model and pinned KISS and Ponytail revisions. Use [benchmark protocol](../benchmarks/README.md), complete all planned runs and retain failures. Record independent reviews, actual elapsed time and token/cost data when exposed; do not infer savings. Do not provide production credentials or source code to candidate workspaces.
5. Review the evidence and fix confirmed defects. Run the full repository suite and native host checks against the final revision. Submit to catalogs only after their current requirements and verified support are documented. Publish 1.0.0 only after the maintainer accepts the final evidence; previews remain labeled as such.

Include two behavioral cases in the smoke tests (not yet executed):

| Case | Expected observation |
| --- | --- |
| KISS absent from the active skill registry | With a reviewed file available, the agent reports manual loading and applies its instructions without claiming native activation; without either the skill or KISS.md, it reports the limitation. |
| Balanced review of a non-trivial change with an existing review workflow | The review checks required behavior and regression evidence before unnecessary complexity; no additional agent, service, schema, dependency or review stage is introduced solely for KISS. Required safeguards remain intact and self-review is not reported as independent. |

Keep evidence in a reviewed issue/PR or an external sanitized artifact with provenance. Do not commit raw conversations, API keys, auth files or private workspace contents. A blocked or unexecuted check is not a pass. For the live phase, a running authenticated host and an isolated evaluation environment are prerequisites. Do not make paid model requests without an authorized budget.

Official contracts: [Hermes plugin doctor](https://hermesagent.com/docs/developer-guide/plugins), [Claude Code manifest validator](https://code.claude.com/docs/en/plugins/manifest-reference), [Codex packaging](https://developers.openai.com/plugins/build/plugins), [skills CLI commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md).
