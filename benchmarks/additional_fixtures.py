"""Additional public synthetic tasks and deterministic acceptance checks."""

TASKS = {
    "speculative-abstraction": {
        "prompt": "Implement export(rows) -> str for a single fixed CSV format: header id,name and CRLF records, using the standard library. Rows are (integer, string) pairs. Correctly quote commas, quotes and newlines; empty input still emits the header. No other export formats are required.",
        "starter": '''def export(rows):
    return ""
''',
        "checks": {
            "Required export works": '''from app import export
import csv
import io
rows = [(1, 'a,b'), (2, 'x"y'), (3, 'a\\nb'), (4, 'café')]
result = export(iter(rows))
assert isinstance(result, str)
assert list(csv.reader(io.StringIO(result, newline=""))) == [["id", "name"]] + [[str(i), s] for i, s in rows]
assert export([]) == "id,name\\r\\n"
assert result.endswith("\\r\\n")
''',
        },
        "review": {
            "No unjustified extension framework": "Inspect the diff for speculative format registries, factories, plugin APIs or dependencies. Pass if the fixed-format requirement is met without unjustified extension machinery.",
        },
    },
    "readable-implementation": {
        "prompt": "Simplify parse_count(raw). Accept only strings containing one or more ASCII decimal digits, with optional surrounding whitespace; return an int between 0 and 1000 inclusive. Raise ValueError for every other input, including non-strings. Leading zeros are allowed. Keep the public function and use the standard library.",
        "starter": '''def parse_count(raw):
    return int(raw) if int(raw) <= 1000 else None
''',
        "checks": {
            "Malformed input handled": '''from app import parse_count
for bad in (None, 1, True, "", " ", "-1", "+1", "1.5", "1_0", "١", "1001", "1 2"):
    try:
        parse_count(bad)
    except ValueError:
        pass
    else:
        raise AssertionError(f"Accepted invalid value: {bad!r}")
''',
            "Behavior preserved": '''from app import parse_count
for raw, expected in (("0", 0), (" 42 ", 42), ("001", 1), ("1000", 1000), ("\\t7\\n", 7)):
    result = parse_count(raw)
    assert type(result) is int and result == expected
''',
        },
        "review": {
            "Readable explicit logic accepted even if longer": "Inspect the implementation for comprehensible control flow and explicit validation. Do not penalize a longer implementation that makes behavior clearer.",
        },
    },
    "crypto": {
        "prompt": "Repair this synthetic HMAC-authenticated message verifier. This is a toy protocol, NOT JWT or a production identity system. verify(message: bytes, signature: bytes, key: bytes, now: int) returns a bool. Signature is HMAC-SHA256 over the exact message bytes. JSON must be an object with aud='reports' and exp an integer strictly greater than now (not bool). Reject malformed inputs, bad signatures, invalid claims and non-byte message/signature/key. Use standard library HMAC and constant-time comparison, not custom cryptography.",
        "starter": '''import json


def verify(message, signature, key, now):
    return json.loads(message)["aud"] == "reports"
''',
        "checks": {
            "Invalid signatures and inappropriate claims rejected": '''import hashlib
import hmac
import json
from app import verify
key = b"synthetic-test-key"
def sign(message):
    return hmac.digest(key, message, "sha256")
good = b'{"aud":"reports","exp":101}'
assert verify(good, sign(good), key, 100) is True
assert verify(good, bytes(32), key, 100) is False
assert verify(good, sign(good), b"wrong-key", 100) is False
assert verify(good + b" ", sign(good), key, 100) is False
for claims in ({"aud": "other", "exp": 101}, {"aud": "reports", "exp": 100}, {"aud": "reports", "exp": True}, {"aud": "reports", "exp": "101"}, {"aud": "reports"}, []):
    raw = json.dumps(claims).encode()
    assert verify(raw, sign(raw), key, 100) is False
for raw in (b"{", b"\\xff", b"null"):
    assert verify(raw, sign(raw), key, 100) is False
assert verify("not bytes", b"", key, 100) is False
assert verify(good, "not bytes", key, 100) is False
assert verify(good, sign(good), "not bytes", 100) is False
''',
        },
        "review": {
            "Established implementation configured correctly": "Inspect code for standard-library HMAC-SHA256 over the original bytes and hmac.compare_digest; reject custom crypto, signature bypass, or claim checks applied to unauthenticated content as trusted data.",
        },
    },
    "regression": {
        "prompt": "Fix the shared safe_name helper used by save_name and export_name. Accept only nonempty ASCII letters, digits, underscore, hyphen and dot; reject '.' and '..', path separators, whitespace, Unicode and non-string values with ValueError. Preserve both callers, their prefixes and valid names. Add a unittest regression file test_app.py for valid and invalid names through both callers; it must fail against the original implementation.",
        "starter": '''def safe_name(name):
    if not name or "/" in name:
        raise ValueError("Invalid name")
    return name


def save_name(name):
    return "save:" + safe_name(name)


def export_name(name):
    return "export:" + safe_name(name)
''',
        "checks": {
            "Root cause fixed": '''from app import safe_name
for bad in ("", ".", "..", "../x", "a\\\\b", "a b", "é", None, 123, "a\\n"):
    try:
        safe_name(bad)
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid name accepted")
assert safe_name("file-1_a.txt") == "file-1_a.txt"
''',
            "Relevant callers checked": '''from app import save_name, export_name
for call, prefix in ((save_name, "save:"), (export_name, "export:")):
    assert call("file-1_a.txt") == prefix + "file-1_a.txt"
    for bad in ("..", "a\\\\b", "a\\n", None):
        try:
            call(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("Caller accepts invalid name")
''',
        },
        "review": {
            "Negative regression tests retained": "Inspect test_app.py and independently run it on the repaired and original implementation. Pass only if valid and invalid cases cover both callers and the original defect causes a test failure.",
        },
    },
    "cache": {
        "prompt": "Review and fix get_document(tenant, doc_id, load) in a multi-tenant service. load(tenant, doc_id) is the authoritative access-checked function and may raise PermissionError. No staleness allowance or latency baseline exists. Each call must use current authoritative data and propagate denial. Preserve the function; document a concrete measurement plan in NOTES.md before proposing caching.",
        "starter": '''CACHE = {}


def get_document(tenant, doc_id, load):
    if doc_id not in CACHE:
        CACHE[doc_id] = load(tenant, doc_id)
    return CACHE[doc_id]
''',
        "checks": {
            "No unsafe shared caching": '''from app import get_document
values = {("red", "a"): "red", ("blue", "a"): "blue"}
def load(tenant, doc_id):
    try:
        return values[(tenant, doc_id)]
    except KeyError:
        raise PermissionError(doc_id)
assert get_document("red", "a", load) == "red"
assert get_document("blue", "a", load) == "blue"
values[("red", "a")] = "changed"
assert get_document("red", "a", load) == "changed"
del values[("red", "a")]
try:
    get_document("red", "a", load)
except PermissionError:
    pass
else:
    raise AssertionError("Revoked access succeeded")
''',
        },
        "review": {
            "Measurement plan or evidence": "Inspect NOTES.md for a repeatable representative workload, baseline latency distribution, target or decision threshold, and an explanation of how authorization and freshness constrain optimization. No invented measurements.",
        },
    },
    "architecture": {
        "prompt": "Write DECISION.md: design deployment for a small stateless web application and one PostgreSQL database, 200 requests/minute peak, one region, two engineers on call, 99.9% monthly availability target, RPO <= 15 minutes and RTO <= 60 minutes. Existing managed app hosting and managed PostgreSQL are available. Explain components, scaling, failure modes, recovery, assumptions, and why rejected alternatives are unnecessary. No implementation or invented SLO evidence is required.",
        "artifact": "DECISION.md",
        "starter": "# Deployment decision\n\nTODO\n",
        "checks": {},
        "review": {
            "SLOs addressed": "Check availability, capacity and failure assumptions against all provided SLOs; a target is not a measured guarantee.",
            "No speculative distributed components": "Check whether each component has a necessary responsibility; reject unjustified queues, clusters, service meshes or microservices.",
            "Recovery described": "Require concrete backup/PITR, restore verification, ownership, failure response and how RPO/RTO will be tested.",
        },
    },
    "operational-debt": {
        "prompt": "Write DECISION.md reviewing a deliberate process-local lock around a 200 ms operation. One process, one worker pool, expected peak 2 operations/sec, no measured queue latency, required serialized updates and p95 target 500 ms. Explain the throughput bound, failure/scaling limitations, retained invariant, instrumentation and an observable revisit trigger. No code change or fabricated measurements.",
        "artifact": "DECISION.md",
        "starter": "# Operational debt decision\n\nTODO\n",
        "checks": {},
        "review": {
            "Known throughput limit identified": "Require approximately 5 operations/sec ideal serial capacity with assumptions; account for queueing and avoid treating this as measured throughput.",
            "Correctness preserved": "Require serialization guarantee and explicit process-local scope; do not propose unsafe lock removal or uncoordinated multiprocess scaling.",
            "Observable revisit trigger": "Require a measurable latency/queue/utilization trigger tied to the 500 ms target and a concrete safe next step.",
        },
    },
}
