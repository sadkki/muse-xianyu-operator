from collections import Counter, defaultdict

from ..db import connect


def report(db_path: str) -> dict:
    with connect(db_path) as conn:
        orders = [dict(r) for r in conn.execute("SELECT * FROM orders")]
        products = [dict(r) for r in conn.execute("SELECT * FROM products")]
        inv = {r["product_external_id"]: dict(r) for r in conn.execute("SELECT * FROM inventory")}
    by_day: dict[str, int] = Counter((o["created_at"] or "unknown")[:10] for o in orders)
    per_product: dict[str, float] = defaultdict(float)
    for o in orders:
        per_product[o["product_external_id"]] += float(o["amount"])
    top = sorted(per_product.items(), key=lambda x: -x[1])[:10]
    sold_ids = set(per_product)
    dead = [p["external_id"] for p in products if p["external_id"] not in sold_ids and int(inv.get(p["external_id"], {}).get("stock", 0) or 0) > 0]
    delivered = sum(1 for o in orders if o["status"] == "delivered")
    return {"orders_total": len(orders), "sales_by_day": dict(sorted(by_day.items())),
            "top_products": [{"product": k, "revenue": round(v, 2)} for k, v in top],
            "dead_stock": dead, "delivered_ratio": round(delivered / len(orders), 4) if orders else 0.0}
