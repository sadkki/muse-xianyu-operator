# AGENTS.md

Rules for anyone (human or agent) changing this repository.

## Bilingual documentation sync (mandatory)

- `README.md` is English by default; `README.zh-CN.md` is Simplified Chinese.
- Tutorials live in `docs/en/` and `docs/zh-CN/`. Every file exists in both languages, with a language-switch link at the top pointing at its counterpart.
- Any new feature, interface change, configuration change, or install-flow change must update both the English and Chinese documentation in the same change. Content, version, features, and usage must stay consistent across languages.
- Document only commands, options, config keys, and file paths that exist in the code. Verify them (for example with `--help`) before writing them down. Unimplemented work belongs in the Roadmap only.

## Honesty rules

- Status vocabulary: `OK` (verified by a real run), `NOT_RUN` (not run), `BLOCKED` (missing authorized interface or credentials), `UNSUPPORTED` (refused by design). Never report a mock or unit test as live verification, and never add placeholder implementations or fake success states.
- No secrets, real customer data, or card secrets in code, docs, fixtures, or git history. Card inventory is counts and hashes only.
- Write operations on external systems require an approval record. The emergency stop must be checked before external operations.

## Checks

Run before committing: `uv run ruff check .`, `uv run mypy src`, `uv run pytest -q`, `python3 scripts/check_docs.py`.
