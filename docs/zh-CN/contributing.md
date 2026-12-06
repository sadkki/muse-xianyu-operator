[English](../en/contributing.md) | 简体中文

# 参与贡献

欢迎在 Apache License 2.0 下参与贡献。

1. Fork 仓库并创建主题分支。
2. 安装依赖：`uv sync --extra dev`。
3. 做能解决问题的最小改动。不添加占位实现，不把未测试的行为写成已实现。
4. 在同一次改动中同步更新中英文两版文档（见仓库根目录 `AGENTS.md`）。
5. 提交 PR 前运行检查：

```bash
uv run ruff check .
uv run mypy src
uv run pytest -q
python3 scripts/check_docs.py
```

本项目作者署名为 `ergou`。不要提交凭证、真实客户数据或卡密；测试数据一律使用虚构内容。
