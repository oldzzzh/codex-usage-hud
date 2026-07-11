"""Local usage-history calculations without network access."""

import json
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path
from typing import Sequence


@dataclass(frozen=True)
class UsagePoint:
    allowance: str
    remaining_percent: int
    observed_at: datetime


class SnapshotStore:
    """A small local-only JSONL store containing no account or chat data."""

    def __init__(self, path: Path) -> None:
        self.path = path

    def append(self, point: UsagePoint) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        record = {
            "allowance": point.allowance,
            "remaining_percent": point.remaining_percent,
            "observed_at": point.observed_at.isoformat(),
        }
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")

    def load(self, now: datetime) -> list[UsagePoint]:
        if not self.path.exists():
            return []
        cutoff = now - timedelta(days=30)
        points: list[UsagePoint] = []
        for line in self.path.read_text(encoding="utf-8").splitlines():
            try:
                record = json.loads(line)
                point = UsagePoint(record["allowance"], int(record["remaining_percent"]), datetime.fromisoformat(record["observed_at"]))
            except (KeyError, TypeError, ValueError, json.JSONDecodeError):
                continue
            if point.observed_at >= cutoff:
                points.append(point)
        self.path.write_text(
            "".join(json.dumps({"allowance": p.allowance, "remaining_percent": p.remaining_percent, "observed_at": p.observed_at.isoformat()}, ensure_ascii=False) + "\n" for p in points),
            encoding="utf-8",
        )
        return points


def consumption_rate(points: Sequence[UsagePoint], allowance: str, now: datetime) -> int | None:
    """Return percentage points consumed over the closest valid 30-minute interval."""
    current = max((point for point in points if point.allowance == allowance and point.observed_at <= now), key=lambda point: point.observed_at, default=None)
    candidates = [point for point in points if point.allowance == allowance and timedelta(minutes=25) <= now - point.observed_at <= timedelta(minutes=35)]
    baseline = min(candidates, key=lambda point: abs((now - point.observed_at).total_seconds() - 1800), default=None)
    if current is None or baseline is None:
        return None
    return max(0, baseline.remaining_percent - current.remaining_percent)
