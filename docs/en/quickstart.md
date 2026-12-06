[简体中文](../zh-CN/quickstart.md) | English

# Quickstart

All commands below were run against the code in this repository. They use the fictional sample data in `examples/`.

```bash
uv run muse-xy init
uv run muse-xy doctor
uv run muse-xy import-products examples/sample_products.csv
uv run muse-xy import-orders examples/sample_orders.csv
uv run muse-xy product-list
uv run muse-xy order-list
uv run muse-xy inventory-check
uv run muse-xy delivery-status
uv run muse-xy finance-report
uv run muse-xy analytics-report
```

Every command prints JSON to stdout. Import commands report `ok`, `errors`, and `total` counts; rows that fail validation are listed in `errors` and are not imported. See the [Feature guide](feature-guide.md) for the remaining commands.
