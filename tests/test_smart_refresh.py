from datetime import datetime, timedelta

from codex_usage_hud.smart_refresh import should_run_opportunity_sync


def test_opportunity_sync_requires_stale_data_idle_user_and_codex_not_foreground() -> None:
    now = datetime(2026, 7, 12, 9, 0)
    stale = now - timedelta(minutes=31)

    assert should_run_opportunity_sync(stale, now, idle_seconds=20, codex_is_foreground=False)
    assert not should_run_opportunity_sync(stale, now, idle_seconds=19, codex_is_foreground=False)
    assert not should_run_opportunity_sync(stale, now, idle_seconds=20, codex_is_foreground=True)
    assert not should_run_opportunity_sync(now - timedelta(minutes=29), now, idle_seconds=20, codex_is_foreground=False)


def test_opportunity_sync_can_run_when_there_is_no_successful_snapshot_yet() -> None:
    now = datetime(2026, 7, 12, 9, 0)

    assert should_run_opportunity_sync(None, now, idle_seconds=20, codex_is_foreground=False)
