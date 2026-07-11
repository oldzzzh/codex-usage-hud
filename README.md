# Codex Usage HUD

`Codex Usage HUD` is a small Windows desktop companion for Codex. It shows your
5-hour and weekly remaining allowances in a restrained top-toolbar HUD, with
percentage bars and reset countdowns.

Chinese name: `口袋 Codex`.

![Codex Usage HUD light standard mode](docs/assets/hud-light-standard.png)

## Status

Windows 10/11 preview. The reader is validated against the current Codex
desktop UI; future Codex UI changes may require an app update.

This app is local and current-user only:

- no administrator permission;
- no telemetry;
- no automatic updates;
- no prompt, chat, source-code, credential, or screenshot upload.

## Highlights

- Compact and Standard HUD modes.
- Light, Dark, and System appearance modes. Light is the default.
- Chinese and English UI, selected automatically from the system language.
- 5-hour and weekly allowance display with reset countdowns.
- Status colors for remaining allowance:
  - green: above 50%;
  - yellow: 21% to 50%;
  - orange: 10% to 20%;
  - red: below 10%.
- System tray controls for sync, mode switching, appearance switching, update
  check, and quitting the app.

## Refresh behavior

Automatic refresh is designed to avoid interrupting typing:

- The background reader does not focus Codex, click menus, or open the Usage
  dialog.
- If background reading cannot obtain a complete fresh snapshot, the HUD keeps
  the last successful snapshot and updates reset countdowns locally.
- If the last successful data is stale, Codex is not the foreground window, and
  the user has been idle long enough, the app may run one quiet opportunity
  sync.
- `Sync now` in the tray menu is explicit manual sync. Manual sync may open
  Codex's Usage surface because the user requested it.
- Clicking the HUD also requests manual sync.

## Install

Download one of these files from a GitHub Release:

- `CodexUsageHUD-Setup.exe` — current-user installer, no admin permission.
- `CodexUsageHUD-portable.zip` — portable folder; unzip and run
  `CodexUsageHUD.exe`.

The app stores local preferences and the last successful usage snapshot under
the current user's local app-data directory.

## Run from source

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -e ".[dev]"
.\.venv\Scripts\python -m codex_usage_hud.app
```

## Build a release package

```powershell
.\.venv\Scripts\python -m pytest -q
powershell -ExecutionPolicy Bypass -File scripts\build_release.ps1
```

The build script creates `dist/CodexUsageHUD-portable.zip` and
`dist/SHA256SUMS.txt`. If Inno Setup is installed, it also creates
`dist/CodexUsageHUD-Setup.exe`.

## Privacy

See [PRIVACY.md](PRIVACY.md).

## License

MIT. See [LICENSE](LICENSE).
