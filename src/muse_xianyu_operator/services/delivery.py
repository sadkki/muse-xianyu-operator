"""Monitor only. Auto-delivery itself is provided by Yidian and is not reimplemented here."""

from ..db import connect
from .orders import anomalies


def status(db_path: str) -> dict:
    with connect(db_path) as conn:
        rows = [dict(r) for r in conn.execute("SELECT * FROM deliveries ORDER BY id")]
    counts: dict[str, int] = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    return {"counts": counts, "records": rows, "anomalies": anomalies(db_path)}
