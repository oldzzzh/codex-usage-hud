from datetime import datetime

from codex_usage_hud.domain import AllowanceSnapshot
from codex_usage_hud.snapshot_cache import SnapshotCache
from codex_usage_hud.sync import UsageSnapshot


def test_snapshot_cache_round_trips_last_successful_snapshot(tmp_path) -> None:
    observed = datetime(2026, 7, 12, 2, 0)
    snapshot = UsageSnapshot(
        AllowanceSnapshot("five_hour", 51, observed, datetime(2026, 7, 12, 6, 27), "将于 06:27 重置"),
        AllowanceSnapshot("weekly", 60, observed, datetime(2026, 7, 18, 0, 0), "将于 7月18日 重置"),
    )
    cache = SnapshotCache(tmp_path / "last_snapshot.json")

    cache.save(snapshot)

    assert cache.load() == snapshot


def test_snapshot_cache_ignores_missing_or_invalid_file(tmp_path) -> None:
    cache = SnapshotCache(tmp_path / "last_snapshot.json")
    assert cache.load() is None

    cache.path.write_text("{not json", encoding="utf-8")

    assert cache.load() is None
