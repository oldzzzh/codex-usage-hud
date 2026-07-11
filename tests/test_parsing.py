from datetime import datetime

from codex_usage_hud.parsing import parse_percent, parse_reset_text


def test_parses_chinese_remaining_percent() -> None:
    assert parse_percent("剩余 82%") == 82


def test_parses_english_remaining_percent() -> None:
    assert parse_percent("82% remaining") == 82


def test_returns_none_for_out_of_range_percent() -> None:
    assert parse_percent("剩余 182%") is None


def test_parses_same_day_chinese_reset_time() -> None:
    now = datetime(2026, 7, 11, 17, 0)

    assert parse_reset_text("将于 19:13 重置", now) == datetime(2026, 7, 11, 19, 13)


def test_returns_none_when_reset_text_cannot_be_parsed() -> None:
    now = datetime(2026, 7, 11, 17, 0)

    assert parse_reset_text("重置时间未知", now) is None


def test_parses_chinese_month_day_reset_time() -> None:
    now = datetime(2026, 7, 11, 18, 0)

    assert parse_reset_text("将于 7月18日 重置", now) == datetime(2026, 7, 18, 0, 0)
