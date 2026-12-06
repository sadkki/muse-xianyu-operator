[简体中文](../zh-CN/requirements.md) | English

# Requirements

- Python 3.12 (see `.python-version`)
- [uv](https://docs.astral.sh/uv/) for dependency management, or `pip` with a virtual environment as a fallback
- Git, for cloning and version control
- SQLite is provided by the Python standard library; no database server is required
- Optional: Guanjia Open Platform credentials (`appKey` / `appSecret`) if you have them. Without credentials that adapter reports `BLOCKED` and no live call is made.

Verified in the development environment on 2026-12-06: Python 3.12.3, git 2.43.0, on a persistent Linux VM. `uv` was not preinstalled there and was installed user-locally.
