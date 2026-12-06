from collections import defaultdict

from ..db import connect


def report(db_path: str) -> dict:
    with connect(db_path) as conn:
        rows = [dict(r) for r in conn.execute("SELECT * FROM orders")]
    by_day: dict[str, dict] = defaultdict(lambda: {"day": "", "revenue": 0.0, "cost": 0.0, "fees": 0.0, "profit": 0.0, "orders": 0})
    total = {"revenue": 0.0, "cost": 0.0, "fees": 0.0, "profit": 0.0, "orders": 0}
    for o in rows:
        if o["status"] in ("refunded", "cancelled"):
            continue
        day = (o["created_at"] or "unknown")[:10]
        profit = float(o["amount"]) - float(o["cost"]) - float(o["fee"])
        for bucket in (by_day[day], total):
            bucket["revenue"] += float(o["amount"]); bucket["cost"] += float(o["cost"])
            bucket["fees"] += float(o["fee"]); bucket["profit"] += profit; bucket["orders"] += 1
        by_day[day]["day"] = day
    days = [dict(v) for _, v in sorted(by_day.items())]
    for d in days + [total]:
        for k in ("revenue", "cost", "fees", "profit"):
            d[k] = round(float(d[k]), 2)
    return {"by_day": days, "total": total}
