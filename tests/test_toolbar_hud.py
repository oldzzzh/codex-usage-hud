from PySide6.QtWidgets import QApplication

from codex_usage_hud.hud import HudWindow
from codex_usage_hud.preferences import DisplayMode


def test_compact_mode_is_one_row_and_no_taller_than_twenty_pixels() -> None:
    app = QApplication.instance() or QApplication([])
    hud = HudWindow("en", DisplayMode.COMPACT)
    assert hud.height() <= 20
    assert hud.row_count == 1
    hud.close()


def test_standard_mode_has_two_rows() -> None:
    app = QApplication.instance() or QApplication([])
    hud = HudWindow("en", DisplayMode.STANDARD)
    assert hud.row_count == 2
    assert 36 <= hud.height() <= 44
    assert hud.width() >= 340
    hud.close()
