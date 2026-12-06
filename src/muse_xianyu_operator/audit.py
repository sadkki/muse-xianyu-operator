from .db import connect


def log(db_path: str, action: str, detail: str = "") -> int:
    with connect(db_path) as conn:
        cur = conn.execute(
            "INSERT INTO audit_log(action, detail) VALUES(?,?)", (action, detail)
        )
        return int(cur.lastrowid or 0)


def list_entries(db_path: str, limit: int = 50) -> list[dict]:
    with connect(db_path) as conn:
        rows = conn.execute(
            "SELECT * FROM audit_log ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
        return [dict(r) for r in rows]
