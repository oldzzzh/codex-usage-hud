# Changelog / 变更日志

## 0.1.0-preview

### 中文

`Codex Usage HUD` / `口袋 Codex` 的第一版公开预览。

#### 新增

- Windows 桌面 HUD，用于显示 Codex 5 小时额度和每周额度剩余情况。
- 支持“极简”和“标准”两种显示模式。
- 支持浅色、深色、跟随系统三种外观。
- 支持中英文界面，并根据系统语言自动选择。
- 显示重置倒计时。
- 后台刷新尽量不打断输入，并支持本地快照缓存。
- 当缓存数据较旧、Codex 不在前台且用户空闲时，支持空闲机会同步。
- 托盘菜单支持同步、显示模式、外观、检查更新、本地数据目录和退出。
- 支持当前用户安装包和便携 ZIP 的构建流程。
- 增加口袋风格应用图标和托盘图标资源。

#### 已知限制

- 当前预览版仅支持 Windows。
- 读取逻辑依赖当前 Codex 桌面端界面；未来 Codex UI 改动后，可能需要更新本工具。
- 暂不内置自动更新；用户需要从 GitHub Releases 下载新版。

### English

Initial public preview of `Codex Usage HUD` / `口袋 Codex`.

#### Added

- Windows desktop HUD for Codex 5-hour and weekly usage allowances.
- Compact and Standard display modes.
- Light, Dark, and System appearance modes.
- Chinese and English UI with automatic language selection.
- Reset countdown display.
- Non-disruptive background refresh with local snapshot fallback.
- Idle opportunity sync when cached data is stale and Codex is not foreground.
- System tray controls for sync, mode, appearance, update check, local data, and
  quit.
- Current-user installer and portable ZIP build scripts.
- Pocket-style app icon and tray icon assets.

#### Known limitations

- Windows only for this preview.
- The reader depends on the current Codex desktop UI structure. A future Codex UI
  change may require an update.
- Automatic update is intentionally not included. Users are directed to download
  new versions from GitHub Releases.
