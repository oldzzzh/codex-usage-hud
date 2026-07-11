"""Codex titlebar-aligned compact and standard usage overlay."""

from dataclasses import dataclass
from datetime import datetime

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QHBoxLayout, QLabel, QProgressBar, QVBoxLayout, QWidget

from .preferences import DisplayMode
from .presentation import format_reset_countdown, usage_color
from .sync import UsageSnapshot


@dataclass(frozen=True)
class _HudRow:
    name: QLabel
    bar: QProgressBar
    value: QLabel
    detail: QLabel


class HudWindow(QWidget):
    def __init__(self, language: str, mode: DisplayMode = DisplayMode.COMPACT) -> None:
        super().__init__(None, Qt.Tool | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.setWindowTitle("CodexUsageHUD")
        self._language = language
        self._mode = mode
        self._snapshot: UsageSnapshot | None = None
        self._rows: list[_HudRow] = []
        self.setAttribute(Qt.WA_TranslucentBackground)
        self._build()

    @property
    def row_count(self) -> int:
        return len(self._rows)

    def visible_texts(self) -> list[str]:
        texts: list[str] = []
        for row in self._rows:
            texts.extend([row.name.text(), row.value.text(), row.detail.text()])
        return [text for text in texts if text]

    def paintEvent(self, event) -> None:  # noqa: N802
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        rect = QRectF(0.5, 0.5, self.width() - 1, self.height() - 1)
        painter.setBrush(QColor(28, 32, 38, 232))
        painter.setPen(QPen(QColor(255, 255, 255, 34), 1))
        painter.drawRoundedRect(rect, 10, 10)

    def _build(self) -> None:
        old = self.layout()
        if old:
            QWidget().setLayout(old)
        self._rows = []

        root = QVBoxLayout(self)
        root.setContentsMargins(9, 3, 9, 3)
        root.setSpacing(1)
        if self._mode is DisplayMode.COMPACT:
            self.setFixedSize(344, 20)
            root.addLayout(self._row(self._label("five_hour"), compact=True))
        else:
            self.setFixedSize(352, 44)
            root.addLayout(self._row(self._label("five_hour"), compact=False))
            root.addLayout(self._row(self._label("weekly"), compact=False))
        self.refresh_countdown()

    def _label(self, allowance: str) -> str:
        if allowance == "five_hour":
            return "5h" if self._language == "en" else "5小时"
        return "Weekly" if self._language == "en" else "每周"

    def _row(self, label: str, compact: bool) -> QHBoxLayout:
        row = QHBoxLayout()
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(6)

        icon = QLabel("◷" if compact or label in {"5小时", "5h"} else "□")
        icon.setFixedWidth(13)
        icon.setAlignment(Qt.AlignCenter)
        icon.setStyleSheet("QLabel{color:rgba(245,245,247,210);font-family:'Segoe UI Symbol';font-size:12px}")

        name = QLabel(label)
        name.setFixedWidth(43 if self._language == "zh_CN" else 48)
        name.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)
        name.setStyleSheet("QLabel{color:rgba(245,245,247,225);font-family:'Segoe UI';font-size:11px;font-weight:600}")

        bar = QProgressBar()
        bar.setTextVisible(False)
        bar.setRange(0, 100)
        bar.setFixedSize(64, 4)
        bar.setStyleSheet("QProgressBar{border:0;background:rgba(92,99,110,150);border-radius:2px} QProgressBar::chunk{border-radius:2px}")

        value = QLabel("--%")
        value.setFixedWidth(32)
        value.setAlignment(Qt.AlignVCenter | Qt.AlignRight)
        value.setStyleSheet("QLabel{color:#34C759;font-family:'Segoe UI';font-size:11px;font-weight:600}")

        dot = QLabel("·")
        dot.setFixedWidth(5)
        dot.setAlignment(Qt.AlignCenter)
        dot.setStyleSheet("QLabel{color:rgba(245,245,247,120);font-family:'Segoe UI';font-size:11px}")

        detail = QLabel("--")
        detail.setMinimumWidth(128)
        detail.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)
        detail.setStyleSheet("QLabel{color:rgba(245,245,247,178);font-family:'Segoe UI';font-size:11px}")

        chevron = QLabel("⌄")
        chevron.setFixedWidth(10)
        chevron.setAlignment(Qt.AlignCenter)
        chevron.setStyleSheet("QLabel{color:rgba(245,245,247,210);font-family:'Segoe UI Symbol';font-size:12px;font-weight:600}")

        row.addWidget(icon)
        row.addWidget(name)
        row.addWidget(bar)
        row.addWidget(value)
        row.addWidget(dot)
        row.addWidget(detail, 1)
        row.addWidget(chevron)
        self._rows.append(_HudRow(name, bar, value, detail))
        return row

    def set_mode(self, mode: DisplayMode) -> None:
        if mode is not self._mode:
            self._mode = mode
            self._build()

    def render(self, snapshot: UsageSnapshot, rates: tuple[int | None, int | None] = (None, None)) -> None:
        self._snapshot = snapshot
        self.refresh_countdown()

    def refresh_countdown(self) -> None:
        if self._snapshot is None:
            return
        allowances = [self._snapshot.five_hour] if self._mode is DisplayMode.COMPACT else [self._snapshot.five_hour, self._snapshot.weekly]
        for row, allowance in zip(self._rows, allowances, strict=True):
            color = usage_color(allowance.remaining_percent)
            row.bar.setValue(allowance.remaining_percent)
            row.bar.setStyleSheet(
                "QProgressBar{border:0;background:rgba(92,99,110,150);border-radius:2px}"
                f" QProgressBar::chunk{{background:{color};border-radius:2px}}"
            )
            row.value.setText(f"{allowance.remaining_percent}%")
            row.value.setStyleSheet(f"QLabel{{color:{color};font-family:'Segoe UI';font-size:11px;font-weight:600}}")
            row.detail.setText(format_reset_countdown(allowance.reset_at, allowance.raw_reset_text, datetime.now(), self._language))

    def align_to_codex(self, rect) -> None:
        # UI Automation rectangles are physical pixels, whereas Qt coordinates
        # may be device-independent pixels. Position this native tool window in
        # the same physical coordinate space to avoid high-DPI drift.
        import win32con
        import win32gui

        left, _top, right, _bottom = win32gui.GetWindowRect(int(self.winId()))
        win32gui.SetWindowPos(
            int(self.winId()),
            win32con.HWND_TOPMOST,
            rect.right - (right - left) - 90,
            rect.top + 4,
            0,
            0,
            win32con.SWP_NOSIZE | win32con.SWP_NOACTIVATE,
        )
