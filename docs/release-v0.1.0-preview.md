# Release notes / 发布说明: v0.1.0-preview

## 中文

`Codex Usage HUD`（中文名：`口袋 Codex`）是一个 Windows 桌面小工具，用来低打扰地查看
Codex 的 5 小时额度和每周额度剩余情况。

### 本次包含

- 顶部工具栏风格 HUD，支持“极简”和“标准”两种显示模式。
- 支持浅色、深色、跟随系统三种外观；默认浅色，更接近 Codex 工具栏。
- 显示 5 小时额度和每周额度的剩余百分比、颜色状态和重置倒计时。
- 支持中文和英文界面，并根据系统语言自动选择。
- 后台刷新尽量不打断输入：不会自动聚焦 Codex、点击菜单或打开“使用情况”弹窗。
- 支持本地快照缓存；后台读不到完整数据时，会保留上一次成功同步的结果。
- 支持空闲机会同步：当数据较旧、Codex 不在前台且用户空闲时，才尝试一次同步。
- 托盘菜单支持立即同步、切换显示模式、切换外观、检查更新、打开本地数据目录和退出。

### 下载文件

发布到 GitHub Release 时请附带：

- `CodexUsageHUD-Setup.exe`
- `CodexUsageHUD-portable.zip`
- `SHA256SUMS.txt`

如果在本机没有安装 Inno Setup，只会生成便携 ZIP 和校验文件。GitHub release workflow 会安装
Inno Setup，并在推送 `v*` tag 后自动发布安装包和便携包。

### 隐私说明

- 不上传遥测。
- 不自动更新。
- 不上传提示词、聊天内容、源代码、账号凭据或截图。
- 本地偏好设置和上一次成功同步的用量快照只保存在当前电脑。

### 已知限制

- 当前预览版仅支持 Windows 10/11。
- 读取逻辑依赖当前 Codex 桌面端界面；未来 Codex UI 改动后，可能需要更新本工具。

## English

`Codex Usage HUD` (`口袋 Codex` in Chinese) is a small Windows desktop companion
for Codex. It gives a low-interruption view of your 5-hour and weekly remaining
allowances.

### What's included

- Small top-toolbar HUD with Compact and Standard display modes.
- Light, Dark, and System appearance modes. Light is the default.
- 5-hour and weekly percentage bars, status colors, and reset countdowns.
- Chinese and English UI with automatic language selection.
- Non-disruptive background refresh: it does not focus Codex, click menus, or
  open the Usage dialog automatically.
- Local snapshot fallback when background reading cannot obtain complete data.
- Idle opportunity sync when cached data is stale, Codex is not foreground, and
  the user is idle.
- Tray controls for sync, display mode, appearance, update check, local data
  folder, and quit.

### Download

Attach these artifacts to the GitHub Release:

- `CodexUsageHUD-Setup.exe`
- `CodexUsageHUD-portable.zip`
- `SHA256SUMS.txt`

If building locally without Inno Setup, only the portable ZIP and checksum file
are created. The GitHub release workflow installs Inno Setup and publishes both
artifacts when a `v*` tag is pushed.

### Privacy

- No telemetry.
- No automatic updates.
- No prompt, chat, source-code, credential, or screenshot upload.
- Local preferences and the last successful usage snapshot stay on the local
  computer.

### Known limitations

- Windows 10/11 only in this preview.
- The reader depends on the current Codex desktop UI, so future Codex UI changes
  may require an app update.

## SHA256

For the latest local build:

```text
F61CF14D03F5A42D819D5980C1BF9F14FE51CA02FE5F4100938F39607FC13AD0  CodexUsageHUD-Setup.exe
C9941EA7F56CDC2388BD13A6069F6FEF724044AB496ECDDA673E0BD8A7B27486  CodexUsageHUD-portable.zip
```

Regenerate `dist/SHA256SUMS.txt` after every release build and use the generated
value as the source of truth.

## Suggested release title / 建议标题

```text
Codex Usage HUD v0.1.0-preview
```

## Suggested GitHub release body / 建议 GitHub Release 正文

```markdown
# Codex Usage HUD v0.1.0-preview

## 中文

第一版公开预览：Codex Usage HUD / 口袋 Codex。

亮点：

- 显示 Codex 5 小时额度和每周额度剩余情况。
- 支持极简 / 标准两种 HUD 模式。
- 支持浅色 / 深色 / 跟随系统三种外观。
- 支持中文和英文界面。
- 后台刷新尽量不打断输入，并支持本地快照缓存。
- 提供当前用户安装包和便携 ZIP。

隐私：

- 不上传遥测。
- 不自动更新。
- 不上传提示词、聊天内容、源代码、账号凭据或截图。

已知限制：

- 当前预览版仅支持 Windows 10/11。
- 读取逻辑依赖当前 Codex 桌面端界面；未来 Codex UI 改动后，可能需要更新本工具。

## English

First public preview of Codex Usage HUD / 口袋 Codex.

Highlights:

- Shows Codex 5-hour and weekly remaining allowance.
- Compact and Standard HUD modes.
- Light, Dark, and System appearance modes.
- Chinese and English UI.
- Non-disruptive background refresh with local snapshot fallback.
- Current-user installer and portable ZIP.

Privacy:

- No telemetry.
- No automatic updates.
- No prompt, chat, source-code, credential, or screenshot upload.

Known limitations:

- Windows 10/11 only in this preview.
- The reader depends on the current Codex desktop UI, so future Codex UI changes may require an app update.
```
