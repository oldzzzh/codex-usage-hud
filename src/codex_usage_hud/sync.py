"""Extract real allowance data from Codex's usage dialog."""

from dataclasses import dataclass
from datetime import datetime
from time import sleep

from .domain import AllowanceSnapshot
from .parsing import parse_percent, parse_reset_text


@dataclass(frozen=True)
class UsageSnapshot:
    five_hour: AllowanceSnapshot
    weekly: AllowanceSnapshot


def _section(lines: list[str], start: str, end: str | None) -> list[str]:
    compact_start = start.replace(" ", "")
    starts = [index for index, line in enumerate(lines) if compact_start in line.replace(" ", "")]
    if not starts:
        return []
    # The progress bar exposes a second accessibility name containing the
    # heading.  The first heading delimits the actual allowance section; the
    # later progress-bar name must not discard the reset text above it.
    begin = starts[0]
    compact_end = end.replace(" ", "") if end else None
    finish = next((index for index in range(begin + 1, len(lines)) if compact_end and compact_end in lines[index].replace(" ", "")), len(lines))
    return lines[begin:finish]


def _allowance(name: str, lines: list[str], now: datetime) -> AllowanceSnapshot | None:
    percent = next((parse_percent(line) for line in lines if parse_percent(line) is not None), None)
    if percent is None:
        return None
    # The dialog also has an action called "Reset allowance available once".
    # Only a line that the reset parser recognises represents the next reset.
    reset_text = next((line for line in lines if parse_reset_text(line, now) is not None), None)
    if reset_text is None:
        return None
    return AllowanceSnapshot(name, percent, now, parse_reset_text(reset_text, now), reset_text)


def extract_usage_snapshot(texts: list[str], now: datetime) -> UsageSnapshot | None:
    five_hour = _allowance("five_hour", _section(texts, "5 小时", "每周"), now)
    weekly = _allowance("weekly", _section(texts, "每周", None), now)
    return UsageSnapshot(five_hour, weekly) if five_hour and weekly else None


def background_sync_from_codex() -> UsageSnapshot | None:
    """Read already exposed Codex UI Automation text without user interaction."""
    try:
        from pywinauto import Desktop

        texts: list[str] = []
        for window in Desktop(backend="uia").windows():
            try:
                title = window.window_text()
            except Exception:
                continue
            if title not in {"ChatGPT", "Codex"}:
                continue
            for control in window.descendants():
                try:
                    value = control.window_text().strip()
                except Exception:
                    continue
                if value:
                    texts.append(value)
        return extract_usage_snapshot(texts, datetime.now())
    except Exception:
        return None


def sync_from_codex() -> UsageSnapshot | None:
    """Open Codex's usage dialog, read it, then close the dialog with Escape.

    The offsets are relative to the actual Codex window: account avatar is at
    the bottom-left; the first popup item is Usage.  No screenshot is written.
    """
    from ctypes import windll
    from pywinauto import Desktop

    foreground = windll.user32.GetForegroundWindow()
    window = next((item for item in Desktop(backend="uia").windows() if item.window_text() in {"ChatGPT", "Codex"}), None)
    if window is None:
        return None
    try:
        window.set_focus()
        sleep(0.2)

        def find_text(candidates: set[str]):
            for _ in range(10):
                for control in window.descendants():
                    try:
                        if control.window_text().strip() in candidates:
                            return control
                    except Exception:
                        continue
                sleep(0.15)
            return None

        profile = find_text({"打开个人资料菜单", "Open profile menu"})
        if profile is None:
            return None
        profile.click_input()
        usage = find_text({"使用情况", "Usage"})
        if usage is None:
            window.type_keys("{ESC}")
            return None
        usage.click_input()
        dialog = None
        for _ in range(10):
            sleep(0.2)
            dialog = next((control for control in window.descendants() if control.element_info.control_type == "Window" and control.window_text() == "使用量"), None)
            if dialog:
                break
        if dialog is None:
            window.type_keys("{ESC}")
            return None
        sleep(0.5)
        texts: list[str] = []
        for control in dialog.descendants():
            try:
                value = control.window_text().strip()
            except Exception:
                continue
            if value:
                texts.append(value)
        snapshot = extract_usage_snapshot(texts, datetime.now())
        close = next((control for control in dialog.descendants() if control.element_info.control_type == "Button" and control.window_text() == "关闭"), None)
        if close:
            close.click_input()
        else:
            window.type_keys("{ESC}")
        return snapshot
    finally:
        if foreground:
            windll.user32.SetForegroundWindow(foreground)
