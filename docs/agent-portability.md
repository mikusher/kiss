# Agent portability

The canonical source is skills/<name>/SKILL.md. Adapters should be thin and reference these files, not replicate them. KISS.md is the compact opt-in project instruction set; AGENTS.md is for contributors to this repository.

| Host | Distribution surface | Status |
| --- | --- | --- |
| Hermes | GitHub skills tap; plugin.yaml + __init__.py | Real CLI Doctor passed; maintainer-reported v0.4.0 runtime GO with gateway opt-in; full evidence review pending |
| Claude Code | .claude-plugin/ marketplace and plugin | Session hook candidate; real-host test pending |
| Codex / ChatGPT desktop | plugin.json, .codex-plugin/, .agents/plugins/ | Local session hook candidate; real-host test pending |
| Gemini CLI | gemini-extension.json | Manifest prepared; real-host test pending |
| Copilot CLI | .github/plugin/ | Manifest prepared; real-host test pending |
| Devin, Kimi, Qoder | Native manifests | Prepared from upstream formats; real-host tests pending |
| Pi | package.json skills package | Prepared for local/Git use; real-host test pending |
| Cursor, OpenCode, Cline, Windsurf, OpenClaw and other Agent Skills hosts | Standard skills directories or skills CLI | Portable format; host-specific install and invocation pending |

Hermes has an optional session-local /kiss command and pre-turn/finalization hooks; no inherited hooks, disk persistence, telemetry, custom status line or gateway command rewriting are included. Claude Code and Codex have optional advisory session hooks with host-owned mode state; other hosts retain the portable skill path. See [session modes](session-modes.md). Install the same skills once per host to avoid duplicate discovery. Test each host in an isolated profile before recommending it as verified.

A smoke test must record host version, KISS revision, install method, discovery, actual invocation, update/rollback, uninstall and any permissions requested. Keep a reproducible record; do not mark a host verified from manifest inspection alone.

## Host smoke test record

For each real host run, record the following in a PR or issue using the host integration template. Use a disposable profile with no sensitive workspace or secrets. Do not execute arbitrary third-party installer code without review.

| Check | Acceptance |
| --- | --- |
| Install | Reviewed revision installs using documented mechanism; unexpected grants are rejected |
| Discover | All eight skill names resolve without collision |
| Invoke | Core and at least one specialized skill load their canonical instructions |
| Runtime mode | Activate light/strict in different sessions, verify isolation, switch off, then verify restart and finalization reset |
| Behavior | A synthetic task demonstrates required guarantees and no unsupported actions |
| Update | The host reports the installed revision and moves only according to its documented policy |
| Rollback | Previous reviewed revision can be restored; local customizations handled explicitly |
| Remove | KISS skills disappear without changing unrelated skills or settings |

Documentation review is not an executed smoke test. Hermes documents Git plugin pinning by full commit SHA and explicit update/disable/remove commands; Codex documents marketplace-relative plugin paths and compatibility manifests. See the [installation guide](../INSTALL.md) for links and commands. No host is promoted to fully verified until its complete evidence record is reviewed. See [final validation](final-validation.md).

## Distribution boundary

Portable installation is the fallback for every host that supports Agent Skills: see [portable install](portable-install.md). Native manifests beyond the three priority runtime hosts are candidates, not verified support. Do not add a runtime adapter unless the host has a concrete need and documented extension contract. Record all final smoke-test evidence with exact host and KISS versions. Catalog submission remains a final-validation action; see [catalog readiness](catalogs.md).
