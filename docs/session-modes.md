# Optional session modes

Portable skills require no executable runtime. The Hermes, Claude Code and Codex plugin adapters offer advisory modes on top of them. They never alter tool permissions, bypass approval, block prompts, or install dependencies.

Native session activation is distinct from selecting a portable skill or manually reading its instructions. If the skill is missing from the selector or registry, follow [skill discovery troubleshooting](../INSTALL.md#troubleshooting-skill-not-found); do not assume a mode command installed or loaded it.

## Hermes

Use the native /kiss command and its light, balanced, strict and off arguments. Hermes modes are held in memory and scoped to the host session. The seven specialized commands (/kiss-design, /kiss-review, /kiss-audit, /kiss-debt, /kiss-gain, /kiss-help, /kiss-task-to-pr) request their matching canonical skill. They use the host's session-bound message API, never a guessed destination. If the calling route is absent or the host refuses dispatch, the command returns a prompt to submit manually. A queued receipt is not a completed task. Gateway injection is opt-in in Hermes. For automatic dispatch in a gateway session, explicitly set `plugins.entries.kiss.allow_gateway_injection: true` in the active profile and reload it; the default remains disabled. This host permission is not a plugin-specific setting. See the [configuration example](../INSTALL.md#optional-automatic-skill-dispatch-gateway). Never broaden approval or tool permissions for KISS. If dispatch is refused, manual skill selection remains available. See [installation](../INSTALL.md) and [Hermes plugin API](https://hermesagent.com/docs/user-guide/features/plugins).

## Claude Code and Codex

Install the native plugin and review the command hooks. Python 3 must be available as python3 (Codex uses python on Windows). Codex requires explicit hook trust. Use only a reviewed plugin revision.

Start a local session and send one of the following **ordinary chat messages**, as the entire prompt:

```text
kiss mode
kiss mode light
kiss mode balanced
kiss mode strict
kiss mode off
```

Bare kiss mode activates balanced or reports the current mode. Raw /kiss variants are recognized only if the host forwards the literal prompt to UserPromptSubmit. Native namespaced skill commands and slash-command expansion are host-defined; do not assume /kiss is a registered global command on these hosts. For specialized workflows use the native mechanisms below; do not install duplicate command files.

| Workflow | Claude Code plugin | Codex |
| --- | --- | --- |
| Core | `/kiss:kiss` | `$kiss` |
| Design | `/kiss:kiss-design` | `$kiss-design` |
| Review | `/kiss:kiss-review` | `$kiss-review` |
| Audit | `/kiss:kiss-audit` | `$kiss-audit` |
| Debt | `/kiss:kiss-debt` | `$kiss-debt` |
| Gain | `/kiss:kiss-gain` | `$kiss-gain` |
| Help | `/kiss:kiss-help` | `$kiss-help` |
| Task to PR | `/kiss:kiss-task-to-pr` | `$kiss-task-to-pr` |

For Codex, select the exact installed skill through /skills or the dollar mention picker if names are ambiguous. See [Claude skills](https://code.claude.com/docs/en/skills) and [Codex skills](https://developers.openai.com/codex/skills). These are host-documented invocation paths, not a live smoke-test record.

The hooks start off, use the canonical core skill, retain a small mode value per session in the host-provided plugin data directory and delete it on SessionEnd or clear. Active context is re-injected on each user turn and on session start/resume/compaction. This adds prompt tokens; mode is opt-in. Abnormal process termination can leave stale mode files; disable the mode, end the session or remove the plugin-owned kiss-modes directory when the host is stopped. No prompt, transcript, credentials or workspace contents are persisted or sent externally. A mode is not a security boundary or an instruction priority override.

Hook contracts were reviewed against [Claude Code hooks](https://code.claude.com/docs/en/hooks), [Codex hooks](https://developers.openai.com/codex/hooks) and [Codex plugin packaging](https://developers.openai.com/plugins/build/plugins). The synthetic tests exercise JSON input/output, persistence and isolation; live host install, trust, slash expansion and session lifecycle tests remain required before verified compatibility.
