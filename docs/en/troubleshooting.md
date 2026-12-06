[简体中文](../zh-CN/troubleshooting.md) | English

# Troubleshooting

**`{"status": "BLOCKED", "error": "Guanjia credentials absent..."}`** — Expected operator errors are printed as one JSON object on stderr with exit code 1. For this one, set `MUSE_XY_GUANJIA_APP_KEY` and `MUSE_XY_GUANJIA_APP_SECRET`, or use file import instead. See [Configuration](configuration.md).

**`{"status": "BLOCKED", "error": "emergency stop is active"}`** — A previous `emergency-stop` is still in effect; every state-changing command is refused until it is cleared. Clear it with `uv run muse-xy emergency-resume` after checking the audit log (`uv run muse-xy audit-list`).

**Import reports errors but exits successfully** — Import is row-based: valid rows are imported and invalid rows are listed under `errors` with the row number and reason. Fix the file and re-run; imports are upserts keyed by `external_id`, so re-running is safe.

**`doctor` shows Yidian as BLOCKED** — Expected. No authorized Yidian API was found; use manual export plus file import. See [Platform integration](platform-integration.md).

**Database not found / empty reports** — Run `uv run muse-xy init` first, and check `MUSE_XY_DATABASE_PATH` points at the database you imported into.
