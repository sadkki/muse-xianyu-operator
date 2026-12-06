from .db import connect
from .errors import BlockedError

KEY = "emergency_stop"


def set_stop(db_path: str, stopped: bool) -> None:
    with connect(db_path) as conn:
        conn.execute(
            "INSERT INTO meta(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
            (KEY, "1" if stopped else "0"),
        )


def is_stopped(db_path: str) -> bool:
    with connect(db_path) as conn:
        row = conn.execute("SELECT value FROM meta WHERE key=?", (KEY,)).fetchone()
        return bool(row and row["value"] == "1")


def ensure_running(db_path: str) -> None:
    if is_stopped(db_path):
        raise BlockedError("emergency stop is active")
