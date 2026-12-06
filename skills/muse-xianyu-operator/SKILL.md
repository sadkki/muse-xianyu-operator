---
name: muse-xianyu-operator
description: Operate the muse-xianyu-operator CLI for Xianyu seller operations - import, monitoring, pricing, finance, analytics, and KB reply suggestions, under approval and emergency-stop rules.
---

# Muse Xianyu Operator

Use the `muse-xy` CLI (run as `uv run muse-xy <command>` from the project root). All commands print JSON.

## Workflow

1. Run `doctor` first and read the capability list. Respect each status: `OK`, `BLOCKED`, `NOT_RUN`, `UNSUPPORTED`. Never present a BLOCKED or NOT_RUN capability as working.
2. Import data with `import-products` / `import-orders`; report the `ok` / `errors` counts exactly as returned.
3. Use `order-list`, `delivery-status`, `inventory-check`, `finance-report`, and `analytics-report` for read-only analysis.
4. Pricing and reply work is suggestion-only: `pricing-suggest`, `kb-suggest`. A KB suggestion always has `requires_approval: true`.

## Rules

- Any write operation on an external system needs an approval record first: `approval-request`, wait for `approval-approve`. Never auto-send a customer reply.
- If `emergency-stop` is active, stop and say so. Only resume with `emergency-resume` after the operator confirms.
- Never ask for, store, or print card secrets, passwords, or API secrets. Card stock is counts and hashes only.
- Yidian auto-delivery belongs to Yidian; monitor it via `delivery-status`, do not try to reimplement or automate the Yidian backend in a browser.
