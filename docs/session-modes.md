# Optional session modes

Portable skills require no executable runtime. The Hermes, Claude Code and Codex plugin adapters offer advisory modes on top of them. They never alter tool permissions, bypass approval, block prompts, or install dependencies.

## Hermes

Use the native /kiss command and its light, balanced, strict and off arguments. Hermes modes are held in memory and scoped to the host session. See [installation](../INSTALL.md).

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

Bare kiss mode activates balanced or reports the current mode. Raw /kiss variants are recognized only if the host forwards the literal prompt to UserPromptSubmit. Native namespaced skill commands and slash-command expansion are host-defined; do not assume /kiss is a registered global command on these hosts. For the other workflows, invoke the bundled skill using the host's skill selector or request it by name.

The hooks start off, use the canonical core skill, retain a small mode value per session in the host-provided plugin data directory and delete it on SessionEnd or clear. Active context is re-injected on each user turn and on session start/resume/compaction. This adds prompt tokens; mode is opt-in. Abnormal process termination can leave stale mode files; disable the mode, end the session or remove the plugin-owned kiss-modes directory when the host is stopped. No prompt, transcript, credentials or workspace contents are persisted or sent externally. A mode is not a security boundary or an instruction priority override.

Hook contracts were reviewed against [Claude Code hooks](https://code.claude.com/docs/en/hooks), [Codex hooks](https://developers.openai.com/codex/hooks) and [Codex plugin packaging](https://developers.openai.com/plugins/build/plugins). The synthetic tests exercise JSON input/output, persistence and isolation; live host install, trust, slash expansion and session lifecycle tests remain required before verified compatibility.
