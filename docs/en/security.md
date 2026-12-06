[简体中文](../zh-CN/security.md) | English

# Security

- No credentials, card secrets, or customer data in source code, fixtures, or documentation. Sample data in `examples/` and `tests/fixtures/` is fictional.
- Card inventory stores counts and SHA-256 hashes only. Storing a plaintext card secret is refused by design (`UNSUPPORTED`).
- Write operations that affect external systems require an approval record (`approval-request`, then `approval-approve`). Reply suggestions are never sent automatically.
- The emergency stop (`emergency-stop`) is checked before every state-changing command: `init`, `import-products`, `import-orders`, `product-add`, `kb-add`, `approval-request`, `approval-approve`, `approval-reject`, and `scheduler-run-due`. While the stop is active, these commands are refused with `{"status": "BLOCKED", "error": "emergency stop is active"}` and exit code 1, and they change nothing. Read-only commands (lists, reports, `doctor`, suggestions) stay available, and `emergency-stop` / `emergency-resume` are never blocked.
- Expected operator errors (`BLOCKED`, `UNSUPPORTED`, `NOT_RUN`, `APPROVAL_REQUIRED`) are printed as a single JSON object on stderr with exit code 1 — never as a Python traceback.
- Every import, scheduler run, and stop/resume action is written to the audit log (`audit-list`).
- Before publishing, scan the full tree and git history for secrets. See also the repository root `SECURITY.md` for how to report a vulnerability.
