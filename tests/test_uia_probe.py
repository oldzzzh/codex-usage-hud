from codex_usage_hud.domain import ReaderState
from codex_usage_hud.uia_probe import classify_accessible_text


def test_returns_compatible_when_both_allowance_labels_are_present() -> None:
    result = classify_accessible_text(["5 小时使用限制", "剩余 82%", "每周使用限额", "剩余 96%"])

    assert result.state is ReaderState.COMPATIBLE


def test_returns_incompatible_without_both_allowances() -> None:
    result = classify_accessible_text(["5 小时使用限制", "剩余 82%"])

    assert result.state is ReaderState.INCOMPATIBLE
