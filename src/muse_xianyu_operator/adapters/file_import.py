import csv
import json
from pathlib import Path

from .. import audit
from ..db import connect
from .base import Capability


class FileImportAdapter:
    name = "file_import"

    def detect(self) -> Capability:
        return Capability("file_import", "OK", "CSV/JSON import into local SQLite", ["import_products", "import_orders"])


def _read_rows(path: str) -> list[dict]:
    p = Path(path)
    if p.suffix.lower() == ".json":
        data = json.loads(p.read_text(encoding="utf-8"))
        if not isinstance(data, list):
            raise ValueError("JSON root must be a list")
        return data
    with p.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def import_products(db_path: str, file_path: str) -> dict:
    rows, errors, ok = _read_rows(file_path), [], 0
    with connect(db_path) as conn:
        for i, r in enumerate(rows, 1):
            title = str(r.get("title", "")).strip()
            if not title:
                errors.append(f"row {i}: missing title")
                continue
            try:
                price, cost, stock = float(r.get("price") or 0), float(r.get("cost") or 0), int(r.get("stock") or 0)
            except ValueError:
                errors.append(f"row {i}: invalid numeric field")
                continue
            ext = str(r.get("external_id") or f"import-{i}")
            conn.execute(
                "INSERT INTO products(external_id,title,description,price,cost,stock,status) VALUES(?,?,?,?,?,?,?) "
                "ON CONFLICT(external_id) DO UPDATE SET title=excluded.title,price=excluded.price,cost=excluded.cost,stock=excluded.stock",
                (ext, title, str(r.get("description", "")), price, cost, stock, str(r.get("status") or "draft")),
            )
            conn.execute(
                "INSERT INTO inventory(product_external_id,stock) VALUES(?,?) ON CONFLICT(product_external_id) DO UPDATE SET stock=excluded.stock",
                (ext, stock),
            )
            ok += 1
    audit.log(db_path, "import_products", f"file={file_path} ok={ok} errors={len(errors)}")
    return {"ok": ok, "errors": errors, "total": len(rows)}


def import_orders(db_path: str, file_path: str) -> dict:
    rows, errors, ok = _read_rows(file_path), [], 0
    with connect(db_path) as conn:
        for i, r in enumerate(rows, 1):
            ext = str(r.get("external_id", "")).strip()
            if not ext:
                errors.append(f"row {i}: missing external_id")
                continue
            try:
                amount, cost, fee = float(r.get("amount") or 0), float(r.get("cost") or 0), float(r.get("fee") or 0)
            except ValueError:
                errors.append(f"row {i}: invalid numeric field")
                continue
            status = str(r.get("status") or "paid")
            conn.execute(
                "INSERT INTO orders(external_id,product_external_id,amount,cost,fee,status,created_at,delivered_at) VALUES(?,?,?,?,?,?,?,?) "
                "ON CONFLICT(external_id) DO UPDATE SET amount=excluded.amount,status=excluded.status,delivered_at=excluded.delivered_at",
                (ext, str(r.get("product_external_id", "")), amount, cost, fee, status,
                 str(r.get("created_at", "")), str(r.get("delivered_at", ""))),
            )
            if status in ("delivered", "paid", "shipped", "failed"):
                dstat = "delivered" if status == "delivered" else ("failed" if status == "failed" else "pending")
                conn.execute("INSERT INTO deliveries(order_external_id,status,updated_at) VALUES(?,?,?)",
                             (ext, dstat, str(r.get("delivered_at") or r.get("created_at", ""))))
            ok += 1
    audit.log(db_path, "import_orders", f"file={file_path} ok={ok} errors={len(errors)}")
    return {"ok": ok, "errors": errors, "total": len(rows)}
