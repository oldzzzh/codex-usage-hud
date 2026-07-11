# Changelog

## 0.1.0-preview

Initial public preview of Codex Usage HUD / 口袋 Codex.

### Added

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

### Known limitations

- Windows only for this preview.
- The reader depends on the current Codex desktop UI structure. A future Codex UI
  change may require an update.
- Automatic update is intentionally not included. Users are directed to download
  new versions from GitHub Releases.
