from PySide6.QtWidgets import QApplication

from codex_usage_hud.hud import HudWindow
from codex_usage_hud.preferences import DisplayMode


def test_user_selected_standard_mode_rebuilds_the_hud() -> None:
    app = QApplication.instance() or QApplication([])
    hud = HudWindow("en")
    hud.show()
    app.processEvents()

    hud.set_mode(DisplayMode.STANDARD)
    assert hud.row_count == 2
    assert hud.height() == 76
    hud.close()
