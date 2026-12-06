[English](../en/testing.md) | 简体中文

# 测试

测试分为单元测试、一个集成测试与文档示例测试：

```bash
uv run pytest -q
uv run ruff check .
uv run mypy src
```

- 单元测试（`tests/test_units.py`）：标题合规检查、定价下限保护、财务汇总、卡密哈希（包括检查明文卡密不出现在数据库文件中）、管家签名辅助函数、导入校验。
- 集成测试（`tests/test_integration.py`）：导入 fixture 商品与订单后，核对财务、分析与审计记录。
- 文档示例测试（`tests/test_doc_examples.py`）：在临时数据库上运行[快速开始](quickstart.md)中的命令。
- 紧急停止回归测试（`tests/test_emergency_stop.py`）：停止生效时，所有会改变状态的命令都会被拒绝并输出干净的 JSON，且数据库保持不变；只读命令继续可用；恢复后写入恢复正常；被拒绝的调用以退出码 1 结束且不带 traceback。

测试记录使用的状态词：真实运行验证过的功能为 `OK`；未运行的为 `NOT_RUN`；因缺少授权接口或凭证受阻的为 `BLOCKED`；本项目拒绝实现的功能为 `UNSUPPORTED`。Mock 或单元测试通过不等于真实业务验证通过。

## 测试记录（2026-12-06，开发虚拟机）

| 检查 | 结果 |
| --- | --- |
| pytest | OK —— 8 passed |
| ruff | OK —— 全部检查通过 |
| mypy | OK —— 24 个源文件无问题 |
| scripts/check_docs.py | OK —— 15 对双语文档校验通过 |
| scripts/verify_doc_examples.sh | OK —— 快速开始命令已在临时数据库上跑通 |
| 管家真实接口 | NOT_RUN —— 无凭证 |
| 易店真实接口 | BLOCKED —— 未找到获授权的接口 |

## 全新环境验收（2026-12-06）

将提交 `1903435` 干净克隆到独立目录（不带 `.venv`、数据库和 `.env`），从零安装并完成端到端验收。环境：Python 3.12.3、uv 0.13.13。

| 检查 | 结果 |
| --- | --- |
| 按 `uv.lock` 执行 `uv sync --extra dev` | OK —— 之后 `git status` 干净（锁文件被严格遵循） |
| ruff / mypy / pytest | OK —— 全部检查通过；24 个源文件无问题；8 passed |
| `scripts/check_docs.py` / `scripts/verify_doc_examples.sh` | OK —— 15 对双语文档校验通过；`DOC EXAMPLES OK` |
| 完整数据流（init → 导入 → 财务/分析/定价/知识库/审批/审计） | OK —— 营收 108.8、成本 18.0、费用 1.09、利润 89.71、订单 3 笔 |
| 持续运行（`scheduler-run-due` 连跑 3 次） | OK —— 首次执行两个默认任务，后续报告 `SKIPPED_NOT_DUE`；财务总额不变；SQLite `integrity_check` = ok |
| 紧急停止 | 部分通过 —— 停止期间 `doctor` 报告 `emergency_stop: true`，受保护的 `import-products`、`import-orders`、`scheduler-run-due` 以 `BlockedError: emergency stop is active` 失败（退出码 1，以未处理 traceback 形式呈现）；只读命令与未受保护的本地写入（如 `product-add`）**不会**被拦截。执行 `emergency-resume` 后导入恢复正常 |
| 异常恢复（坏 CSV：价格非法、缺标题、一行合法） | OK —— 导入报告 `ok=1` 并逐行报错（`row 1: invalid numeric field`、`row 2: missing title`）；原财务数据完好；完整性 ok |
| 重复导入同一样例文件 | OK —— 按 `external_id` upsert：商品与订单均无重复，财务总额不变，完整性 ok |
| 安全扫描（受控文件与完整 git 历史） | OK —— 未发现私钥、令牌或真实凭证赋值；`.env` 未受控、`.env.example` 值为空、无 `*.db` 受控。命中均为误报：`uv.lock` 的包哈希/URL，以及 `tests/test_units.py` 中的虚构测试值 |

验收后仍未解决的状态：管家真实接口 `NOT_RUN`（无凭证）；易店官方接口 `BLOCKED`（未找到获授权的接口）。

## 0.1.1 缺陷修复（2026-12-06）

全新环境验收发现两个缺陷，均已在 0.1.1 中修复，并由 `tests/test_emergency_stop.py` 覆盖：

| 缺陷 | 修复 |
| --- | --- |
| 紧急停止覆盖不全 —— 此前只有 `import-products`、`import-orders`、`scheduler-run-due` 检查停止标记，停止期间 `product-add` 仍可成功执行 | 所有会改变状态的命令（`init`、`import-products`、`import-orders`、`product-add`、`kb-add`、`approval-request`、`approval-approve`、`approval-reject`、`scheduler-run-due`）现在都会在执行任何操作前通过同一个共享辅助函数检查停止标记。只读命令不受影响；`emergency-stop` 与 `emergency-resume` 永不被拦截 |
| 被拦截的命令以未处理的 Python traceback 形式失败 | CLI 入口统一捕获类型化运营错误（`BlockedError`、`UnsupportedError`、`NotRunError`、`ApprovalRequired`），以 JSON 形式 `{"status": ..., "error": ...}` 输出到 stderr，退出码为 1。未预期的异常仍照常抛出 |

修复后验证：`ruff` 全部检查通过；`mypy` 24 个源文件无问题；`pytest` 10 passed（原有 8 个 + 新增 2 个回归测试）；`scripts/check_docs.py` 通过。
