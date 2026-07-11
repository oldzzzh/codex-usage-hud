"""Codex titlebar-aligned compact and standard usage overlay."""

from dataclasses import dataclass
from datetime import datetime
from typing import Callable

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QHBoxLayout, QLabel, QProgressBar, QVBoxLayout, QWidget

from .geometry import toolbar_position
from .preferences import DisplayMode, ThemeMode
from .presentation import format_reset_countdown, usage_color
from .sync import UsageSnapshot


@dataclass(frozen=True)
class _HudRow:
    name: QLabel
    bar: QProgressBar
    value: QLabel
    detail: QLabel


class HudWindow(QWidget):
    def __init__(
        self,
        language: str,
        mode: DisplayMode = DisplayMode.COMPACT,
        theme: ThemeMode = ThemeMode.LIGHT,
        on_sync_requested: Callable[[], None] | None = None,
    ) -> None:
        super().__init__(None, Qt.Tool | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.setWindowTitle("CodexUsageHUD")
        self._language = language
        self._mode = mode
        self._theme = theme
        self._on_sync_requested = on_sync_requested
        self._snapshot: UsageSnapshot | None = None
        self._rows: list[_HudRow] = []
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setCursor(Qt.PointingHandCursor)
        self._build()

    @property
    def row_count(self) -> int:
        return len(self._rows)

    @property
    def theme_mode(self) -> ThemeMode:
        return self._theme

    def theme_tokens(self) -> dict[str, tuple[int, int, int, int]]:
        if self._theme is ThemeMode.DARK:
            return {
                "background": (28, 32, 38, 255),
                "border": (255, 255, 255, 34),
                "icon": (245, 245, 247, 210),
                "label": (245, 245, 247, 225),
                "muted": (245, 245, 247, 178),
                "dot": (245, 245, 247, 120),
                "rail": (92, 99, 110, 150),
            }
        return {
            "background": (245, 245, 247, 252),
            "border": (0, 0, 0, 28),
            "icon": (45, 50, 58, 185),
            "label": (38, 42, 48, 218),
            "muted": (75, 82, 92, 178),
            "dot": (75, 82, 92, 115),
            "rail": (198, 204, 212, 190),
        }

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
        tokens = self.theme_tokens()
        painter.setBrush(QColor(*tokens["background"]))
        painter.setPen(QPen(QColor(*tokens["border"]), 1))
        painter.drawRoundedRect(rect, 10, 10)

    def mouseReleaseEvent(self, event) -> None:  # noqa: N802
        if event.button() == Qt.LeftButton and self._on_sync_requested:
            self._on_sync_requested()
        super().mouseReleaseEvent(event)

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
        icon.setStyleSheet(self._label_style("icon", "Segoe UI Symbol"))

        name = QLabel(label)
        name.setFixedWidth(43 if self._language == "zh_CN" else 48)
        name.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)
        name.setStyleSheet(self._label_style("label", weight=600))

        bar = QProgressBar()
        bar.setTextVisible(False)
        bar.setRange(0, 100)
        bar.setFixedSize(64, 4)
        bar.setStyleSheet(self._bar_style())

        value = QLabel("--%")
        value.setFixedWidth(32)
        value.setAlignment(Qt.AlignVCenter | Qt.AlignRight)
        value.setStyleSheet("QLabel{color:#34C759;font-family:'Segoe UI';font-size:11px;font-weight:600}")

        dot = QLabel("·")
        dot.setFixedWidth(5)
        dot.setAlignment(Qt.AlignCenter)
        dot.setStyleSheet(self._label_style("dot"))

        detail = QLabel("--")
        detail.setMinimumWidth(128)
        detail.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)
        detail.setStyleSheet(self._label_style("muted"))

        chevron = QLabel("v")
        chevron.setFixedWidth(10)
        chevron.setAlignment(Qt.AlignCenter)
        chevron.setStyleSheet(self._label_style("icon", weight=600))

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

    def set_theme(self, theme: ThemeMode) -> None:
        if theme is not self._theme:
            self._theme = theme
            self._build()
            self.update()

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
            row.bar.setStyleSheet(self._bar_style(color))
            row.value.setText(f"{allowance.remaining_percent}%")
            row.value.setStyleSheet(f"QLabel{{color:{color};font-family:'Segoe UI';font-size:11px;font-weight:600}}")
            row.detail.setText(format_reset_countdown(allowance.reset_at, allowance.raw_reset_text, datetime.now(), self._language))

    def _label_style(self, token: str, family: str = "Segoe UI", weight: int | None = None) -> str:
        r, g, b, a = self.theme_tokens()[token]
        weight_rule = f";font-weight:{weight}" if weight else ""
        return f"QLabel{{color:rgba({r},{g},{b},{a});font-family:'{family}';font-size:11px{weight_rule}}}"

    def _bar_style(self, fill: str | None = None) -> str:
        r, g, b, a = self.theme_tokens()["rail"]
        chunk = f"background:{fill};" if fill else ""
        return f"QProgressBar{{border:0;background:rgba({r},{g},{b},{a});border-radius:2px}} QProgressBar::chunk{{{chunk}border-radius:2px}}"

    def align_to_codex(self, rect) -> None:
        # UI Automation rectangles are physical pixels, whereas Qt coordinates
        # may be device-independent pixels. Position this native tool window in
        # the same physical coordinate space to avoid high-DPI drift.
        import win32con
        import win32gui

        left, _top, right, _bottom = win32gui.GetWindowRect(int(self.winId()))
        x, y = toolbar_position(rect.right, rect.top, right - left)
        win32gui.SetWindowPos(
            int(self.winId()),
            win32con.HWND_TOPMOST,
            x,
            y,
            0,
            0,
            win32con.SWP_NOSIZE | win32con.SWP_NOACTIVATE,
        )
