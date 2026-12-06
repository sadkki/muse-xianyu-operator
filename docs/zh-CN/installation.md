[English](../en/installation.md) | 简体中文

# 安装

克隆仓库后用 uv 同步依赖：

```bash
git clone <repository-url> muse-xianyu-operator
cd muse-xianyu-operator
uv sync --extra dev
```

通过 uv 运行 CLI：

```bash
uv run muse-xy --help
uv run muse-xy init
uv run muse-xy doctor
```

`init` 创建 SQLite 数据库（默认 `data/operator.db`，见[配置](configuration.md)）。`doctor` 输出数据库路径、紧急停止状态，以及每个适配器的能力检测结果。本地流程不需要任何账号凭证。
