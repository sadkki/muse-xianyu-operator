[简体中文](../zh-CN/feature-guide.md) | English

# Feature guide

All commands are run as `uv run muse-xy <command>` and print JSON.

| Command | What it does |
| --- | --- |
| `init` | Create the database and register default scheduled tasks |
| `doctor` | Show database path, emergency-stop state, adapter capabilities |
| `import-products <file>` | Import products from CSV/JSON with validation |
| `import-orders <file>` | Import orders from CSV/JSON with validation |
| `product-list` | List products with completeness score and title check |
| `product-add` | Add one product locally |
| `order-list` | List orders and anomalies (for example paid but not delivered past the timeout) |
| `inventory-check` | Stock levels and low-stock flags; card stock is counts and hashes only |
| `delivery-status` | Delivery counts and anomalies from imported records (monitoring only) |
| `pricing-suggest <product>` | Rule-based suggestion: cost plus margin, peer median, floor/ceiling guards |
| `finance-report` | Revenue, cost, fees, and profit by day and in total |
| `analytics-report` | Sales by day, top products, dead stock, delivered ratio |
| `kb-add`, `kb-search`, `kb-suggest` | Knowledge base entries, TF-IDF-style search, reply suggestions |
| `approval-list`, `approval-request`, `approval-approve`, `approval-reject` | Approval workflow for write operations |
| `audit-list` | Recent audit log entries |
| `emergency-stop`, `emergency-resume` | Set or clear the global stop flag |
| `scheduler-run-due` | Run due local jobs (analytics snapshot, inventory check) |

Notes:

- Reply suggestions always carry `requires_approval: true`. Nothing is sent automatically.
- Card secrets are never stored in plaintext. `inventory` stores SHA-256 hashes and counts only, and refuses plaintext storage by design.
- Pricing is deterministic and explainable: the output includes the reason string used to compute the suggestion.
