from datetime import datetime

from . import audit
from .db import connect
from .services import analytics, inventory

DEFAULT_TASKS = [("analytics-snapshot", "analytics", 24), ("inventory-check", "inventory", 12)]


def register_defaults(db_path: str) -> None:
    with connect(db_path) as conn:
        for name, kind, hours in DEFAULT_TASKS:
            conn.execute("INSERT OR IGNORE INTO scheduled_tasks(name,kind,interval_hours) VALUES(?,?,?)", (name, kind, hours))


def run_due(db_path: str, now: datetime | None = None) -> list[dict]:
    register_defaults(db_path)
    now = now or datetime.now()
    with connect(db_path) as conn:
        tasks = [dict(r) for r in conn.execute("SELECT * FROM scheduled_tasks WHERE enabled=1")]
    results = []
    for t in tasks:
        due = True
        if t["last_run"]:
            try:
                last = datetime.fromisoformat(t["last_run"])
                due = (now - last).total_seconds() >= float(t["interval_hours"]) * 3600
            except ValueError:
                due = True
        if not due:
            results.append({"task": t["name"], "status": "SKIPPED_NOT_DUE"})
            continue
        if t["kind"] == "analytics":
            detail = str(analytics.report(db_path)["orders_total"])
        elif t["kind"] == "inventory":
            detail = str(len(inventory.check(db_path)))
        else:
            detail = "unknown kind"
        with connect(db_path) as conn:
            conn.execute("UPDATE scheduled_tasks SET last_run=? WHERE id=?", (now.isoformat(timespec="seconds"), t["id"]))
        audit.log(db_path, "scheduler_run", f"task={t['name']} detail={detail}")
        results.append({"task": t["name"], "status": "OK", "detail": detail})
    return results
