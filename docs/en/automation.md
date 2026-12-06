[简体中文](../zh-CN/automation.md) | English

# Automation and scheduled tasks

Scheduled work is deliberately simple: task definitions live in the `scheduled_tasks` table in SQLite, and `scheduler-run-due` executes whatever is due.

```bash
uv run muse-xy scheduler-run-due
```

Default tasks registered by `init`: `analytics-snapshot` (every 24 hours) and `inventory-check` (every 12 hours). A task that is not due is reported as `SKIPPED_NOT_DUE`; a task that ran is reported as `OK` and written to the audit log.

Invoke `scheduler-run-due` from Muse scheduled tasks, system cron, or any other scheduler, for example:

```cron
0 * * * * cd /path/to/muse-xianyu-operator && uv run muse-xy scheduler-run-due
```

The emergency stop blocks every state-changing command, including `scheduler-run-due`: run `uv run muse-xy emergency-stop` to set it and `uv run muse-xy emergency-resume` to clear it. See [Security](security.md).
