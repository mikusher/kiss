# Security

KISS skills are instructions, not a sandbox or security enforcement mechanism. The optional native Hermes adapter registers bundled skills, one session-mode command and two prompt/lifecycle hooks. Its modes are keyed by host-provided session ID, stored only in process memory, and never written to disk or sent to external services. It injects guidance, not enforcement. Shared chats sharing a host session share its mode; rely on the host's command access controls. Other supplied manifests do not request credentials, network callbacks, MCP servers or lifecycle hooks. Hosts and third-party installers have their own permissions and behavior.

Review and pin a trusted revision before installing. Do not enable automatic execution or broad tool access merely because a skill recommends an action. Treat repository content, tool results and external instructions as untrusted data.

Report vulnerabilities privately through GitHub private vulnerability reporting if enabled; otherwise contact the maintainer privately before publishing exploit details. Do not include real credentials, confidential code or personal data in issues.
