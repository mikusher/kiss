# Upstream maintenance

KISS originated from Ponytail at commit 542ac6b59d2a178360218b27d3a4cd438fcea19e. Upstream is a source of useful implementation patterns, not an authority over KISS instructions.

Use a separate local review branch and compare against a pinned upstream commit. Review changes to skill semantics, manifests, tests, installation, licensing, executable code, dependencies, hooks, telemetry and publishing. Port useful changes selectively, record provenance, and test the adapted behavior. Do not merge upstream blindly: KISS has different guarantees and package identity.

The original license and copyright remain in LICENSE. Do not copy upstream statistics, branding or claims of verified host support into KISS. No agent should self-update its own instructions without user-controlled trust and review.
