# Install, update and uninstall

KISS is distributed as standard Agent Skills plus thin native manifests. All commands below are intended for the distribution revision containing these files. Real-host smoke tests are still pending; see [compatibility status](docs/agent-portability.md). Choose one installation method per host.

## Universal skills CLI

Using the [skills CLI](https://github.com/vercel-labs/skills), review its requirements and trust the installer before running:

```sh
npx skills add mikusher/kiss
npx skills check
npx skills update
```

Select your host and skills interactively. Use the CLI's lockfile and reviewed commit for reproducible project installs. Follow its documented removal command rather than deleting unrelated files.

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

The mode starts off; bare /kiss enables balanced mode or reports the current active mode. It is scoped to the host session, in memory only, and resets on process restart or session finalization. The off hook sends a brief superseding instruction because Hermes may replay earlier context. It does not erase prior messages. Explicitly loaded skills remain available. On hosts that do not supply a session ID to the slash command, activation is refused rather than shared globally. If a conversation rotates its session ID, activate the mode again. Native plugin skills are explicitly loadable by name, e.g. ask Hermes to load kiss:kiss-review. Actual host smoke tests are pending; portable skills remain the no-hook alternative.

Review the plugin before enabling. For an unpinned Git-installed plugin, inspect and apply updates explicitly:

```sh
hermes plugins check-updates
hermes plugins update kiss
```

For a reproducible installation, use `hermes plugins install mikusher/kiss --ref <full-40-character-reviewed-commit>` instead. Pinned plugins do not move on ordinary updates. To update or roll back a pin, explicitly reinstall the selected reviewed commit using the host's documented force/reinstall mechanism. Disable or remove with `hermes plugins disable kiss` or `hermes plugins remove kiss`. Do not install both routes in the same profile. See [Hermes skills documentation](https://hermesagent.com/docs/user-guide/features/skills) and [plugin lifecycle documentation](https://hermesagent.com/docs/user-guide/features/plugins).

## Claude Code

```text
/plugin marketplace add mikusher/kiss
/plugin install kiss@kiss
```

Refresh the marketplace and update using Claude Code's plugin manager. See [marketplace documentation](https://code.claude.com/docs/en/plugin-marketplaces).

## Codex / ChatGPT desktop

```sh
codex plugin marketplace add mikusher/kiss
codex plugin marketplace upgrade kiss
```

Select KISS from the available local marketplace in the desktop plugin directory. Use a reviewed ref for pinned installs. See [plugin packaging](https://developers.openai.com/plugins/build/plugins).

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

No KISS-owned background process, telemetry, credentials or automatic self-update is required.
