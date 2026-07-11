"""Small local preference store for the explicitly selected HUD mode."""

import json
from enum import StrEnum
from pathlib import Path


class DisplayMode(StrEnum):
    COMPACT = "compact"
    STANDARD = "standard"


class PreferenceStore:
    def __init__(self, path: Path) -> None:
        self.path = path

    def load_mode(self) -> DisplayMode:
        try:
            value = json.loads(self.path.read_text(encoding="utf-8"))["mode"]
            return DisplayMode(value)
        except (FileNotFoundError, OSError, ValueError, KeyError, TypeError, json.JSONDecodeError):
            return DisplayMode.COMPACT

    def save_mode(self, mode: DisplayMode) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps({"mode": mode.value}) + "\n", encoding="utf-8")
