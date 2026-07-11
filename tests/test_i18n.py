from codex_usage_hud.i18n import language_for_locale


def test_uses_chinese_for_chinese_windows_locale() -> None:
    assert language_for_locale("zh_CN") == "zh_CN"


def test_uses_english_for_other_windows_locales() -> None:
    assert language_for_locale("ja_JP") == "en"
