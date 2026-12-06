from .db import connect
from .errors import ApprovalRequired


def request_approval(db_path: str, action: str, detail: str = "") -> int:
    with connect(db_path) as conn:
        cur = conn.execute(
            "INSERT INTO approvals(action, detail) VALUES(?,?)", (action, detail)
        )
        return int(cur.lastrowid or 0)


def list_approvals(db_path: str) -> list[dict]:
    with connect(db_path) as conn:
        return [dict(r) for r in conn.execute("SELECT * FROM approvals ORDER BY id DESC")]


def decide(db_path: str, approval_id: int, approved: bool) -> bool:
    with connect(db_path) as conn:
        cur = conn.execute(
            "UPDATE approvals SET status=? WHERE id=? AND status='pending'",
            ("approved" if approved else "rejected", approval_id),
        )
        return cur.rowcount > 0


def require_approved(db_path: str, approval_id: int) -> None:
    with connect(db_path) as conn:
        row = conn.execute("SELECT status FROM approvals WHERE id=?", (approval_id,)).fetchone()
    if row is None or row["status"] != "approved":
        raise ApprovalRequired(f"approval {approval_id} is not approved")
