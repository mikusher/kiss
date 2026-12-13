# Versioning and releases

Use Semantic Versioning for public skill and adapter contracts. PATCH: compatible corrections; MINOR: compatible additions; MAJOR: incompatible behavior or interfaces. Document pre-1.0 breaking changes explicitly.

## Close a preview version

1. Update VERSION, every versioned manifest and CHANGELOG.md in a reviewed PR. Review skill semantics, adapter contracts and permissions.
2. Run the full structural and regression suite. Record any unavailable real-host checks and do not claim unverified compatibility. Comparative agent benchmarks are not a gate for a clearly labeled preview.
3. Merge the reviewed commit into main.
4. Open Actions → Publish KISS preview → Run workflow on main. Enter the exact VERSION (e.g. 0.1.0). The workflow validates it, runs the Linux/Windows/macOS test matrix, then publishes a GitHub prerelease at that exact workflow commit. Publishing is explicit, never triggered by a PR.
5. Confirm the GitHub release and tag point to the expected commit. Never move or reuse a published tag. If an existing tag conflicts, inspect it; do not force-update or silently replace it.

Preview releases are intentionally not stable compatibility claims. Stable releases require real-host smoke tests for advertised native integrations and a separately reviewed release policy. npm remains private; marketplace submission is separate.

To update or roll back, install a reviewed new or previous tag/commit following the host's documented mechanism. Preserve local customizations first.

Release automation must never grant broad write permissions to pull request workflows or use secrets on untrusted contributions.
