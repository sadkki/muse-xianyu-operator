[简体中文](../zh-CN/contributing.md) | English

# Contributing

Contributions are welcome under the Apache License 2.0.

1. Fork the repository and create a topic branch.
2. Install dependencies: `uv sync --extra dev`.
3. Make the smallest change that solves the problem. Do not add placeholder implementations or report untested behavior as working.
4. Update both language versions of the documentation in the same change (see `AGENTS.md` in the repository root).
5. Run the checks before opening a pull request:

```bash
uv run ruff check .
uv run mypy src
uv run pytest -q
python3 scripts/check_docs.py
```

Author attribution in this project is `ergou`. Do not commit credentials, real customer data, or card secrets — use fictional fixtures.
