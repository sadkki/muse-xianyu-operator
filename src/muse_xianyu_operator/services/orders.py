from datetime import datetime

from ..db import connect


def _parse(ts: str) -> datetime | None:
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.strptime(ts[:19], fmt)
        except ValueError:
            continue
    return None


def list_orders(db_path: str) -> list[dict]:
    with connect(db_path) as conn:
        return [dict(r) for r in conn.execute("SELECT * FROM orders ORDER BY id")]


def anomalies(db_path: str, timeout_hours: int = 24, now: datetime | None = None) -> list[dict]:
    now = now or datetime.now()
    out = []
    for o in list_orders(db_path):
        if o["status"] == "paid" and not o["delivered_at"]:
            created = _parse(o["created_at"])
            if created and (now - created).total_seconds() > timeout_hours * 3600:
                out.append({"order": o["external_id"], "issue": "paid_not_delivered_timeout",
                            "hours": round((now - created).total_seconds() / 3600, 1)})
        if o["status"] == "failed":
            out.append({"order": o["external_id"], "issue": "delivery_failed"})
    return out
