# Distribution and catalog readiness

KISS is distributed from its own reviewed Git tags and releases. Catalog inclusion is a separate review process; never claim official approval or affiliation based on a local manifest.

| Route | Current candidate | Final gate |
| --- | --- | --- |
| Agent Skills / skills.sh | Eight canonical SKILL.md directories, install by repository or local checkout | Verify discovery, source identity, update and removal; confirm current catalog rules |
| Claude Code | Bundled marketplace and native plugin | Validate manifest with host CLI, run smoke tests, then review official directory submission requirements |
| Codex / ChatGPT | Portable manifest and Codex overlay, Git marketplace | Confirm actual discovery and hook trust; submit only through a supported current publication route |
| Hermes | Git plugin, skills tap, pinned revisions | Confirm native commands and consent handling; review official plugin catalog requirements |
| Other Agent Skills hosts | Portable data-only pack; existing manifest candidates when useful | Host-specific tests before claiming compatibility |

## Submission checklist

- Pin the release commit and verify the tag, license, eight skill names, version and package digest.
- Provide installation, update, rollback, removal, runtime permissions and real host-version evidence.
- Review dependencies, hooks and privacy; no automatic grants or misleading benchmark claims.
- Verify current official catalog requirements, submit the reviewed version, and record actual acceptance or rejection.
- Do not submit a listing or claim verified support before final validation.

The npm package remains private; no registry credentials or automatic registry publishing are configured. The [release workflow](../docs/releases.md) publishes GitHub previews only. See [installation](../INSTALL.md) and [host compatibility](agent-portability.md).
