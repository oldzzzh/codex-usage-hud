"""Current-user startup registration without administrator privileges."""

import os
import sys
from pathlib import Path


def ensure_current_user_startup() -> Path:
    startup = Path(os.environ["APPDATA"]) / "Microsoft" / "Windows" / "Start Menu" / "Programs" / "Startup"
    startup.mkdir(parents=True, exist_ok=True)
    launcher = startup / "CodexUsageHUD.cmd"
    command = f'@start "" "{sys.executable}"' if getattr(sys, "frozen", False) else f'@start "" "{sys.executable}" -m codex_usage_hud.app'
    launcher.write_text(command + "\r\n", encoding="utf-8")
    return launcher
