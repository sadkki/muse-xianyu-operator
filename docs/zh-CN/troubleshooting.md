[English](../en/troubleshooting.md) | 简体中文

# 故障排查

**`{"status": "BLOCKED", "error": "Guanjia credentials absent..."}`** —— 预期的运营错误以单个 JSON 对象输出到 stderr，退出码为 1。此错误需设置 `MUSE_XY_GUANJIA_APP_KEY` 与 `MUSE_XY_GUANJIA_APP_SECRET`，或改用文件导入。见[配置](configuration.md)。

**`{"status": "BLOCKED", "error": "emergency stop is active"}`** —— 此前执行的 `emergency-stop` 仍在生效，在清除之前所有会改变状态的命令都会被拒绝。先用 `uv run muse-xy audit-list` 查看审计日志，确认后再用 `uv run muse-xy emergency-resume` 清除。

**导入报告有 errors 但命令成功退出** —— 导入按行处理：合法行被导入，非法行列入 `errors` 并注明行号与原因。修正文件后重跑即可；导入以 `external_id` 为键做 upsert，重复运行安全。

**`doctor` 显示易店为 BLOCKED** —— 这是预期结果。未找到易店获授权的接口，请用手动导出加文件导入。见[平台接入](platform-integration.md)。

**数据库不存在 / 报表为空** —— 先运行 `uv run muse-xy init`，并确认 `MUSE_XY_DATABASE_PATH` 指向你导入数据的那个数据库。
