# 口袋 Codex

`Codex Usage HUD`（中文名：`口袋 Codex`）是一个 Windows 桌面小工具。它会在
Codex 顶部附近显示一个简洁的用量胶囊，用来查看 5 小时额度、每周额度和重置倒计时。

## 当前状态

当前为 Windows 10/11 预览版。读取规则基于当前 Codex 桌面端界面，未来 Codex
界面变化后可能需要更新。

这个应用只在本机当前用户下运行：

- 不需要管理员权限；
- 不上传遥测；
- 不自动更新；
- 不上传提示词、聊天、源码或截图。

## 使用方式

- 自动刷新不会打断输入，不会聚焦 Codex，不会自动点击菜单，也不会自动打开“使用情况”弹窗。
- 如果后台读取不到新的额度，HUD 会保留上一次成功同步的数据，并继续在本地刷新倒计时。
- 如果数据已经较旧、Codex 不在前台，并且用户已经空闲一段时间，应用会尝试一次机会同步。
- 托盘菜单提供“立即同步”。只有你主动点击时，应用才允许打开 Codex 的使用情况界面读取最新数据。
- 托盘菜单可在“极简”和“标准”两种显示模式之间切换。
- 外观可在“浅色 / 深色 / 跟随系统”之间切换。默认使用浅色，更接近 Codex 顶部工具栏。
- 点击 HUD 本身也会触发一次手动同步。

## 本地运行

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -e ".[dev]"
.\.venv\Scripts\python -m codex_usage_hud.app
```

## 安装

从 GitHub Release 下载 `CodexUsageHUD-Setup.exe` 或 `CodexUsageHUD-portable.zip`。
安装包仅安装到当前用户目录。

## 许可证

MIT。
