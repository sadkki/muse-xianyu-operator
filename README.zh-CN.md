[English](README.md) | 简体中文

# muse-xianyu-operator

面向闲鱼卖家的本地优先运营命令行工具，由 Muse 作为运营决策智能体驱动。它把导出的商品与订单数据导入 SQLite，并提供商品策划、订单监控、库存检查、发货状态监控、规则定价建议、财务报表、运营分析与客服知识库，同时具备审批、审计日志与紧急停止。

作者：ergou · 协议：Apache-2.0 · Python 3.12

## 当前已实现（已在本地验证）

- CSV/JSON 导入商品与订单，逐行校验并报告错误
- 商品列表，含标题合规检查与完整度评分
- 订单异常检测（例如已付款超时未发货）
- 库存与低库存检查；卡密库存只存数量与 SHA-256 哈希
- 基于导入记录的发货状态监控
- 确定性定价建议，附计算说明
- 财务（收入、成本、手续费、利润）与运营分析（按日销量、热销商品、滞销库存）
- 知识库检索与回复建议，始终需要人工审批
- 审批流程、审计日志、紧急停止与基于 SQLite 的定时任务（`scheduler-run-due`）

## 未验证或不支持

| 能力 | 状态 | 原因 |
| --- | --- | --- |
| 易店助手官方接口 | BLOCKED | 未找到公开的官方开放 API、Webhook 或有文档的导出接口（2026-12-06 核查） |
| 易店自动发货 | — | 由易店助手本身提供；本项目只监控状态，不重复实现 |
| 对卖家后台的浏览器 / CDP 自动化 | UNSUPPORTED | 稳定性差且有账号风险；不予实现 |
| 闲鱼管家开放平台真实接口 | NOT_RUN | 签名辅助函数已实现并通过单元测试；无可用凭证做真实调用 |
| 存储卡密明文 | UNSUPPORTED | 按设计拒绝；只存哈希与数量 |

## 快速开始

```bash
uv sync --extra dev
uv run muse-xy init
uv run muse-xy doctor
uv run muse-xy import-products examples/sample_products.csv
uv run muse-xy import-orders examples/sample_orders.csv
uv run muse-xy finance-report
```

完整文档：[docs/zh-CN/introduction.md](docs/zh-CN/introduction.md)

## 开发路线图

- 在获得授权凭证后，对闲鱼管家开放平台接口做真实验证
- 若易店助手发布获授权的接口，再补官方接入
- 让 Space 运营工作台自动从 CLI 的 JSON 输出刷新（快照版工作台已于 2026-12-06 在维护者的 Muse 环境中建成；规格见 `space/README.md`）

## 协议

Apache License 2.0，见 `LICENSE` 与 `NOTICE`。
