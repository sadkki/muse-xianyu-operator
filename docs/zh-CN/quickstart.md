[English](../en/quickstart.md) | 简体中文

# 快速开始

以下命令均已在本仓库代码上实际运行，使用 `examples/` 中的虚构示例数据。

```bash
uv run muse-xy init
uv run muse-xy doctor
uv run muse-xy import-products examples/sample_products.csv
uv run muse-xy import-orders examples/sample_orders.csv
uv run muse-xy product-list
uv run muse-xy order-list
uv run muse-xy inventory-check
uv run muse-xy delivery-status
uv run muse-xy finance-report
uv run muse-xy analytics-report
```

所有命令都以 JSON 输出到标准输出。导入命令报告 `ok`、`errors` 与 `total`；校验失败的行会列入 `errors`，不会被导入。其余命令见[功能指南](feature-guide.md)。
