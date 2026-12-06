[English](../en/feature-guide.md) | 简体中文

# 功能指南

所有命令以 `uv run muse-xy <command>` 形式运行，输出 JSON。

| 命令 | 作用 |
| --- | --- |
| `init` | 创建数据库并注册默认定时任务 |
| `doctor` | 显示数据库路径、紧急停止状态与各适配器能力 |
| `import-products <file>` | 从 CSV/JSON 导入商品，带校验 |
| `import-orders <file>` | 从 CSV/JSON 导入订单，带校验 |
| `product-list` | 商品列表，含完整度评分与标题检查 |
| `product-add` | 在本地新增一个商品 |
| `order-list` | 订单列表与异常（如已付款超时未发货） |
| `inventory-check` | 库存与低库存标记；卡密库存只存数量与哈希 |
| `delivery-status` | 基于导入记录的发货计数与异常（仅监控） |
| `pricing-suggest <product>` | 规则定价建议：成本加成、同类中位数、上下限保护 |
| `finance-report` | 按日与汇总的收入、成本、手续费与利润 |
| `analytics-report` | 按日销量、热销商品、滞销库存、已发货比例 |
| `kb-add`、`kb-search`、`kb-suggest` | 知识库条目、TF-IDF 式检索、回复建议 |
| `approval-list`、`approval-request`、`approval-approve`、`approval-reject` | 写操作审批流程 |
| `audit-list` | 最近的审计日志 |
| `emergency-stop`、`emergency-resume` | 设置或清除全局停止标记 |
| `scheduler-run-due` | 执行到期的本地任务（分析快照、库存检查） |

说明：

- 回复建议始终带有 `requires_approval: true`，不会自动发送。
- 卡密明文永不入库。`inventory` 只保存 SHA-256 哈希与数量，并按设计拒绝明文存储。
- 定价是确定性规则，输出中包含用于计算建议价的 `reason` 说明。
