# Codex Usage HUD

`Codex Usage HUD` is a small Windows desktop companion for Codex. It automatically opens Codex's Usage dialog, reads the 5-hour and weekly remaining allowances, then shows them in a compact floating HUD.

## Status

Early Windows 10/11 preview. The reader is validated against the current Codex desktop UI; interface changes can require an update.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -e ".[dev]"
.\.venv\Scripts\python -m codex_usage_hud.app
```

## Privacy

The app does not upload usage data, prompts, source code, chats, or screenshots. Usage-window images are never written to disk.
See [PRIVACY.md](PRIVACY.md) for details.

## License

MIT.
