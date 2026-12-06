from muse_xianyu_operator.adapters.guanjia import sign
from muse_xianyu_operator.services import finance, inventory, pricing, products


def test_title_banned():
    assert products.check_title("稳赚课程")["ok"] is False
    assert products.check_title("Normal title")["ok"] is True


def test_pricing_floor(tmp_path):
    db = str(tmp_path / "t.db")
    products.add_product(db, "Item A", price=10, cost=10, stock=5, external_id="X1")
    s = pricing.suggest(db, "X1", margin=0.5, floor_price=20)
    assert s["suggested_price"] >= 20


def test_finance(tmp_path):
    from muse_xianyu_operator.adapters.file_import import import_orders
    db = str(tmp_path / "t.db")
    import_orders(db, "tests/fixtures/orders.csv")
    r = finance.report(db)
    assert r["total"]["orders"] == 2
    assert r["total"]["revenue"] == 40.0
    assert r["total"]["profit"] == round(40 - 8 - 0.4, 2)


def test_inventory_hash_only(tmp_path):
    db = str(tmp_path / "t.db")
    out = inventory.set_card_stock(db, "X1", ["CARD-SECRET-1"])
    assert out["stored"] == "hashes_only"
    rows = inventory.check(db)
    assert "card_hashes" not in rows[0]
    from pathlib import Path
    assert b"CARD-SECRET-1" not in Path(db).read_bytes()


def test_sign_deterministic():
    a = sign({"b": "2", "a": "1"}, "secret", timestamp="1700000000")
    b = sign({"a": "1", "b": "2"}, "secret", timestamp="1700000000")
    assert a == b and len(a) == 64


def test_import_validation(tmp_path):
    from muse_xianyu_operator.adapters.file_import import import_products
    db = str(tmp_path / "t.db")
    r = import_products(db, "tests/fixtures/products.csv")
    assert r["ok"] == 1 and len(r["errors"]) == 1
