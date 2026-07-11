# 口袋 Codex

`Codex Usage HUD`（中文名：`口袋 Codex`）是一个 Windows 桌面小工具。它会在
Codex 顶部附近显示一个克制、轻量的用量指示条，让你直观看到 5 小时额度、每周额度、
剩余百分比和重置倒计时。

![口袋 Codex 浅色标准模式](docs/assets/hud-light-standard.png)

## 当前状态

当前是 Windows 10/11 预览版。读取逻辑基于当前 Codex 桌面端界面；未来如果 Codex
界面发生变化，可能需要更新本工具。

这个应用只在本机当前用户下运行：

- 不需要管理员权限；
- 不上传遥测；
- 不自动更新；
- 不上传提示词、聊天内容、源代码、账号凭据或截图。

## 功能亮点

- 支持“极简”和“标准”两种 HUD 显示模式。
- 支持浅色、深色、跟随系统三种外观。默认使用浅色，更接近 Codex 顶部工具栏。
- 支持中英文界面，会根据系统语言自动选择。
- 同时显示 5 小时额度和每周额度，并显示重置倒计时。
- 剩余额度颜色规则：
  - 绿色：大于 50%；
  - 黄色：21% 到 50%；
  - 橙色：10% 到 20%；
  - 红色：低于 10%。
- 托盘菜单支持立即同步、切换显示模式、切换外观、检查更新和退出。

## 刷新逻辑

自动刷新会尽量避免打断输入：

- 后台读取不会聚焦 Codex、不会自动点击菜单、也不会自动打开“使用情况”弹窗。
- 如果后台读取不到完整的新数据，HUD 会保留上一次成功同步的数据，并继续在本地更新倒计时。
- 如果数据已经较旧、Codex 不在前台，并且用户已经空闲一段时间，应用才会尝试一次机会同步。
- 托盘菜单里的“立即同步”属于明确的手动同步；只有你主动触发时，应用才可能打开 Codex 的使用情况界面读取最新数据。
- 点击 HUD 本身也会触发一次手动同步。

## 安装

从 GitHub Release 下载其中一个文件：

- `CodexUsageHUD-Setup.exe`：当前用户安装包，不需要管理员权限。
- `CodexUsageHUD-portable.zip`：便携版，解压后运行 `CodexUsageHUD.exe`。

应用会把本地偏好设置和上一次成功读取的用量快照保存在当前用户的本地应用数据目录。

## 从源码运行

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -e ".[dev]"
.\.venv\Scripts\python -m codex_usage_hud.app
```

## 构建发布包

```powershell
.\.venv\Scripts\python -m pytest -q
powershell -ExecutionPolicy Bypass -File scripts\build_release.ps1
```

构建脚本会生成 `dist/CodexUsageHUD-portable.zip` 和 `dist/SHA256SUMS.txt`。如果本机安装了
Inno Setup，也会生成 `dist/CodexUsageHUD-Setup.exe`。

## 隐私

见 [PRIVACY.md](PRIVACY.md)。

## 许可证

MIT。见 [LICENSE](LICENSE)。
