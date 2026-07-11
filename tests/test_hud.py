from PySide6.QtWidgets import QApplication

from codex_usage_hud.hud import HudWindow


def test_edge_collapse_hides_content_and_hover_expansion_restores_full_width() -> None:
    app = QApplication.instance() or QApplication([])
    hud = HudWindow("en")
    hud.show()
    app.processEvents()

    hud._collapse("left")

    assert hud.width() == 6
    assert not hud._content.isVisible()
    hud._expand()
    assert hud.width() == 420
    assert hud._content.isVisible()
    hud.close()
