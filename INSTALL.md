# Install, update and uninstall

KISS is distributed as standard Agent Skills plus thin native manifests. All commands below are intended for the distribution revision containing these files. Real-host smoke tests are still pending; see [compatibility status](docs/agent-portability.md). Choose one installation method per host.

## Choose your distribution

- **Portable skills only:** the release ZIP contains no executable hooks. See [portable installation](docs/portable-install.md) and [GitHub releases](https://github.com/mikusher/kiss/releases). Verify its adjacent SHA-256 file before extraction.
- **Native plugin:** use a reviewed full Git checkout or the host's Git marketplace. These variants can execute hooks; review them and grant only intended permissions.
- **Project instructions:** use KISS.md explicitly, without installing a runtime.

Keep one route per host. For reproducible installs pin a reviewed commit; moving branches and third-party installer versions can change independently. Do not silently overwrite customized skills.

## Universal skills CLI

Using the [skills CLI](https://github.com/vercel-labs/skills), review its requirements and trust the installer before running:

```sh
npx skills add mikusher/kiss
npx skills check
npx skills update kiss kiss-design kiss-review kiss-audit kiss-debt kiss-gain kiss-help kiss-task-to-pr
```

Select your host and skills interactively. Use the CLI's lockfile and reviewed commit for reproducible project installs. Inspect installed names with `npx skills list`; remove the selected KISS skills with `npx skills remove kiss kiss-design kiss-review kiss-audit kiss-debt kiss-gain kiss-help kiss-task-to-pr` in the same scope. For rollback, restore the reviewed project lockfile and use the CLI's documented lockfile restore, or reinstall from a previous reviewed local checkout. Do not run broad update/removal commands for unrelated skills. Review third-party installer behavior independently.

## Hermes Agent

Native skills installation, without a plugin or hooks:

```sh
hermes skills tap add mikusher/kiss
hermes skills install mikusher/kiss/skills/kiss
hermes skills check
hermes skills update kiss
```

Install other KISS skills with the same explicit repository path. The alternative native plugin exposes bundled skills and optional per-session activation:

```sh
hermes plugins install mikusher/kiss --enable
```

After enabling the plugin and starting an active session, use:

```text
/kiss
/kiss light
/kiss balanced
/kiss strict
/kiss off
```

The mode starts off; bare /kiss enables balanced mode or reports the current active mode. It is scoped to the host session, in memory only, and resets on process restart or session finalization. The off hook sends a brief superseding instruction because Hermes may replay earlier context. It does not erase prior messages. Explicitly loaded skills remain available. On hosts that do not supply a session ID to the slash command, activation is refused rather than shared globally. If a conversation rotates its session ID, activate the mode again. Native plugin skills are explicitly loadable by name, e.g. ask Hermes to load kiss:kiss-review. A maintainer-reported live validation of v0.4.0 confirmed mode transitions, session isolation and authorized specialized dispatch. See [validation status](docs/final-validation.md). Portable skills remain the no-hook alternative.

### Optional automatic skill dispatch (gateway)

The seven specialized commands (for example `/kiss-review`) use Hermes' session-bound message API. In a gateway session, automatic dispatch requires explicit permission in the active Hermes profile. The secure default is disabled. To opt in, merge only this setting into the existing configuration:

```yaml
plugins:
  entries:
    kiss:
      allow_gateway_injection: true
```

Reload/restart the affected profile using the host's supported mechanism. This is a Hermes host permission, not a KISS plugin setting; it may not appear in `hermes plugins config kiss`. It allows the plugin to request an agent turn; normal host authorization and tool approvals still apply. It is not required for `/kiss` modes or manual skill selection (for example, ask Hermes to load `kiss:kiss-review`).

Set the value to false or remove the override and reload the affected profile to revoke automatic gateway dispatch. A refusal can also arise from other host restrictions; never broaden permissions merely to eliminate the message.

### Managed plugin lifecycle

Use `hermes plugins install` for installations managed by the host CLI. A manually cloned, locally discovered plugin may load without appearing in the managed registry; CLI list/show/disable/remove then need not operate on that copy. Inspect existing plugin locations and use a clean test profile or remove the manually installed KISS copy through its original installation method before switching. Do not mix the two installation methods. Verify disable/enable in a fresh session after the host reloads its configuration.

Review the plugin before enabling. For an unpinned Git-installed plugin, inspect and apply updates explicitly:

```sh
hermes plugins check-updates
hermes plugins update kiss
```

For a reproducible installation, use `hermes plugins install mikusher/kiss --ref <full-40-character-reviewed-commit>` instead. Pinned plugins do not move on ordinary updates. To change a pin or roll back, review the target commit, back up local changes, and use `hermes plugins install mikusher/kiss --force --ref <reviewed-full-sha>` only after reviewing the host's force/reinstall behavior. Do not use force to bypass a security warning. Confirm the installed revision and activation state. Disable or remove with `hermes plugins disable kiss` or `hermes plugins remove kiss`. Do not install both routes in the same profile. See [Hermes skills documentation](https://hermesagent.com/docs/user-guide/features/skills) and [plugin lifecycle documentation](https://hermesagent.com/docs/user-guide/features/plugins).

## Claude Code

```text
/plugin marketplace add mikusher/kiss
/plugin install kiss@kiss
```

Inspect installed plugins with `claude plugin list`. Use Claude Code's plugin manager to refresh, update, disable and uninstall `kiss@kiss`, retaining the same installation scope. Remove the KISS marketplace only if it is no longer needed. For a pinned test or rollback, use `claude --plugin-dir /absolute/path/to/reviewed/checkout` in a disposable session rather than mixing it with the installed plugin. Inspect the host version's supported options. See [marketplace documentation](https://code.claude.com/docs/en/plugin-marketplaces).

## Codex / ChatGPT desktop

```sh
codex plugin marketplace add mikusher/kiss
codex plugin marketplace upgrade kiss
```

Inspect sources with `codex plugin marketplace list`. Select KISS in the desktop plugin directory; install and remove the plugin through the host's UI. For a pinned marketplace use `codex plugin marketplace add mikusher/kiss --ref <reviewed-tag-or-commit>`; to roll back, remove the KISS plugin/source and register the previous reviewed ref, then reinstall. `codex plugin marketplace remove kiss` removes the source, not a substitute for confirming the plugin is uninstalled. Refresh/restart as documented. See [plugin packaging](https://developers.openai.com/plugins/build/plugins).

## Optional Claude Code and Codex runtime

The native plugins include advisory session hooks, initially off. Python 3 is required for these hooks; portable skills do not require it. Review/trust the hooks in the host and use the exact ordinary-chat commands in [session modes](docs/session-modes.md). Actual host smoke tests remain pending.

## Other agents

Gemini CLI: the extension manifest uses KISS.md and skills/. Copilot CLI, Devin, Kimi, Qoder and Pi have initial native manifests. For other Agent Skills hosts, use the universal installer or the manual method below. Consult the current host documentation before using native adapters; no host is marked verified solely because its manifest exists.

## Manual or pinned installation

```sh
git clone https://github.com/mikusher/kiss.git
cd kiss
git checkout --detach <reviewed-commit-or-tag>
python3 -m unittest discover -s tests -v
```

Replace the placeholder with a real reviewed revision. Copy the desired complete skill directories into the host's documented location. For hosts without skills, use KISS.md as project instructions, preserving any existing instructions. Update by reviewing the new revision first and replacing only the KISS files. Remove only installed KISS files to uninstall.

No KISS-owned background process, telemetry, credentials or automatic self-update is required. Native hosts may have their own automatic updates or telemetry. See [catalog readiness](docs/catalogs.md) for publication status.

## Troubleshooting: skill not found

1. Inspect the active host/profile's documented skill roots or registry and installation scope. The canonical core file is `skills/kiss/SKILL.md` in the KISS distribution; a host must discover the complete `kiss/SKILL.md` skill directory through its supported mechanism. A repository checkout or global installation alone does not establish discovery in the current session.
2. Check for duplicate names, disabled plugins and project/global scope mismatches. Reload the host as documented, then select the exact skill (not a guessed slash command). A custom skill router may require explicit registration of a reviewed, pinned copy.
3. If native discovery is unavailable but the reviewed file is accessible, ask the agent to read the exact `SKILL.md` and apply it in the current task. For example: “Read the core KISS skill at this reviewed local path and apply balanced mode to this task. Reuse the existing workflow.” This is manual loading, not installation or persistent session activation.
4. If only `KISS.md` is available, explicitly apply its compact project guidance. If neither file is accessible, report that KISS could not be loaded and follow the user's ordinary engineering constraints. Do not invent skill contents or grant additional permissions just to resolve discovery.

See [portable installation](docs/portable-install.md) for the hook-free route and [session modes](docs/session-modes.md) for native activation.
