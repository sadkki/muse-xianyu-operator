# Changelog

## 0.1.1 - 2026-12-06

- Fix: the emergency stop now guards every state-changing CLI command (`init`, `import-products`, `import-orders`, `product-add`, `kb-add`, `approval-request`, `approval-approve`, `approval-reject`, `scheduler-run-due`), not only imports and scheduled runs. Read-only commands stay available while stopped; `emergency-stop` and `emergency-resume` are never blocked.
- Fix: expected operator errors (`BlockedError`, `UnsupportedError`, `NotRunError`, `ApprovalRequired`) are reported as a clean JSON object (`{"status": ..., "error": ...}`) with exit code 1 instead of an unhandled Python traceback.
- Regression tests for both fixes in `tests/test_emergency_stop.py`.

## 0.1.0 - 2026-12-06

- Initial release: local SQLite-backed operations CLI (`muse-xy`)
- File import (CSV/JSON) for products and orders with validation
- Product, order, inventory, delivery-monitoring, pricing, finance, analytics, and support-KB services
- Approval workflow, audit log, emergency stop, SQLite-backed scheduler
- Yidian adapter reports BLOCKED (no authorized API found); Guanjia adapter with HMAC signing helper, live API NOT_RUN
- Bilingual documentation (English default, Simplified Chinese) with a doc checker in CI
