[简体中文](../zh-CN/configuration.md) | English

# Configuration

Configuration uses environment variables with the `MUSE_XY_` prefix, or a local `.env` file (see `.env.example`). Never commit a real `.env` file.

| Key | Default | Meaning |
| --- | --- | --- |
| `MUSE_XY_DATABASE_PATH` | `data/operator.db` | SQLite database path |
| `MUSE_XY_GUANJIA_APP_KEY` | empty | Guanjia Open Platform app key |
| `MUSE_XY_GUANJIA_APP_SECRET` | empty | Guanjia Open Platform app secret |
| `MUSE_XY_GUANJIA_BASE_URL` | `https://open.goofish.pro` | Guanjia API base URL |
| `MUSE_XY_DELIVERY_TIMEOUT_HOURS` | `24` | Paid-but-undelivered threshold used in code defaults |
| `MUSE_XY_LOW_STOCK_THRESHOLD` | `3` | Default low-stock threshold |

Secrets belong only in your local environment. They must never appear in source code, docs, or test fixtures.
