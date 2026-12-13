# Roadmap

The scope is fixed at eight skills. Native agent smoke tests and real comparative agent runs are deferred to the final validation stage. Automated checks remain release gates.

## 0.1 — Foundation

- [x] Core skills, portable distribution, version consistency and initial acceptance fixtures.
- [x] Automated CI passed on the reviewed 0.1.0 revision.
- [x] Publish the pinned 0.1.0 preview.

## 0.2 — Runtime

- [x] Optional Hermes, Claude Code and Codex session runtime candidates.
- [x] Native skill invocation paths and Hermes specialized commands.
- [x] Wordmark, README and explicit preview release workflow.
- [x] Pass CI and publish the 0.2.0 preview.

## 0.3 — Evidence

- [x] Prepare all ten scenarios, including eight executable code tasks and two review-only decisions; require explicit review evidence.
- [x] Add driver-based experiment orchestration and exact-plan reporting; external isolation and live driver validation remain final-stage work.
- [x] Pass CI and publish the 0.3.0 preview.

## 0.4 — Distribution

- [x] Complete lifecycle guidance, portable skills archive, catalog readiness and read-only upstream discovery.
- [x] Pass CI and publish the 0.4.0 preview with portable assets.

## 1.0 — Final validation and stable release

- [x] Pass the [native host validation workflow](https://github.com/mikusher/kiss/actions/runs/49094279866).
- [x] Receive maintainer-reported Hermes v0.4.0 runtime GO.
- [ ] Review complete Hermes evidence and run the narrow patch regression; complete Claude Code and Codex authenticated smoke tests in [final validation](docs/final-validation.md).
- [ ] Run comparative agent benchmarks and report actual evidence.
- [ ] Fix confirmed defects, record supported versions, publish stable only after review.
