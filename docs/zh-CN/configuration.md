[English](../en/configuration.md) | 简体中文

# 配置

配置使用 `MUSE_XY_` 前缀的环境变量，或本地 `.env` 文件（见 `.env.example`）。不要提交真实的 `.env` 文件。

| 配置项 | 默认值 | 说明 |
| --- | --- | --- |
| `MUSE_XY_DATABASE_PATH` | `data/operator.db` | SQLite 数据库路径 |
| `MUSE_XY_GUANJIA_APP_KEY` | 空 | 闲鱼管家开放平台 app key |
| `MUSE_XY_GUANJIA_APP_SECRET` | 空 | 闲鱼管家开放平台 app secret |
| `MUSE_XY_GUANJIA_BASE_URL` | `https://open.goofish.pro` | 管家接口基础地址 |
| `MUSE_XY_DELIVERY_TIMEOUT_HOURS` | `24` | 代码默认值中的未发货超时阈值 |
| `MUSE_XY_LOW_STOCK_THRESHOLD` | `3` | 默认低库存阈值 |

密钥只应出现在本地环境中，不得写入源码、文档或测试数据。
