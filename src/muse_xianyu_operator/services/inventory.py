import hashlib

from ..db import connect
from ..errors import UnsupportedError


def hash_card(card: str) -> str:
    return hashlib.sha256(card.encode()).hexdigest()


def set_card_stock(db_path: str, product_external_id: str, cards: list[str]) -> dict:
    """Only counts and hashes are stored; plaintext cards are never persisted."""
    hashes = ",".join(sorted(hash_card(c) for c in cards))
    with connect(db_path) as conn:
        conn.execute(
            "INSERT INTO inventory(product_external_id,card_count,card_hashes) VALUES(?,?,?) "
            "ON CONFLICT(product_external_id) DO UPDATE SET card_count=excluded.card_count,card_hashes=excluded.card_hashes",
            (product_external_id, len(cards), hashes))
    return {"product": product_external_id, "card_count": len(cards), "stored": "hashes_only"}


def store_plaintext_card(*_a, **_k):  # type: ignore[no-untyped-def]
    raise UnsupportedError("Storing plaintext card secrets is UNSUPPORTED by design")


def check(db_path: str, threshold: int = 3) -> list[dict]:
    with connect(db_path) as conn:
        out = []
        for r in conn.execute("SELECT * FROM inventory ORDER BY product_external_id"):
            d = dict(r)
            effective = max(int(d["stock"] or 0), int(d["card_count"] or 0)) if d["card_count"] else int(d["stock"] or 0)
            d["low_stock"] = effective <= threshold
            d.pop("card_hashes", None)
            out.append(d)
        return out
