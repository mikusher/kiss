# Final validation — release 1.0 gate

The four preview releases are published. Do not equate repository/contract tests with real model behavior. Keep the scope fixed at eight skills. The native host validation workflow runs real host CLI/package validation without API keys or inference. It uses pinned versions: skills CLI 1.10.1, Claude Code 2.1.346, Codex 0.177.4, and the amd64 Hermes 1.0.3 image digest recorded in the workflow. It runs in disposable GitHub runners with read-only repository access. This is not a claim that the checks have passed; inspect the actual [workflow runs](https://github.com/mikusher/kiss/actions/workflows/host-validation.yml).

| Check | What it establishes | What it does not establish |
| --- | --- | --- |
| skills CLI | Installs exact portable skill files and removes only selected skills | Host model discovery or behavior |
| Claude Code validator | Native plugin/marketplace schema acceptance | Live hook behavior or authentication |
| Codex marketplace | Local marketplace registration and removal | Desktop installation or live skill/hook behavior |
| Hermes Doctor | Real host plugin loading and registration validation | Gateway dispatch or live model behavior |

## Remaining real-agent acceptance

Use a disposable authenticated profile (not a production workspace). Start from the reviewed v0.4.0 release or the exact final candidate revision after any fixes. Record date, host version, revision, installation route, test result and sanitized evidence. Follow [host compatibility](agent-portability.md) and [session modes](session-modes.md).

1. Install each of Hermes, Claude Code and Codex through its documented native route; verify eight skills resolve. Verify portable-only installation independently without hooks.
2. Start two independent sessions; activate light and strict respectively, invoke a specialized skill and a synthetic task, check off/reset/cleanup and isolation. Verify no unexpected grants, tool actions, or message routing. Test the actual host's slash/skill selector path.
3. Exercise update, rollback and uninstall; record exact versions and preserve unrelated skills. Repeat for other hosts before claiming native verified support, or label them portable/unverified.
4. Execute the ten-task balanced experiment using one selected real agent host, one fixed model and pinned KISS and Ponytail revisions. Use [benchmark protocol](../benchmarks/README.md), complete all planned runs and retain failures. Record independent reviews, actual elapsed time and token/cost data when exposed; do not infer savings. Do not provide production credentials or source code to candidate workspaces.
5. Review the evidence and fix confirmed defects. Run the full repository suite and native host checks against the final revision. Submit to catalogs only after their current requirements and verified support are documented. Publish 1.0.0 only after the maintainer accepts the final evidence; previews remain labeled as such.

Keep evidence in a reviewed issue/PR or an external sanitized artifact with provenance. Do not commit raw conversations, API keys, auth files or private workspace contents. A blocked or unexecuted check is not a pass. For the live phase, a running authenticated host and an isolated evaluation environment are prerequisites. Do not make paid model requests without an authorized budget.

Official contracts: [Hermes plugin doctor](https://hermesagent.com/docs/developer-guide/plugins), [Claude Code manifest validator](https://code.claude.com/docs/en/plugins/manifest-reference), [Codex packaging](https://developers.openai.com/plugins/build/plugins), [skills CLI commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md).
