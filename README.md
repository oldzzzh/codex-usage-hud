# Codex Usage HUD

`Codex Usage HUD` is a small Windows desktop companion for Codex. It automatically opens Codex's Usage dialog, reads the 5-hour and weekly remaining allowances, then shows them in a compact floating HUD with reset countdowns and a local 30-minute consumption rate.

## Status

Windows 10/11 preview. The reader is validated against the current Codex desktop UI; interface changes can require an update. It is a local, current-user application: no administrator permission, telemetry, or automatic updates.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -e ".[dev]"
.\.venv\Scripts\python -m codex_usage_hud.app
```

## Privacy

The app does not upload usage data, prompts, source code, chats, or screenshots. Usage-window images are never written to disk.
See [PRIVACY.md](PRIVACY.md) for details.

## Install

Download either `CodexUsageHUD-Setup.exe` (current-user installer) or `CodexUsageHUD-portable.zip` from a GitHub Release. The app starts with the current user and appears when Codex is running. Drag it to either screen edge to collapse it to a small handle; hover the handle to expand it.

## License

MIT.
