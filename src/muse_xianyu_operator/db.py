import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS products(
 id INTEGER PRIMARY KEY, external_id TEXT UNIQUE, title TEXT NOT NULL,
 description TEXT DEFAULT '', price REAL DEFAULT 0, cost REAL DEFAULT 0,
 stock INTEGER DEFAULT 0, status TEXT DEFAULT 'draft');
CREATE TABLE IF NOT EXISTS orders(
 id INTEGER PRIMARY KEY, external_id TEXT UNIQUE, product_external_id TEXT DEFAULT '',
 amount REAL DEFAULT 0, cost REAL DEFAULT 0, fee REAL DEFAULT 0,
 status TEXT DEFAULT 'paid', created_at TEXT DEFAULT '', delivered_at TEXT DEFAULT '');
CREATE TABLE IF NOT EXISTS inventory(
 id INTEGER PRIMARY KEY, product_external_id TEXT UNIQUE,
 stock INTEGER DEFAULT 0, card_count INTEGER DEFAULT 0, card_hashes TEXT DEFAULT '');
CREATE TABLE IF NOT EXISTS deliveries(
 id INTEGER PRIMARY KEY, order_external_id TEXT, status TEXT DEFAULT 'pending',
 updated_at TEXT DEFAULT '');
CREATE TABLE IF NOT EXISTS kb_entries(
 id INTEGER PRIMARY KEY, question TEXT NOT NULL, answer TEXT NOT NULL, keywords TEXT DEFAULT '');
CREATE TABLE IF NOT EXISTS audit_log(
 id INTEGER PRIMARY KEY, action TEXT NOT NULL, detail TEXT DEFAULT '',
 created_at TEXT DEFAULT (datetime('now')));
CREATE TABLE IF NOT EXISTS approvals(
 id INTEGER PRIMARY KEY, action TEXT NOT NULL, detail TEXT DEFAULT '',
 status TEXT DEFAULT 'pending', created_at TEXT DEFAULT (datetime('now')));
CREATE TABLE IF NOT EXISTS scheduled_tasks(
 id INTEGER PRIMARY KEY, name TEXT UNIQUE, kind TEXT NOT NULL,
 interval_hours REAL DEFAULT 24, last_run TEXT DEFAULT '', enabled INTEGER DEFAULT 1);
CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT DEFAULT '');
"""


def init_db(path: str) -> Path:
    p = Path(path)
    if str(p.parent) not in ("", "."):
        p.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(p) as conn:
        conn.executescript(SCHEMA)
    return p


@contextmanager
def connect(path: str) -> Iterator[sqlite3.Connection]:
    init_db(path)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()
