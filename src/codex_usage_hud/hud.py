"""Codex titlebar-aligned compact and standard usage overlay."""

from datetime import datetime

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QHBoxLayout, QLabel, QProgressBar, QVBoxLayout, QWidget

from .preferences import DisplayMode
from .presentation import format_reset_countdown, usage_color
from .sync import UsageSnapshot


class HudWindow(QWidget):
    def __init__(self, language: str, mode: DisplayMode = DisplayMode.COMPACT) -> None:
        super().__init__(None, Qt.Tool | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.setWindowTitle("CodexUsageHUD")
        self._language, self._mode, self._snapshot = language, mode, None
        self._rows: list[tuple[QProgressBar, QLabel, QLabel]] = []
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setStyleSheet("HudWindow{background:rgba(28,32,38,235);border:1px solid #363b43;border-radius:10px} QLabel{color:#e5e7eb;font-family:'Segoe UI';font-size:11px} QProgressBar{border:0;background:#3a4049;border-radius:2px;height:4px} QProgressBar::chunk{border-radius:2px}")
        self._build()

    @property
    def row_count(self) -> int:
        return len(self._rows)

    def _build(self) -> None:
        old = self.layout()
        if old:
            QWidget().setLayout(old)
        self._rows = []
        root = QVBoxLayout(self)
        if self._mode is DisplayMode.COMPACT:
            self.setFixedSize(180, 20); root.setContentsMargins(8, 2, 8, 2); root.addLayout(self._row("5h" if self._language == "en" else "5小时", True))
        else:
            self.setFixedSize(200, 76); root.setContentsMargins(10, 5, 10, 5); root.setSpacing(4)
            root.addLayout(self._row("5-hour" if self._language == "en" else "5小时用量", False)); root.addLayout(self._row("Weekly" if self._language == "en" else "每周用量", False))
        self.refresh_countdown()

    def _row(self, label: str, compact: bool):
        row = QHBoxLayout(); row.setSpacing(6); name = QLabel(label); name.setFixedWidth(32 if compact else 52)
        bar = QProgressBar(); bar.setTextVisible(False); bar.setFixedWidth(64); value = QLabel("--%"); value.setFixedWidth(28); detail = QLabel("--")
        row.addWidget(name); row.addWidget(bar); row.addWidget(value); row.addWidget(detail, 1)
        if compact: row.addWidget(QLabel("⌄"))
        self._rows.append((bar, value, detail)); return row

    def set_mode(self, mode: DisplayMode) -> None:
        if mode is not self._mode:
            self._mode = mode; self._build()

    def render(self, snapshot: UsageSnapshot, rates: tuple[int | None, int | None] = (None, None)) -> None:
        self._snapshot = snapshot; self.refresh_countdown()

    def refresh_countdown(self) -> None:
        if self._snapshot is None: return
        allowances = [self._snapshot.five_hour] if self._mode is DisplayMode.COMPACT else [self._snapshot.five_hour, self._snapshot.weekly]
        for (bar, value, detail), allowance in zip(self._rows, allowances, strict=True):
            color = usage_color(allowance.remaining_percent); bar.setValue(allowance.remaining_percent); bar.setStyleSheet(f"QProgressBar::chunk{{background:{color}}}"); value.setText(f"{allowance.remaining_percent}%"); value.setStyleSheet(f"QLabel{{color:{color};font-weight:600}}")
            detail.setText(format_reset_countdown(allowance.reset_at, allowance.raw_reset_text, datetime.now(), self._language))

    def align_to_codex(self, rect) -> None:
        # UI Automation rectangles are physical pixels, whereas Qt coordinates
        # may be device-independent pixels. Position this native tool window in
        # the same physical coordinate space to avoid high-DPI drift.
        from ctypes import byref, c_long, windll
        from ctypes import wintypes

        class RECT(__import__("ctypes").Structure):
            _fields_ = [("left", c_long), ("top", c_long), ("right", c_long), ("bottom", c_long)]

        current = RECT()
        hwnd = wintypes.HWND(int(self.winId()))
        windll.user32.GetWindowRect.argtypes = (wintypes.HWND, __import__("ctypes").POINTER(RECT))
        windll.user32.SetWindowPos.argtypes = (wintypes.HWND, wintypes.HWND, c_long, c_long, c_long, c_long, wintypes.UINT)
        windll.user32.GetWindowRect(hwnd, byref(current))
        width = current.right - current.left
        windll.user32.SetWindowPos(hwnd, wintypes.HWND(-1), rect.right() - width - 90, rect.top() + 4, 0, 0, 0x0001 | 0x0010)
