[English](../en/requirements.md) | 简体中文

# 环境要求

- Python 3.12（见 `.python-version`）
- [uv](https://docs.astral.sh/uv/) 管理依赖；也可以用 `pip` 加虚拟环境作为备选
- Git，用于克隆与版本管理
- SQLite 由 Python 标准库提供，无需单独安装数据库服务
- 可选：闲鱼管家开放平台凭证（`appKey` / `appSecret`）。没有凭证时，该适配器报告 `BLOCKED`，不会发起真实调用。

2026-12-06 在开发环境实测：Python 3.12.3、git 2.43.0、持久化 Linux 虚拟机。该环境未预装 `uv`，后以用户级方式安装。
