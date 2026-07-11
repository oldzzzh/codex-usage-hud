"""Small local preference store for the explicitly selected HUD mode."""

import json
from enum import StrEnum
from pathlib import Path


class DisplayMode(StrEnum):
    COMPACT = "compact"
    STANDARD = "standard"


class ThemeMode(StrEnum):
    LIGHT = "light"
    DARK = "dark"
    SYSTEM = "system"


class PreferenceStore:
    def __init__(self, path: Path) -> None:
        self.path = path

    def load_mode(self) -> DisplayMode:
        try:
            value = self._read()["mode"]
            return DisplayMode(value)
        except (FileNotFoundError, OSError, ValueError, KeyError, TypeError, json.JSONDecodeError):
            return DisplayMode.COMPACT

    def save_mode(self, mode: DisplayMode) -> None:
        data = self._read()
        data["mode"] = mode.value
        self._write(data)

    def load_theme(self) -> ThemeMode:
        try:
            value = self._read()["theme"]
            return ThemeMode(value)
        except (FileNotFoundError, OSError, ValueError, KeyError, TypeError, json.JSONDecodeError):
            return ThemeMode.LIGHT

    def save_theme(self, theme: ThemeMode) -> None:
        data = self._read()
        data["theme"] = theme.value
        self._write(data)

    def _read(self) -> dict[str, str]:
        try:
            data = json.loads(self.path.read_text(encoding="utf-8-sig"))
            return data if isinstance(data, dict) else {}
        except (FileNotFoundError, OSError, json.JSONDecodeError):
            return {}

    def _write(self, data: dict[str, str]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(data, ensure_ascii=False) + "\n", encoding="utf-8")
