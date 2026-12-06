from muse_xianyu_operator import audit
from muse_xianyu_operator.adapters.file_import import import_orders, import_products
from muse_xianyu_operator.services import analytics, finance


def test_full_flow(tmp_path):
    db = str(tmp_path / "op.db")
    assert import_products(db, "tests/fixtures/products.csv")["ok"] == 1
    assert import_orders(db, "tests/fixtures/orders.csv")["ok"] == 2
    assert finance.report(db)["total"]["orders"] == 2
    assert analytics.report(db)["orders_total"] == 2
    assert len(audit.list_entries(db)) >= 2
