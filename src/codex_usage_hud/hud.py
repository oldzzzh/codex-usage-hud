"""Compact Apple-inspired two-rail usage HUD."""

from PySide6.QtCore import QPoint, Qt, QTimer
from PySide6.QtWidgets import QApplication, QFrame, QHBoxLayout, QLabel, QProgressBar, QVBoxLayout, QWidget

from .geometry import snap_side
from .sync import UsageSnapshot


class HudWindow(QWidget):
    def __init__(self) -> None:
        super().__init__(None, Qt.Tool | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.setFixedSize(420, 104)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self._drag_offset: QPoint | None = None
        self._collapsed_side: str | None = None
        self._full_width = 420
        root = QVBoxLayout(self)
        root.setContentsMargins(14, 10, 14, 10)
        self.setStyleSheet("HudWindow{background:rgba(255,255,255,238);border:1px solid #e6e6e6;border-radius:16px} QLabel{color:#202124;font-family:'Segoe UI';font-size:12px} QProgressBar{border:0;background:#e9eaec;border-radius:3px;height:6px} QProgressBar::chunk{border-radius:3px}")
        self._rows = [self._row(root, "5小时", "#2563eb"), self._row(root, "每周", "#0f9d8a")]

    def _row(self, root: QVBoxLayout, label: str, color: str):
        row = QHBoxLayout(); name = QLabel(label); bar = QProgressBar(); bar.setTextVisible(False); bar.setStyleSheet(f"QProgressBar::chunk{{background:{color}}}"); value = QLabel("--%"); detail = QLabel("未同步")
        bar.setRange(0, 100); bar.setFixedWidth(170); value.setFixedWidth(88)
        row.addWidget(name); row.addWidget(bar); row.addWidget(value); row.addWidget(detail); root.addLayout(row)
        return bar, value, detail

    def render(self, snapshot: UsageSnapshot) -> None:
        for (bar, value, detail), allowance in zip(self._rows, [snapshot.five_hour, snapshot.weekly], strict=True):
            bar.setValue(allowance.remaining_percent); value.setText(f"{allowance.remaining_percent}%")
            detail.setText(allowance.raw_reset_text or "重置时间未识别")

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton: self._drag_offset = event.globalPosition().toPoint() - self.frameGeometry().topLeft()

    def mouseMoveEvent(self, event):
        if self._drag_offset: self.move(event.globalPosition().toPoint() - self._drag_offset)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            screen = QApplication.screenAt(self.frameGeometry().center()) or QApplication.primaryScreen()
            area = screen.availableGeometry(); side = snap_side(self.x() - area.x(), self.width(), area.width())
            if side:
                self._collapsed_side = side
                self.setFixedWidth(6)
                self.move(area.x() if side == "left" else area.right() - self.width() + 1, self.y())
            self._drag_offset = None

    def enterEvent(self, event):
        if self._collapsed_side:
            side = self._collapsed_side; self.setFixedWidth(self._full_width)
            screen = QApplication.screenAt(self.frameGeometry().center()) or QApplication.primaryScreen(); area = screen.availableGeometry()
            self.move(area.x() if side == "left" else area.right() - self.width() + 1, self.y()); self._collapsed_side = None
        super().enterEvent(event)
