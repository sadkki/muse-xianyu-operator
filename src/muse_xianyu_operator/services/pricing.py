import statistics

from ..db import connect


def suggest(db_path: str, product_external_id: str, margin: float = 0.3,
            floor_price: float = 0.0, ceiling_price: float = 0.0) -> dict:
    with connect(db_path) as conn:
        row = conn.execute("SELECT * FROM products WHERE external_id=?", (product_external_id,)).fetchone()
        if row is None:
            raise ValueError(f"product not found: {product_external_id}")
        p = dict(row)
        peers = [float(r["price"]) for r in conn.execute(
            "SELECT price FROM products WHERE external_id!=? AND price>0", (product_external_id,))]
    cost_based = round(float(p["cost"]) * (1 + margin), 2) if float(p["cost"]) > 0 else float(p["price"])
    candidates = [cost_based]
    reason = f"cost {p['cost']} + margin {margin:.0%} = {cost_based}"
    if peers:
        median = float(statistics.median(peers))
        candidates.append(median)
        reason += f"; peer median {median}"
    suggested = round(float(statistics.median(candidates)), 2)
    if floor_price > 0:
        suggested = max(suggested, floor_price)
    if ceiling_price > 0:
        suggested = min(suggested, ceiling_price)
    return {"product_external_id": product_external_id, "current_price": float(p["price"]),
            "suggested_price": suggested, "reason": reason}
