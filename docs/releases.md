# Versioning and releases

Use Semantic Versioning for the public skill and adapter contract. PATCH: compatible corrections; MINOR: compatible additions; MAJOR: incompatible behavior or interfaces (pre-1.0 breaking changes must be documented explicitly). Changes to agent behavior can be breaking even if no code API changed.

1. Update VERSION and the version fields in every versioned manifest (including the Claude marketplace entry). Keep CHANGELOG.md accurate. Review skill semantics, adapter contracts and changes to permissions.
2. Run the structural suite and relevant real-host smoke tests. Review benchmark evidence when behavior changes. Do not claim compatibility without a record of the tested host version.
3. Merge the reviewed release commit into main. Create a new tag v<version> at that commit; never move a published tag. The tag CI verifies the version matches VERSION.
4. After the tag checks pass, create a GitHub Release from that tag with notes, migration steps and known limitations. No registry publishing is automatic. The npm metadata is private until a package namespace and publishing policy are reviewed.
5. Users may update via their host's native mechanism or pin to a reviewed tag/commit. To roll back, reinstall the previous reviewed revision; preserve local customizations first.

Release automation must never grant broad write permissions to pull request workflows or use secrets on untrusted contributions. Official marketplace submissions and registry publishing are separate reviewed actions.
