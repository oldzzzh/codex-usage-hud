from datetime import datetime

from codex_usage_hud.sync import extract_usage_snapshot


def test_extracts_two_allowances_from_real_usage_text() -> None:
    snapshot = extract_usage_snapshot(
        [
            "5 小时使用限制",
            "将于 19:15 重置",
            "剩余 28%",
            "每周使用限额",
            "将于 7月18日 重置",
            "剩余 89%",
        ],
        datetime(2026, 7, 11, 18, 0),
    )

    assert snapshot.five_hour.remaining_percent == 28
    assert snapshot.weekly.remaining_percent == 89


def test_rejects_partial_usage_text() -> None:
    assert extract_usage_snapshot(["5 小时使用限制", "剩余 28%"], datetime(2026, 7, 11, 18, 0)) is None
