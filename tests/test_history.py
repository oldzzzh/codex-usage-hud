from datetime import datetime

from codex_usage_hud.history import SnapshotStore, UsagePoint, consumption_rate


def point(remaining_percent: int, time: str) -> UsagePoint:
    return UsagePoint("five_hour", remaining_percent, datetime.strptime(f"2026-07-11 {time}", "%Y-%m-%d %H:%M"))


def test_calculates_percentage_points_consumed_in_30_minutes() -> None:
    assert consumption_rate([point(90, "10:00"), point(84, "10:30")], "five_hour", point(84, "10:30").observed_at) == 6


def test_returns_none_when_no_point_exists_in_sampling_window() -> None:
    assert consumption_rate([point(90, "09:00"), point(84, "10:30")], "five_hour", point(84, "10:30").observed_at) is None


def test_snapshot_store_persists_points_and_prunes_entries_older_than_30_days(tmp_path) -> None:
    store = SnapshotStore(tmp_path / "history.jsonl")
    store.append(UsagePoint("five_hour", 90, datetime(2026, 6, 10, 10, 0)))
    store.append(UsagePoint("weekly", 80, datetime(2026, 7, 11, 10, 0)))

    points = store.load(datetime(2026, 7, 11, 10, 0))

    assert points == [UsagePoint("weekly", 80, datetime(2026, 7, 11, 10, 0))]
