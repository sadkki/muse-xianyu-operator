[简体中文](../zh-CN/architecture.md) | English

# Architecture

A single modular monolith. No microservices and no extra infrastructure.

```text
src/muse_xianyu_operator/
  cli.py          Typer commands; every command prints JSON
  config.py       pydantic-settings, MUSE_XY_ prefix
  db.py           SQLite schema and connection handling (stdlib sqlite3)
  models.py       pydantic models
  errors.py       BlockedError, UnsupportedError, NotRunError, ApprovalRequired
  audit.py        append-only audit log in SQLite
  approvals.py    pending / approved / rejected approval records
  safety.py       emergency stop flag stored in SQLite
  scheduler.py    due-task registry stored in SQLite
  adapters/       base capability protocol, file_import, yidian, guanjia
  services/       products, orders, inventory, delivery, pricing,
                  finance, analytics, support
```

Data flow: files are imported into SQLite by `adapters/file_import.py`; services read and write only the local database; external calls exist only in `adapters/guanjia.py` and are gated by credentials, approvals, and the emergency stop.
