from datetime import datetime

from codex_usage_hud.presentation import format_rate, format_reset_countdown, usage_color


def test_formats_precise_chinese_reset_countdown() -> None:
    assert format_reset_countdown(datetime(2026, 7, 11, 22, 31), None, datetime(2026, 7, 11, 21, 1), "zh_CN") == "1小时30分后重置"


def test_formats_english_reset_countdown() -> None:
    assert format_reset_countdown(datetime(2026, 7, 13, 1, 1), None, datetime(2026, 7, 11, 21, 1), "en") == "1d 4h until reset"


def test_formats_known_consumption_rate() -> None:
    assert format_rate(3, "zh_CN") == "近30分钟 -3%"


def test_usage_color_uses_exact_remaining_thresholds() -> None:
    assert usage_color(51) == "#34C759"
    assert usage_color(50) == "#FFCC00"
    assert usage_color(20) == "#FF9500"
    assert usage_color(9) == "#FF3B30"
