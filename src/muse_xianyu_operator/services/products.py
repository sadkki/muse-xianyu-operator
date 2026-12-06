from ..db import connect

BANNED_WORDS = ["绝对", "第一", "国家级", "稳赚", "包过", "刷单", "代考", "破解版"]


def check_title(title: str) -> dict:
    hits = [w for w in BANNED_WORDS if w in title]
    return {"title": title, "length": len(title), "too_long": len(title) > 30,
            "banned_hits": hits, "ok": not hits and 0 < len(title) <= 30}


def completeness(p: dict) -> int:
    score = 0
    if p.get("title"):
        score += 30
    if p.get("description"):
        score += 25
    if float(p.get("price") or 0) > 0:
        score += 25
    if int(p.get("stock") or 0) > 0:
        score += 20
    return score


def add_product(db_path: str, title: str, price: float = 0, cost: float = 0,
                stock: int = 0, description: str = "", external_id: str = "") -> int:
    ext = external_id or f"local-{abs(hash((title, price))) % 10**8}"
    with connect(db_path) as conn:
        cur = conn.execute(
            "INSERT INTO products(external_id,title,description,price,cost,stock) VALUES(?,?,?,?,?,?)",
            (ext, title, description, price, cost, stock))
        conn.execute("INSERT OR IGNORE INTO inventory(product_external_id,stock) VALUES(?,?)", (ext, stock))
        return int(cur.lastrowid or 0)


def list_products(db_path: str) -> list[dict]:
    with connect(db_path) as conn:
        out = []
        for r in conn.execute("SELECT * FROM products ORDER BY id"):
            d = dict(r)
            d["completeness"] = completeness(d)
            d["title_check"] = check_title(d["title"])
            out.append(d)
        return out
