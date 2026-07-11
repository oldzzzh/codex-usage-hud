# Codex Usage HUD

`Codex Usage HUD` is a small Windows desktop companion for Codex. It shows the
5-hour and weekly remaining allowances in a compact top-toolbar capsule with
reset countdowns.

The Chinese product name is `口袋 Codex`.

## Status

Windows 10/11 preview. The reader is validated against the current Codex
desktop UI; future Codex UI changes may require an update.

The app is local and current-user only:

- no administrator permission;
- no telemetry;
- no automatic updates;
- no prompt, chat, source-code, or screenshot upload.

## Behavior

- Automatic refresh is non-disruptive. It does not focus Codex, click menus, or
  open the Usage dialog.
- If background reading cannot obtain fresh allowance data, the HUD keeps the
  last successful snapshot and updates the reset countdown locally.
- If the last successful data is stale, Codex is not the foreground window, and
  the user has been idle, the app may run one quiet opportunity sync.
- The tray menu has `Sync now` for explicit manual sync. Manual sync may open
  Codex's Usage surface because the user requested it.
- Display mode can be switched between Compact and Standard from the tray menu.
- Appearance can be switched between Light, Dark, and System. Light is the
  default because it blends better with Codex's toolbar.
- Clicking the HUD also requests a manual sync.

## Run Locally

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -e ".[dev]"
.\.venv\Scripts\python -m codex_usage_hud.app
```

## Install

Download either `CodexUsageHUD-Setup.exe` or `CodexUsageHUD-portable.zip` from a
GitHub Release. The installer is current-user only.

## License

MIT.
