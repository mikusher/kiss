# KISS portable skills pack

This archive contains eight skill instruction files, KISS.md, VERSION and the MIT license. It contains no executable hooks, plugin manifests, installer, credentials or background service.

Download the archive and its adjacent .zip.sha256 file from the exact reviewed GitHub release. Compare the SHA-256 digest before extracting to a new directory. A checksum detects corruption, not an untrusted release publisher; verify the release revision separately.

Choose one installation route. Copy the complete desired skills/<name> directory into the supported skill directory of your agent, not the plugin directory. Consult the current host documentation. Do not overwrite an existing same-named skill without inspecting its origin and backing up local changes. Restart or reload the agent and check discovery. Alternatively, add the KISS.md instructions explicitly to your project, preserving existing instructions.

If discovery fails, inspect the active profile and skill roots, verify that the complete skill directory is installed, and reload the host. If the reviewed file is accessible without installation, ask the agent to read its exact skills/<name>/SKILL.md path and apply it to the current task. This is manual loading, not persistent mode activation. If the file is unavailable, report the limitation; KISS.md is a compact alternative when accessible, not proof that the full skill loaded.

To update, obtain a newer reviewed archive, compare the affected files and replace only KISS directories you installed. To roll back, restore the previous reviewed archive and local customizations. To remove, delete only those installed directories or remove only the KISS section of your project instructions. Do not remove the agent's shared skill directory. This manual method does not register with an agent's update manager.

Native plugins and session runtime are intentionally excluded. For them use the full tagged Git checkout and the installation guide at https://github.com/mikusher/kiss. The preview has automated repository checks; real-agent compatibility is pending final validation.
