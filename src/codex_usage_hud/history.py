"""Local usage-history calculations without network access."""

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Sequence


@dataclass(frozen=True)
class UsagePoint:
    allowance: str
    remaining_percent: int
    observed_at: datetime


def consumption_rate(points: Sequence[UsagePoint], allowance: str, now: datetime) -> int | None:
    """Return percentage points consumed over the closest valid 30-minute interval."""
    current = max((point for point in points if point.allowance == allowance and point.observed_at <= now), key=lambda point: point.observed_at, default=None)
    candidates = [point for point in points if point.allowance == allowance and timedelta(minutes=25) <= now - point.observed_at <= timedelta(minutes=35)]
    baseline = min(candidates, key=lambda point: abs((now - point.observed_at).total_seconds() - 1800), default=None)
    if current is None or baseline is None:
        return None
    return max(0, baseline.remaining_percent - current.remaining_percent)
