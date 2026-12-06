[English](../en/automation.md) | 简体中文

# 自动化与定时任务

定时任务刻意保持简单：任务定义存放在 SQLite 的 `scheduled_tasks` 表中，`scheduler-run-due` 执行所有到期任务。

```bash
uv run muse-xy scheduler-run-due
```

`init` 注册的默认任务：`analytics-snapshot`（每 24 小时）与 `inventory-check`（每 12 小时）。未到期的任务报告 `SKIPPED_NOT_DUE`；已执行的任务报告 `OK` 并写入审计日志。

可用 Muse 定时任务、系统 cron 或其他调度器调用 `scheduler-run-due`，例如：

```cron
0 * * * * cd /path/to/muse-xianyu-operator && uv run muse-xy scheduler-run-due
```

紧急停止会阻止所有会改变状态的命令，包括 `scheduler-run-due`：`uv run muse-xy emergency-stop` 设置，`uv run muse-xy emergency-resume` 清除。见[安全](security.md)。
