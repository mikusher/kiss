# Agent portability

The canonical source is skills/<name>/SKILL.md. Adapters should be thin and reference these files, not replicate them. KISS.md is the compact opt-in project instruction set; AGENTS.md is for contributors to this repository.

| Host | Distribution surface | Status |
| --- | --- | --- |
| Hermes | GitHub skills tap; plugin.yaml + __init__.py | Documented install path; adapter contract test; real-host test pending |
| Claude Code | .claude-plugin/ marketplace and plugin | Manifest prepared; real-host test pending |
| Codex / ChatGPT desktop | plugin.json, .codex-plugin/, .agents/plugins/ | Manifest prepared; real-host test pending |
| Gemini CLI | gemini-extension.json | Manifest prepared; real-host test pending |
| Copilot CLI | .github/plugin/ | Manifest prepared; real-host test pending |
| Devin, Kimi, Qoder | Native manifests | Prepared from upstream formats; real-host tests pending |
| Pi | package.json skills package | Prepared for local/Git use; real-host test pending |
| Cursor, OpenCode, Cline, Windsurf, OpenClaw and other Agent Skills hosts | Standard skills directories or skills CLI | Portable format; host-specific install and invocation pending |

No inherited hooks, automatic mode persistence, telemetry, custom status line or gateway command rewriting are included. Install the same skills once per host to avoid duplicate discovery. Test each host in an isolated profile before recommending it as verified.

A smoke test must record host version, KISS revision, install method, discovery, actual invocation, update/rollback, uninstall and any permissions requested. Keep a reproducible record; do not mark a host verified from manifest inspection alone.
