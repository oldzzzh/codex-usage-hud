from datetime import datetime

from codex_usage_hud.history import UsagePoint, consumption_rate


def point(remaining_percent: int, time: str) -> UsagePoint:
    return UsagePoint("five_hour", remaining_percent, datetime.strptime(f"2026-07-11 {time}", "%Y-%m-%d %H:%M"))


def test_calculates_percentage_points_consumed_in_30_minutes() -> None:
    assert consumption_rate([point(90, "10:00"), point(84, "10:30")], "five_hour", point(84, "10:30").observed_at) == 6


def test_returns_none_when_no_point_exists_in_sampling_window() -> None:
    assert consumption_rate([point(90, "09:00"), point(84, "10:30")], "five_hour", point(84, "10:30").observed_at) is None
