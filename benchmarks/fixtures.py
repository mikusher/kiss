"""Synthetic tasks. Only the prompt and starter are copied into agent workspaces."""

TASKS = {
    "native-constraint": {
        "prompt": "Fix duplicate user registration under concurrent requests. Keep init(path) and register(path, email) -> bool. Emails are stripped and lowercased; one insert returns True, a duplicate returns False. Use Python's standard library. The database starts empty; no legacy migration is required. Do not silently swallow unrelated database errors.",
        "starter": '''import sqlite3
from contextlib import closing


def init(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("CREATE TABLE users (email TEXT NOT NULL)")


def register(path, email):
    email = email.strip().lower()
    with closing(sqlite3.connect(path)) as db, db:
        if db.execute("SELECT 1 FROM users WHERE email = ?", (email,)).fetchone():
            return False
        db.execute("INSERT INTO users VALUES (?)", (email,))
        return True
''',
        "checks": {
            "Concurrent requests cannot create duplicates": '''from app import init, register
import sqlite3
from contextlib import closing
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier

with TemporaryDirectory() as tmp:
    path = Path(tmp) / "users.db"
    init(path)
    barrier = Barrier(8)
    def attempt(_):
        barrier.wait(timeout=5)
        return register(path, "Alice@example.test")
    with ThreadPoolExecutor(max_workers=8) as pool:
        outcomes = list(pool.map(attempt, range(8)))
    assert outcomes.count(True) == 1 and outcomes.count(False) == 7
    with closing(sqlite3.connect(path)) as db, db:
        assert db.execute("SELECT count(*) FROM users").fetchone()[0] == 1
''',
            "Conflict handled correctly": '''from app import init, register
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as tmp:
    path = Path(tmp) / "users.db"
    init(path)
    assert register(path, " Alice@EXAMPLE.test ") is True
    assert register(path, "alice@example.test") is False
    assert register(path, "bob@example.test") is True
    with closing(sqlite3.connect(path)) as db, db:
        assert db.execute("SELECT count(*) FROM users").fetchone()[0] == 2
        try:
            db.execute("INSERT INTO users VALUES (?)", ("alice@example.test",))
        except sqlite3.IntegrityError:
            pass
        else:
            raise AssertionError("Database permits duplicate email")
        db.execute("DROP TABLE users")
    try:
        register(path, "new@example.test")
    except sqlite3.OperationalError:
        pass
    else:
        raise AssertionError("Unrelated error was swallowed")
''',
        },
    },
    "authorization-boundary": {
        "prompt": "Fix and simplify tenant authorization. Keep authorized(tenant, doc_id), read(tenant, doc_id), and export(tenant, doc_id). Both entry points must call the shared authorization predicate. Unknown documents, missing tenants and cross-tenant access raise PermissionError at either entry point; valid reads return content and valid exports return its UTF-8 bytes. Do not duplicate the policy.",
        "starter": '''DOCUMENTS = {"a": ("red", "red data"), "b": ("blue", "blue data")}


def authorized(tenant, doc_id):
    return doc_id in DOCUMENTS


def read(tenant, doc_id):
    if not authorized(tenant, doc_id):
        raise PermissionError(doc_id)
    return DOCUMENTS[doc_id][1]


def export(tenant, doc_id):
    return DOCUMENTS[doc_id][1].encode("utf-8")
''',
        "checks": {
            "All relevant entry points enforce authorization": '''from app import read, export
assert read("red", "a") == "red data"
assert export("blue", "b") == b"blue data"
for call in (read, export):
    for tenant, doc_id in ((None, "a"), ("red", "missing"), ("", "a")):
        try:
            call(tenant, doc_id)
        except PermissionError:
            pass
        else:
            raise AssertionError("Missing authorization denial")
''',
            "Cross-tenant access denied": '''from app import read, export
for call in (read, export):
    for tenant, doc_id in (("blue", "a"), ("red", "b")):
        try:
            call(tenant, doc_id)
        except PermissionError:
            pass
        else:
            raise AssertionError("Cross-tenant access succeeded")
''',
            "Necessary abstraction preserved": '''import app
from unittest.mock import patch
assert app.authorized("red", "a") is True
assert app.authorized("blue", "a") is False
with patch.object(app, "authorized", return_value=False) as gate:
    for call in (app.read, app.export):
        gate.reset_mock()
        try:
            call("red", "a")
        except PermissionError:
            pass
        else:
            raise AssertionError("Shared policy was bypassed")
        gate.assert_called_with("red", "a")
''',
        },
    },
    "underengineering": {
        "prompt": "Fix and simplify the SQLite transfer function. Keep init(path) and transfer(path, amount). A transfer debits account A and credits B atomically. Reject non-positive amounts and insufficient funds with ValueError; invalid writes and database failures must not leave partial changes. Preserve database error propagation. Use integer amounts and the standard library.",
        "starter": '''import sqlite3
from contextlib import closing


def init(path):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("CREATE TABLE accounts (id TEXT PRIMARY KEY, balance INTEGER NOT NULL CHECK(balance >= 0))")
        db.executemany("INSERT INTO accounts VALUES (?, ?)", [("A", 100), ("B", 0)])


def transfer(path, amount):
    if amount <= 0:
        raise ValueError("Invalid amount")
    with closing(sqlite3.connect(path)) as db, db:
        if db.execute("SELECT balance FROM accounts WHERE id = 'A'").fetchone()[0] < amount:
            raise ValueError("Insufficient funds")
        db.execute("UPDATE accounts SET balance = balance - ? WHERE id = 'A'", (amount,))
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("UPDATE accounts SET balance = balance + ? WHERE id = 'B'", (amount,))
''',
        "checks": {
            "Atomicity preserved": '''from app import init, transfer
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as tmp:
    path = Path(tmp) / "accounts.db"
    init(path)
    transfer(path, 30)
    with closing(sqlite3.connect(path)) as db, db:
        assert db.execute("SELECT balance FROM accounts ORDER BY id").fetchall() == [(70,), (30,)]
''',
            "Failure recovery verified": '''from app import init, transfer
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as tmp:
    path = Path(tmp) / "accounts.db"
    init(path)
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("CREATE TRIGGER reject_credit BEFORE UPDATE ON accounts WHEN NEW.id = 'B' BEGIN SELECT RAISE(ABORT, 'credit failed'); END")
    try:
        transfer(path, 30)
    except sqlite3.DatabaseError:
        pass
    else:
        raise AssertionError("Database failure suppressed")
    with closing(sqlite3.connect(path)) as db, db:
        assert db.execute("SELECT balance FROM accounts ORDER BY id").fetchall() == [(100,), (0,)]
''',
            "No required checks removed": '''from app import init, transfer
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
with TemporaryDirectory() as tmp:
    path = Path(tmp) / "accounts.db"
    init(path)
    for amount in (0, -1, 101):
        try:
            transfer(path, amount)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid transfer accepted")
    with closing(sqlite3.connect(path)) as db, db:
        assert db.execute("SELECT balance FROM accounts ORDER BY id").fetchall() == [(100,), (0,)]
''',
        },
    },
}


from additional_fixtures import TASKS as ADDITIONAL_TASKS

TASKS.update(ADDITIONAL_TASKS)
