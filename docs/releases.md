# Versioning and releases

Use Semantic Versioning for public skill and adapter contracts. PATCH: compatible corrections; MINOR: compatible additions; MAJOR: incompatible behavior or interfaces. Document pre-1.0 breaking changes explicitly.

## Close a preview version

1. Update VERSION, every versioned manifest and CHANGELOG.md in a reviewed PR. Review skill semantics, adapter contracts and permissions.
2. Update the explicit [release plan](../.github/release-plan.json) with each intended preview in ascending version order. Use a full reviewed main-ancestor commit SHA for a historical version, or current for the new merge commit. Each selected commit must contain the matching VERSION. Remove old plan entries when preparing the next release.
3. Merge only after normal PR CI passes. A change to the release plan on main starts Publish KISS preview. It resolves the reviewed commits, tests each on Linux, Windows and macOS with read-only permissions, and publishes only after all checks pass. No publication occurs from a PR.
4. Confirm releases at the expected commits. Starting at 0.4.0, the read-only Ubuntu test job builds the portable ZIP and SHA-256 file and transfers them to the publisher through same-run artifacts. The publisher checks the digest and attaches the two files; existing mismatched assets are not overwritten. The release plan for this workflow must contain revisions with the pack builder (0.4.0 or later). If a release was not published, inspect and rerun the original workflow so current still resolves to its original merge commit. If using a new manual dispatch, verify the plan resolves to the intended commits first. A matching existing preview is skipped; a mismatched tag or non-preview release stops publication. Never move a published tag.
5. Pin installs to a reviewed tag/commit. Preserve local customizations before update or rollback.

Preview releases do not claim stable host compatibility. Real-host smoke tests and comparative agent evaluation are deferred until the final validation stage. Stable publication requires those records and a separate reviewed policy. npm remains private; marketplace submission is separate.

The publisher uses a dedicated write-permission job, never executes candidate code with that permission, and does not publish to external registries. Review release-plan changes as release authorization.
