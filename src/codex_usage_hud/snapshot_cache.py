"""Persist the last successful usage snapshot for non-disruptive startup."""

import json
from datetime import datetime
from pathlib import Path
from typing import Any

from .domain import AllowanceSnapshot
from .sync import UsageSnapshot


class SnapshotCache:
    def __init__(self, path: Path) -> None:
        self.path = path

    def load(self) -> UsageSnapshot | None:
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            return UsageSnapshot(
                self._allowance(data["five_hour"]),
                self._allowance(data["weekly"]),
            )
        except (FileNotFoundError, OSError, ValueError, KeyError, TypeError, json.JSONDecodeError):
            return None

    def save(self, snapshot: UsageSnapshot) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(
            json.dumps(
                {
                    "five_hour": self._record(snapshot.five_hour),
                    "weekly": self._record(snapshot.weekly),
                },
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )

    def _allowance(self, data: dict[str, Any]) -> AllowanceSnapshot:
        return AllowanceSnapshot(
            str(data["allowance"]),
            int(data["remaining_percent"]),
            datetime.fromisoformat(str(data["observed_at"])),
            datetime.fromisoformat(str(data["reset_at"])) if data.get("reset_at") else None,
            data.get("raw_reset_text"),
        )

    def _record(self, allowance: AllowanceSnapshot) -> dict[str, Any]:
        return {
            "allowance": allowance.allowance,
            "remaining_percent": allowance.remaining_percent,
            "observed_at": allowance.observed_at.isoformat(),
            "reset_at": allowance.reset_at.isoformat() if allowance.reset_at else None,
            "raw_reset_text": allowance.raw_reset_text,
        }
