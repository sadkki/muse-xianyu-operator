#!/usr/bin/env bash
# Run the exact quickstart commands from docs/en/quickstart.md against a temp DB.
set -euo pipefail
export MUSE_XY_DATABASE_PATH="$(mktemp -d)/doc.db"
uv run muse-xy init
uv run muse-xy doctor
uv run muse-xy import-products examples/sample_products.csv
uv run muse-xy import-orders examples/sample_orders.csv
uv run muse-xy product-list
uv run muse-xy finance-report
uv run muse-xy analytics-report
echo "DOC EXAMPLES OK"
