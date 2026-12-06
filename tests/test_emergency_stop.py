"""Regression tests for the 0.1.1 fixes.

- The emergency stop guards every state-changing CLI command: while stopped,
  writes are refused and leave the database untouched, read-only commands
  keep working, and `emergency-resume` restores writes.
- Expected operator errors are reported as clean JSON with exit code 1,
  never as a Python traceback.
"""
import json
import os
import sqlite3
import subprocess
import sys

TABLES = ("products", "orders", "inventory", "deliveries", "kb_entries",
          "approvals", "scheduled_tasks", "audit_log")


def _run(args: list[str], db: str) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, "MUSE_XY_DATABASE_PATH": db}
    return subprocess.run([sys.executable, "-m", "muse_xianyu_operator.cli", *args],
                          capture_output=True, text=True, env=env, check=False)


def _dump(db: str) -> dict[str, list[tuple]]:
    with sqlite3.connect(db) as conn:
        return {t: conn.execute(f"SELECT * FROM {t} ORDER BY 1").fetchall() for t in TABLES}


def _assert_blocked(result: subprocess.CompletedProcess[str]) -> None:
    combined = result.stdout + result.stderr
    assert result.returncode == 1, combined
    assert "Traceback" not in combined
    payload = json.loads(result.stderr.strip())
    assert payload["status"] == "BLOCKED"
    assert "emergency stop" in payload["error"]


def test_stop_guards_all_writes_and_resume_restores(tmp_path):
    db = str(tmp_path / "op.db")
    assert _run(["init"], db).returncode == 0
    assert _run(["import-products", "tests/fixtures/products.csv"], db).returncode == 0
    assert _run(["product-add", "Seed Product", "--price", "12"], db).returncode == 0
    assert _run(["kb-add", "When is it delivered?", "Within a day."], db).returncode == 0
    req = _run(["approval-request", "publish-product"], db)
    assert req.returncode == 0, req.stderr
    pending_id = str(json.loads(req.stdout)["id"])

    assert _run(["emergency-stop"], db).returncode == 0
    before = _dump(db)

    write_attempts = [
        ["init"],
        ["import-products", "tests/fixtures/products.csv"],
        ["import-orders", "tests/fixtures/orders.csv"],
        ["product-add", "Sneaky Product"],
        ["kb-add", "Sneaky question", "Sneaky answer"],
        ["approval-request", "sneaky-action"],
        ["approval-approve", pending_id],
        ["approval-reject", pending_id],
        ["scheduler-run-due"],
    ]
    for args in write_attempts:
        _assert_blocked(_run(args, db))
    assert _dump(db) == before  # refused writes changed nothing

    read_only = [
        ["doctor"], ["product-list"], ["order-list"], ["inventory-check"],
        ["delivery-status"], ["pricing-suggest", "T001"], ["finance-report"],
        ["analytics-report"], ["kb-search", "delivered"], ["kb-suggest", "delivered"],
        ["approval-list"], ["audit-list"],
    ]
    for args in read_only:
        result = _run(args, db)
        assert result.returncode == 0, (args, result.stderr)

    # emergency-stop itself is never blocked, and resume restores writes.
    assert _run(["emergency-stop"], db).returncode == 0
    assert _run(["emergency-resume"], db).returncode == 0
    assert _run(["product-add", "After Resume"], db).returncode == 0
    decided = _run(["approval-approve", pending_id], db)
    assert decided.returncode == 0, decided.stderr
    assert json.loads(decided.stdout)["changed"] is True


def test_blocked_error_is_clean_json_without_traceback(tmp_path):
    db = str(tmp_path / "op.db")
    assert _run(["init"], db).returncode == 0
    assert _run(["emergency-stop"], db).returncode == 0
    result = _run(["import-products", "examples/sample_products.csv"], db)
    _assert_blocked(result)
