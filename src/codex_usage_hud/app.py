"""Application lifecycle: local sync, history, tray, and countdown refresh."""

import os
import sys
from pathlib import Path

from PySide6.QtCore import QTimer, QUrl
from PySide6.QtGui import QAction, QDesktopServices, QIcon
from PySide6.QtWidgets import QApplication, QMenu, QStyle, QSystemTrayIcon

from .history import SnapshotStore, UsagePoint, consumption_rate
from .hud import HudWindow
from .i18n import system_language
from .process_monitor import codex_is_running
from .preferences import DisplayMode, PreferenceStore
from .snapshot_cache import SnapshotCache
from .startup import ensure_current_user_startup
from .sync import UsageSnapshot, background_sync_from_codex, sync_from_codex


def _data_folder() -> Path:
    return Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local")) / "CodexUsageHUD"


def _resource_path(relative_path: str) -> Path:
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[2]))
    return base / relative_path


def app_icon() -> QIcon:
    icon_path = _resource_path("assets/icon/pocket-codex.ico")
    return QIcon(str(icon_path)) if icon_path.exists() else QIcon()


def _rates(store: SnapshotStore, snapshot: UsageSnapshot) -> tuple[int | None, int | None]:
    now = snapshot.five_hour.observed_at
    points = store.load(now)
    return (
        consumption_rate(points, "five_hour", now),
        consumption_rate(points, "weekly", now),
    )


def read_automatic_snapshot() -> UsageSnapshot | None:
    return background_sync_from_codex()


def read_manual_snapshot() -> UsageSnapshot | None:
    return sync_from_codex()


def _align_to_codex(hud: HudWindow) -> None:
    try:
        from pywinauto import Desktop

        codex = next(item for item in Desktop(backend="uia").windows() if item.window_text() in {"ChatGPT", "Codex"})
        hud.align_to_codex(codex.rectangle())
    except Exception:
        return


def main() -> int:
    app = QApplication(sys.argv)
    icon = app_icon()
    if not icon.isNull():
        app.setWindowIcon(icon)
    language = system_language()
    folder = _data_folder()
    preferences = PreferenceStore(folder / "preferences.json")
    hud = HudWindow(language, preferences.load_mode())
    ensure_current_user_startup()
    store = SnapshotStore(folder / "history.jsonl")
    cache = SnapshotCache(folder / "last_snapshot.json")
    last_snapshot: UsageSnapshot | None = cache.load()

    def apply_snapshot(snapshot: UsageSnapshot) -> None:
        nonlocal last_snapshot
        last_snapshot = snapshot
        cache.save(snapshot)
        store.append(UsagePoint("five_hour", snapshot.five_hour.remaining_percent, snapshot.five_hour.observed_at))
        store.append(UsagePoint("weekly", snapshot.weekly.remaining_percent, snapshot.weekly.observed_at))
        hud.render(snapshot, _rates(store, snapshot))
        hud.show()
        _align_to_codex(hud)

    def refresh() -> None:
        if not codex_is_running():
            hud.hide()
            return
        snapshot = read_automatic_snapshot()
        if snapshot is not None:
            apply_snapshot(snapshot)
            return
        if last_snapshot is not None:
            hud.render(last_snapshot, _rates(store, last_snapshot))
            hud.show()
            _align_to_codex(hud)

    def manual_sync() -> None:
        snapshot = read_manual_snapshot()
        if snapshot is not None:
            apply_snapshot(snapshot)

    hud.move(app.primaryScreen().availableGeometry().right() - hud.width() - 20, 24)
    refresh()

    tray_icon = icon if not icon.isNull() else app.style().standardIcon(QStyle.SP_ComputerIcon)
    tray = QSystemTrayIcon(tray_icon, app)
    menu = QMenu()
    mode_menu = menu.addMenu("显示模式" if language == "zh_CN" else "Display Mode")
    compact = QAction("极简" if language == "zh_CN" else "Compact", tray)
    standard = QAction("标准" if language == "zh_CN" else "Standard", tray)
    for action, mode in ((compact, DisplayMode.COMPACT), (standard, DisplayMode.STANDARD)):
        action.setCheckable(True)
        action.setChecked(preferences.load_mode() is mode)
        action.triggered.connect(
            lambda checked, selected=mode: (
                preferences.save_mode(selected),
                hud.set_mode(selected),
                compact.setChecked(selected is DisplayMode.COMPACT),
                standard.setChecked(selected is DisplayMode.STANDARD),
                refresh(),
            )
        )
        mode_menu.addAction(action)

    sync_now = QAction("立即同步" if language == "zh_CN" else "Sync now", tray)
    show_hide = QAction("显示/隐藏" if language == "zh_CN" else "Show/Hide", tray)
    check_updates = QAction("检查更新" if language == "zh_CN" else "Check for updates", tray)
    open_folder = QAction("打开本地数据文件夹" if language == "zh_CN" else "Open local data folder", tray)
    quit_action = QAction("退出" if language == "zh_CN" else "Quit", tray)
    sync_now.triggered.connect(manual_sync)
    show_hide.triggered.connect(lambda: hud.setVisible(not hud.isVisible()))
    check_updates.triggered.connect(lambda: QDesktopServices.openUrl(QUrl("https://github.com/oldzzzh/codex-usage-hud/releases")))
    open_folder.triggered.connect(lambda: (folder.mkdir(parents=True, exist_ok=True), QDesktopServices.openUrl(QUrl.fromLocalFile(str(folder)))))
    quit_action.triggered.connect(app.quit)
    for action in (sync_now, show_hide, check_updates, open_folder, quit_action):
        menu.addAction(action)
    tray.setContextMenu(menu)
    tray.show()

    sync_timer = QTimer()
    sync_timer.timeout.connect(refresh)
    sync_timer.start(5 * 60 * 1000)

    presence_timer = QTimer()

    def watch_codex() -> None:
        if not codex_is_running():
            hud.hide()
        elif not hud.isVisible():
            refresh()

    presence_timer.timeout.connect(watch_codex)
    presence_timer.start(5 * 1000)

    countdown_timer = QTimer()
    countdown_timer.timeout.connect(hud.refresh_countdown)
    countdown_timer.start(60 * 1000)
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
