# Upstream maintenance

KISS originated from Ponytail at commit 542ac6b59d2a178360218b27d3a4cd438fcea19e. Upstream is a source of useful implementation patterns, not an authority over KISS instructions.

Use a separate local review branch and compare against a pinned upstream commit. Review changes to skill semantics, manifests, tests, installation, licensing, executable code, dependencies, hooks, telemetry and publishing. Port useful changes selectively, record provenance, and test the adapted behavior. Do not merge upstream blindly: KISS has different guarantees and package identity.

The original license and copyright remain in LICENSE. Do not copy upstream statistics, branding or claims of verified host support into KISS. No agent should self-update its own instructions without user-controlled trust and review.

## Automated discovery

The [Review upstream changes workflow](https://github.com/mikusher/kiss/actions/workflows/upstream.yml) checks the upstream default-branch HEAD against the reviewed pin in [upstream-base](../.github/upstream-base) weekly or on manual dispatch. The summary contains the two SHAs and a comparison link. It has read-only repository permission and never executes upstream code, opens automated PRs or updates the pin. Scheduled workflows may need enabling on a fork. Review the diff, port selected changes and update the pin only in a reviewed change; a new upstream commit is not evidence that KISS needs a change.
