"""Launch a local preview of the Codex Usage HUD."""

import sys
from datetime import datetime
from PySide6.QtCore import QTimer
from PySide6.QtGui import QAction
from PySide6.QtWidgets import QApplication, QMenu, QSystemTrayIcon, QStyle
from .hud import HudWindow
from .sync import sync_from_codex

def main() -> int:
    app = QApplication(sys.argv); hud = HudWindow()
    def refresh() -> None:
        snapshot = sync_from_codex()
        if snapshot: hud.render(snapshot); hud.show()
        else: hud.hide()
    refresh()
    hud.move(app.primaryScreen().availableGeometry().right() - hud.width() - 20, 24); hud.show()
    tray = QSystemTrayIcon(app.style().standardIcon(QStyle.SP_ComputerIcon), app)
    menu = QMenu(); show_action = QAction("显示/隐藏", tray); quit_action = QAction("退出", tray)
    show_action.triggered.connect(lambda: hud.setVisible(not hud.isVisible())); quit_action.triggered.connect(app.quit)
    menu.addAction(show_action); menu.addAction(quit_action); tray.setContextMenu(menu); tray.show()
    timer = QTimer(); timer.timeout.connect(refresh); timer.start(5 * 60 * 1000)
    return app.exec()

if __name__ == "__main__": raise SystemExit(main())
