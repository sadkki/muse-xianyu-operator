[简体中文](../zh-CN/testing.md) | English

# Testing

Tests are split into unit tests, one integration test, and a documentation-example test:

```bash
uv run pytest -q
uv run ruff check .
uv run mypy src
```

- Unit tests (`tests/test_units.py`): title compliance check, pricing floor guard, finance totals, card hashing (including a check that the plaintext card never appears in the database file), the Guanjia signing helper, and import validation.
- Integration test (`tests/test_integration.py`): import fixture products and orders, then verify finance, analytics, and audit entries.
- Documentation examples (`tests/test_doc_examples.py`): runs the [Quickstart](quickstart.md) commands against a temporary database.
- Emergency-stop regressions (`tests/test_emergency_stop.py`): with the stop active, every state-changing command is refused with clean JSON and leaves the database unchanged, read-only commands keep working, resume restores writes, and blocked invocations exit 1 without a traceback.

Status vocabulary used in test records: a feature verified by a real run is `OK`; a feature that was not run is `NOT_RUN`; a feature blocked by a missing authorized interface or credentials is `BLOCKED`; a feature the project refuses to implement is `UNSUPPORTED`. Mock or unit success is never reported as live business verification.

## Test record (2026-12-06, development VM)

| Check | Result |
| --- | --- |
| pytest | OK — 8 passed |
| ruff | OK — all checks passed |
| mypy | OK — no issues found in 24 source files |
| scripts/check_docs.py | OK — 15 bilingual pairs verified |
| scripts/verify_doc_examples.sh | OK — quickstart commands ran against a temp DB |
| Live Guanjia API | NOT_RUN — no credentials |
| Live Yidian API | BLOCKED — no authorized API found |

## Fresh-environment acceptance (2026-12-06)

A clean clone of commit `1903435` was installed from scratch in a separate directory (no `.venv`, no database, no `.env` carried over) and accepted end to end. Environment: Python 3.12.3, uv 0.13.13.

| Check | Result |
| --- | --- |
| `uv sync --extra dev` from `uv.lock` | OK — `git status` clean afterwards (lock file honored) |
| ruff / mypy / pytest | OK — all checks passed; no issues in 24 source files; 8 passed |
| `scripts/check_docs.py` / `scripts/verify_doc_examples.sh` | OK — 15 bilingual pairs verified; `DOC EXAMPLES OK` |
| Full data flow (init → import → finance / analytics / pricing / KB / approvals / audit) | OK — revenue 108.8, cost 18.0, fees 1.09, profit 89.71, 3 orders |
| Sustained run (`scheduler-run-due` × 3) | OK — first run executed both default tasks; later runs reported `SKIPPED_NOT_DUE`; finance totals unchanged; SQLite `integrity_check` = ok |
| Emergency stop | Partial — while stopped, `doctor` reports `emergency_stop: true` and the guarded commands `import-products`, `import-orders`, and `scheduler-run-due` fail with `BlockedError: emergency stop is active` (exit 1, shown as an unhandled traceback). Read-only commands and unguarded local writes such as `product-add` are **not** blocked. After `emergency-resume`, imports work again |
| Error recovery (malformed CSV: bad price, missing title, one valid row) | OK — import reported `ok=1` with per-row errors (`row 1: invalid numeric field`, `row 2: missing title`); prior finance data intact; integrity ok |
| Re-import of the same sample files | OK — upsert by `external_id`: no duplicate products or orders, finance totals unchanged, integrity ok |
| Security scan (tracked files and full git history) | OK — no private keys, tokens, or real credential assignments found; `.env` untracked, `.env.example` values empty, no `*.db` tracked. Hits were false positives only: `uv.lock` package hashes/URLs, and fictional test values in `tests/test_units.py` |

Remaining status after acceptance: live Guanjia API `NOT_RUN` (no credentials); Yidian official API `BLOCKED` (no authorized API found).

## Defect fixes in 0.1.1 (2026-12-06)

The fresh-environment acceptance found two defects; both are fixed in 0.1.1 and covered by `tests/test_emergency_stop.py`:

| Defect | Fix |
| --- | --- |
| Emergency stop coverage incomplete — only `import-products`, `import-orders`, and `scheduler-run-due` checked the stop flag; `product-add` succeeded while stopped | Every state-changing command (`init`, `import-products`, `import-orders`, `product-add`, `kb-add`, `approval-request`, `approval-approve`, `approval-reject`, `scheduler-run-due`) now checks the stop flag through one shared helper before doing any work. Read-only commands stay available; `emergency-stop` and `emergency-resume` are never blocked |
| Blocked commands failed with an unhandled Python traceback | The CLI entry point catches the typed operator errors (`BlockedError`, `UnsupportedError`, `NotRunError`, `ApprovalRequired`) and prints `{"status": ..., "error": ...}` as JSON on stderr with exit code 1. Unexpected exceptions still propagate |

Verification after the fix: `ruff` all checks passed; `mypy` no issues in 24 source files; `pytest` 10 passed (8 existing + 2 new regression tests); `scripts/check_docs.py` OK.
