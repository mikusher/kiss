# Worked examples

These are illustrative decisions, not benchmark results.

| Situation | KISS decision | Verify |
| --- | --- | --- |
| Duplicate email registration | Use a database unique constraint and handle conflict; do not rely on check-then-insert | Concurrent inserts, normalization, error mapping |
| Shared tenant access policy | Retain a cohesive authorization boundary even with one implementation | Cross-tenant denial, every entry point, default deny |
| Date picker | Reuse an existing accessible component or native control where requirements permit | Keyboard access, browser behavior, date semantics |
| Cache proposal | Measure bottleneck; cache only if needed with correct isolation and invalidation | Latency, stale data, tenant isolation |
| Small service deployment | Prefer simple deployment topology when SLOs and isolation allow | Recovery, scaling, failure handling |
| Security bug in shared helper | Trace affected callers and fix at the authoritative enforcement boundary | Regression and negative tests across callers |
