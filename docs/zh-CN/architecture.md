[English](../en/architecture.md) | 简体中文

# 架构

单体模块化架构。不引入微服务，也不引入未经需求证明的额外基础设施。

```text
src/muse_xianyu_operator/
  cli.py          Typer 命令；所有命令输出 JSON
  config.py       pydantic-settings，MUSE_XY_ 前缀
  db.py           SQLite 建表与连接管理（标准库 sqlite3）
  models.py       pydantic 数据模型
  errors.py       BlockedError、UnsupportedError、NotRunError、ApprovalRequired
  audit.py        SQLite 中的只追加审计日志
  approvals.py    pending / approved / rejected 审批记录
  safety.py       存于 SQLite 的紧急停止标记
  scheduler.py    存于 SQLite 的到期任务注册表
  adapters/       基础能力协议、file_import、yidian、guanjia
  services/       products、orders、inventory、delivery、pricing、
                  finance、analytics、support
```

数据流：文件由 `adapters/file_import.py` 导入 SQLite；services 只读写本地数据库；唯一的外部调用位于 `adapters/guanjia.py`，并受凭证、审批与紧急停止约束。
