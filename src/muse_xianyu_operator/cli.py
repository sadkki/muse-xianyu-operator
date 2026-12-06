import json
from typing import Any

import typer

from . import approvals, audit, safety, scheduler
from .adapters.file_import import FileImportAdapter, import_orders, import_products
from .adapters.guanjia import GuanjiaAdapter
from .adapters.yidian import YidianAdapter
from .config import get_settings
from .db import init_db
from .errors import OperatorError
from .services import analytics, delivery, finance, inventory, orders, pricing, products, support


class _App(typer.Typer):
    """Render expected operator errors as clean JSON instead of a traceback."""

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        try:
            return super().__call__(*args, **kwargs)
        except OperatorError as exc:
            typer.echo(json.dumps({"status": exc.status, "error": str(exc)}, ensure_ascii=False), err=True)
            raise SystemExit(1) from exc


app = _App(help="Muse Xianyu Operator - local, approval-gated operations CLI")


def _db() -> str:
    return get_settings().database_path


def _guard_write() -> None:
    """Single emergency-stop check used by every state-changing command."""
    safety.ensure_running(_db())


def _out(data: object) -> None:
    typer.echo(json.dumps(data, ensure_ascii=False, indent=2))


@app.command()
def init() -> None:
    _guard_write()
    p = init_db(_db())
    scheduler.register_defaults(_db())
    audit.log(_db(), "init", str(p))
    _out({"status": "OK", "database": str(p)})


@app.command()
def doctor() -> None:
    s = get_settings()
    caps = [FileImportAdapter().detect(), YidianAdapter().detect(), GuanjiaAdapter(s).detect()]
    _out({"database": s.database_path, "emergency_stop": safety.is_stopped(_db()),
          "capabilities": [c.__dict__ for c in caps]})


@app.command("import-products")
def import_products_cmd(file: str) -> None:
    _guard_write()
    _out(import_products(_db(), file))


@app.command("import-orders")
def import_orders_cmd(file: str) -> None:
    _guard_write()
    _out(import_orders(_db(), file))


@app.command("product-list")
def product_list() -> None:
    _out(products.list_products(_db()))


@app.command("product-add")
def product_add(title: str, price: float = 0, cost: float = 0, stock: int = 0, description: str = "") -> None:
    _guard_write()
    pid = products.add_product(_db(), title, price, cost, stock, description)
    audit.log(_db(), "product_add", title)
    _out({"id": pid, "title_check": products.check_title(title)})


@app.command("order-list")
def order_list() -> None:
    _out({"orders": orders.list_orders(_db()), "anomalies": orders.anomalies(_db())})


@app.command("inventory-check")
def inventory_check(threshold: int = 3) -> None:
    _out(inventory.check(_db(), threshold))


@app.command("delivery-status")
def delivery_status() -> None:
    _out(delivery.status(_db()))


@app.command("pricing-suggest")
def pricing_suggest(product: str, margin: float = 0.3) -> None:
    _out(pricing.suggest(_db(), product, margin))


@app.command("finance-report")
def finance_report() -> None:
    _out(finance.report(_db()))


@app.command("analytics-report")
def analytics_report() -> None:
    _out(analytics.report(_db()))


@app.command("kb-add")
def kb_add(question: str, answer: str, keywords: str = "") -> None:
    _guard_write()
    _out({"id": support.add_entry(_db(), question, answer, keywords)})


@app.command("kb-search")
def kb_search(query: str) -> None:
    _out(support.search(_db(), query))


@app.command("kb-suggest")
def kb_suggest(query: str) -> None:
    _out(support.suggest_reply(_db(), query))


@app.command("approval-list")
def approval_list() -> None:
    _out(approvals.list_approvals(_db()))


@app.command("approval-request")
def approval_request(action: str, detail: str = "") -> None:
    _guard_write()
    _out({"id": approvals.request_approval(_db(), action, detail), "status": "pending"})


@app.command("approval-approve")
def approval_approve(approval_id: int) -> None:
    _guard_write()
    _out({"id": approval_id, "changed": approvals.decide(_db(), approval_id, True)})


@app.command("approval-reject")
def approval_reject(approval_id: int) -> None:
    _guard_write()
    _out({"id": approval_id, "changed": approvals.decide(_db(), approval_id, False)})


@app.command("audit-list")
def audit_list(limit: int = 50) -> None:
    _out(audit.list_entries(_db(), limit))


@app.command("emergency-stop")
def emergency_stop() -> None:
    safety.set_stop(_db(), True)
    audit.log(_db(), "emergency_stop", "")
    _out({"emergency_stop": True})


@app.command("emergency-resume")
def emergency_resume() -> None:
    safety.set_stop(_db(), False)
    audit.log(_db(), "emergency_resume", "")
    _out({"emergency_stop": False})


@app.command("scheduler-run-due")
def scheduler_run_due() -> None:
    _guard_write()
    _out(scheduler.run_due(_db()))


if __name__ == "__main__":
    app()
