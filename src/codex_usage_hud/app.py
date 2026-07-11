"""Launch a local preview of the Codex Usage HUD."""

import sys
from datetime import datetime
from PySide6.QtWidgets import QApplication
from .hud import HudWindow
from .sync import extract_usage_snapshot

def main() -> int:
    app = QApplication(sys.argv); hud = HudWindow()
    sample = extract_usage_snapshot(["5 小时使用限制", "将于 19:15 重置", "剩余 28%", "每周使用限额", "将于 7月18日 重置", "剩余 89%"], datetime.now())
    if sample: hud.render(sample)
    hud.move(app.primaryScreen().availableGeometry().right() - hud.width() - 20, 24); hud.show()
    return app.exec()

if __name__ == "__main__": raise SystemExit(main())
