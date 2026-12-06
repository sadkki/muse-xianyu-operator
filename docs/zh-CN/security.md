[English](../en/security.md) | 简体中文

# 安全

- 源码、测试数据与文档中不得出现凭证、卡密明文与真实客户数据。`examples/` 与 `tests/fixtures/` 中的数据均为虚构。
- 卡密库存只保存数量与 SHA-256 哈希。按设计拒绝明文存储（`UNSUPPORTED`）。
- 影响外部系统的写操作必须先有审批记录（`approval-request` 后 `approval-approve`）。回复建议永不自动发送。
- 每个会改变状态的命令执行前都会检查紧急停止状态（`emergency-stop`）：`init`、`import-products`、`import-orders`、`product-add`、`kb-add`、`approval-request`、`approval-approve`、`approval-reject` 与 `scheduler-run-due`。停止生效期间，这些命令会被拒绝，输出 `{"status": "BLOCKED", "error": "emergency stop is active"}` 并以退出码 1 结束，且不产生任何状态变更。只读命令（列表、报告、`doctor`、建议）不受影响，`emergency-stop` 与 `emergency-resume` 本身永不被拦截。
- 预期的运营错误（`BLOCKED`、`UNSUPPORTED`、`NOT_RUN`、`APPROVAL_REQUIRED`）以单个 JSON 对象输出到 stderr，退出码为 1，永不以 Python traceback 形式呈现。
- 每次导入、定时任务运行与停止/恢复操作都会写入审计日志（`audit-list`）。
- 发布前须扫描全部文件与 Git 历史，确认无敏感信息。漏洞报告方式见仓库根目录 `SECURITY.md`。
