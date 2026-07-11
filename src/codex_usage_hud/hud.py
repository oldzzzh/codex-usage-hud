"""Compact, edge-aware two-rail HUD."""

from datetime import datetime

from PySide6.QtCore import QPoint, Qt
from PySide6.QtWidgets import QApplication, QHBoxLayout, QLabel, QProgressBar, QVBoxLayout, QWidget

from .geometry import snap_side
from .presentation import format_rate, format_reset_countdown
from .sync import UsageSnapshot


class HudWindow(QWidget):
    _full_width = 420
    _height = 104

    def __init__(self, language: str) -> None:
        super().__init__(None, Qt.Tool | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self._language = language
        self._drag_offset: QPoint | None = None
        self._edge_side: str | None = None
        self._snapshot: UsageSnapshot | None = None
        self._rates: tuple[int | None, int | None] = (None, None)
        self.setFixedSize(self._full_width, self._height)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setStyleSheet(
            "HudWindow{background:rgba(255,255,255,242);border:1px solid #e5e5e7;border-radius:16px}"
            "QLabel{color:#1d1d1f;font-family:'Segoe UI';font-size:12px}"
            "QProgressBar{border:0;background:#e9eaec;border-radius:3px;height:6px}"
            "QProgressBar::chunk{border-radius:3px}"
        )
        self._content = QWidget(self)
        root = QVBoxLayout(self._content)
        root.setContentsMargins(14, 10, 14, 10)
        root.setSpacing(8)
        five_label = "5小时" if language == "zh_CN" else "5-hour"
        weekly_label = "每周" if language == "zh_CN" else "Weekly"
        self._rows = [self._row(root, five_label, "#2563eb"), self._row(root, weekly_label, "#0f9d8a")]
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.addWidget(self._content)

    def _row(self, root: QVBoxLayout, label: str, color: str) -> tuple[QProgressBar, QLabel, QLabel]:
        row = QHBoxLayout()
        row.setSpacing(9)
        name = QLabel(label)
        name.setFixedWidth(42)
        bar = QProgressBar()
        bar.setTextVisible(False)
        bar.setStyleSheet(f"QProgressBar::chunk{{background:{color}}}")
        value = QLabel("--%")
        value.setFixedWidth(34)
        detail = QLabel("")
        detail.setStyleSheet("QLabel{color:#6e6e73;font-size:11px}")
        bar.setRange(0, 100)
        bar.setFixedWidth(128)
        row.addWidget(name)
        row.addWidget(bar)
        row.addWidget(value)
        row.addWidget(detail, 1)
        root.addLayout(row)
        return bar, value, detail

    def render(self, snapshot: UsageSnapshot, rates: tuple[int | None, int | None] = (None, None)) -> None:
        self._snapshot = snapshot
        self._rates = rates
        self.refresh_countdown()

    def refresh_countdown(self) -> None:
        if self._snapshot is None:
            return
        now = datetime.now()
        for (bar, value, detail), allowance, rate in zip(self._rows, [self._snapshot.five_hour, self._snapshot.weekly], self._rates, strict=True):
            bar.setValue(allowance.remaining_percent)
            value.setText(f"{allowance.remaining_percent}%")
            reset = format_reset_countdown(allowance.reset_at, allowance.raw_reset_text, now, self._language)
            detail.setText(f"{reset} \u00b7 {format_rate(rate, self._language)}")

    def _work_area(self):
        screen = QApplication.screenAt(self.frameGeometry().center()) or QApplication.primaryScreen()
        return screen.availableGeometry()

    def _collapse(self, side: str) -> None:
        self._edge_side = side
        area = self._work_area()
        y = min(max(self.y(), area.y()), area.bottom() - self._height + 1)
        self._content.hide()
        self.setFixedSize(6, self._height)
        self.move(area.x() if side == "left" else area.right() - self.width() + 1, y)

    def _expand(self) -> None:
        if self._edge_side is None:
            return
        side = self._edge_side
        area = self._work_area()
        self.setFixedSize(self._full_width, self._height)
        self._content.show()
        self.move(area.x() if side == "left" else area.right() - self.width() + 1, self.y())

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self._expand()
            self._drag_offset = event.globalPosition().toPoint() - self.frameGeometry().topLeft()

    def mouseMoveEvent(self, event):
        if self._drag_offset:
            self.move(event.globalPosition().toPoint() - self._drag_offset)

    def mouseReleaseEvent(self, event):
        if event.button() != Qt.LeftButton:
            return
        area = self._work_area()
        side = snap_side(self.x() - area.x(), self.width(), area.width())
        self._drag_offset = None
        if side:
            self._collapse(side)
        else:
            self._edge_side = None

    def enterEvent(self, event):
        self._expand()
        super().enterEvent(event)

    def leaveEvent(self, event):
        if self._edge_side:
            self._collapse(self._edge_side)
        super().leaveEvent(event)
