[简体中文](README.zh-CN.md) | English

# muse-xianyu-operator

A local-first operations CLI for Xianyu (Goofish) sellers, designed to be driven by Muse as the decision-making agent. It imports exported product and order data into SQLite and provides product planning, order monitoring, inventory checks, delivery-status monitoring, rule-based pricing suggestions, finance reports, analytics, and a support knowledge base — with approvals, an audit log, and an emergency stop.

Author: ergou · License: Apache-2.0 · Python 3.12

## What works today (verified locally)

- CSV/JSON import of products and orders, with per-row validation and error reporting
- Product listing with title compliance checks and completeness scoring
- Order anomaly detection (for example, paid but not delivered past a timeout)
- Inventory and low-stock checks; card stock stored as counts and SHA-256 hashes only
- Delivery-status monitoring from imported records
- Deterministic pricing suggestions with an explanation string
- Finance (revenue, cost, fees, profit) and analytics (sales by day, top products, dead stock)
- Knowledge base search and reply suggestions that always require human approval
- Approval workflow, audit log, emergency stop, and a SQLite-backed scheduler (`scheduler-run-due`)

## What is not verified or not supported

| Capability | Status | Reason |
| --- | --- | --- |
| Yidian Assistant official API | BLOCKED | No public official open API, webhook, or documented export API was found (checked 2026-12-06) |
| Yidian auto-delivery | — | Provided by Yidian itself; this project monitors status only and does not reimplement it |
| Browser/CDP automation of seller backends | UNSUPPORTED | Brittle and carries account risk; not implemented |
| Guanjia Open Platform live API | NOT_RUN | Signing helper is implemented and unit-tested; no credentials were available for a live call |
| Storing plaintext card secrets | UNSUPPORTED | Refused by design; hashes and counts only |

## Quickstart

```bash
uv sync --extra dev
uv run muse-xy init
uv run muse-xy doctor
uv run muse-xy import-products examples/sample_products.csv
uv run muse-xy import-orders examples/sample_orders.csv
uv run muse-xy finance-report
```

Full documentation: [docs/en/introduction.md](docs/en/introduction.md)

## Roadmap

- Verify the Guanjia Open Platform API live, once authorized credentials are available
- Add an official Yidian integration if an authorized API is published
- Refresh the Space operations dashboard automatically from the CLI JSON output (a snapshot-based Space was built on 2026-12-06 in the maintainer's Muse environment; spec: `space/README.md`)

## License

Apache License 2.0. See `LICENSE` and `NOTICE`.
