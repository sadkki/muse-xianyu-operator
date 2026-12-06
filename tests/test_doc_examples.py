"""Verify the CLI commands documented in the quickstart actually run."""
import os
import subprocess
import sys


def _run(args, db):
    env = {**os.environ, "MUSE_XY_DATABASE_PATH": db}
    return subprocess.run([sys.executable, "-m", "muse_xianyu_operator.cli", *args],
                          capture_output=True, text=True, env=env, check=False)


def test_quickstart_commands(tmp_path):
    db = str(tmp_path / "doc.db")
    assert _run(["init"], db).returncode == 0
    assert _run(["doctor"], db).returncode == 0
    assert _run(["import-products", "examples/sample_products.csv"], db).returncode == 0
    assert _run(["import-orders", "examples/sample_orders.csv"], db).returncode == 0
    for cmd in (["product-list"], ["order-list"], ["finance-report"], ["analytics-report"],
                ["inventory-check"], ["delivery-status"], ["scheduler-run-due"], ["audit-list"]):
        r = _run(cmd, db)
        assert r.returncode == 0, (cmd, r.stderr)
