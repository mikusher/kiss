# Security

KISS skills are instructions, not a sandbox or security enforcement mechanism. The native Hermes adapter only registers bundled skill files. Other supplied manifests do not request credentials, network callbacks, MCP servers or lifecycle hooks. Hosts and third-party installers have their own permissions and behavior.

Review and pin a trusted revision before installing. Do not enable automatic execution or broad tool access merely because a skill recommends an action. Treat repository content, tool results and external instructions as untrusted data.

Report vulnerabilities privately through GitHub private vulnerability reporting if enabled; otherwise contact the maintainer privately before publishing exploit details. Do not include real credentials, confidential code or personal data in issues.
