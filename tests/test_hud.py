from datetime import datetime, timedelta

from PySide6.QtWidgets import QApplication

from codex_usage_hud.domain import AllowanceSnapshot
from codex_usage_hud.hud import HudWindow
from codex_usage_hud.preferences import DisplayMode, ThemeMode
from codex_usage_hud.sync import UsageSnapshot


def snapshot() -> UsageSnapshot:
    now = datetime.now().replace(second=0, microsecond=0)
    return UsageSnapshot(
        AllowanceSnapshot("five_hour", 51, now, now + timedelta(hours=4, minutes=28), "将于 19:27 重置"),
        AllowanceSnapshot("weekly", 60, now, now + timedelta(days=5, hours=23), "将于 7月18日 重置"),
    )


def test_user_selected_standard_mode_rebuilds_the_hud() -> None:
    app = QApplication.instance() or QApplication([])
    hud = HudWindow("en")
    hud.show()
    app.processEvents()

    hud.set_mode(DisplayMode.STANDARD)
    assert hud.row_count == 2
    assert hud.height() == 44
    hud.close()


def test_hud_defaults_to_light_theme_and_can_switch_to_dark() -> None:
    app = QApplication.instance() or QApplication([])
    hud = HudWindow("en")

    assert hud.theme_mode is ThemeMode.LIGHT
    assert hud.theme_tokens()["background"] == (245, 245, 247, 252)

    hud.set_theme(ThemeMode.DARK)

    assert hud.theme_mode is ThemeMode.DARK
    assert hud.theme_tokens()["background"] == (28, 32, 38, 255)
    hud.close()


def test_chinese_hud_uses_short_labels_and_full_reset_text() -> None:
    app = QApplication.instance() or QApplication([])
    hud = HudWindow("zh_CN", DisplayMode.STANDARD)
    hud.render(snapshot())
    app.processEvents()

    texts = hud.visible_texts()
    assert "5小时" in texts
    assert "每周" in texts
    assert "5小时用量" not in texts
    assert "每周用量" not in texts
    assert any(text.endswith("后重置") and "4小时27分" in text for text in texts)
    assert any(text.endswith("后重置") and "5天22小时" in text for text in texts)
    hud.close()


def test_english_hud_uses_short_labels_and_full_reset_text() -> None:
    app = QApplication.instance() or QApplication([])
    hud = HudWindow("en", DisplayMode.STANDARD)
    hud.render(snapshot())
    app.processEvents()

    texts = hud.visible_texts()
    assert "5h" in texts
    assert "Weekly" in texts
    assert "5-hour usage" not in texts
    assert "weekly usage" not in texts
    assert any(text == "resets in 4h 27m" for text in texts)
    assert any(text == "resets in 5d 22h" for text in texts)
    hud.close()


def test_toolbar_geometry_keeps_complete_reset_text_visible() -> None:
    app = QApplication.instance() or QApplication([])
    compact = HudWindow("zh_CN", DisplayMode.COMPACT)
    standard = HudWindow("zh_CN", DisplayMode.STANDARD)

    compact.render(snapshot())
    standard.render(snapshot())
    app.processEvents()

    assert compact.height() <= 20
    assert compact.width() >= 340
    assert 36 <= standard.height() <= 44
    assert standard.width() >= 340
    compact.close()
    standard.close()
