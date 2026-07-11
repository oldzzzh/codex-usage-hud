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
    begin = starts[-1]
    compact_end = end.replace(" ", "") if end else None
    finish = next((index for index in range(begin + 1, len(lines)) if compact_end and compact_end in lines[index].replace(" ", "")), len(lines))
    return lines[begin:finish]


def _allowance(name: str, lines: list[str], now: datetime) -> AllowanceSnapshot | None:
    percent = next((parse_percent(line) for line in lines if parse_percent(line) is not None), None)
    if percent is None:
        return None
    reset_text = next((line for line in lines if "重置" in line or "reset" in line.casefold()), None)
    return AllowanceSnapshot(name, percent, now, parse_reset_text(reset_text or "", now), reset_text)


def extract_usage_snapshot(texts: list[str], now: datetime) -> UsageSnapshot | None:
    five_hour = _allowance("five_hour", _section(texts, "5 小时", "每周"), now)
    weekly = _allowance("weekly", _section(texts, "每周", None), now)
    return UsageSnapshot(five_hour, weekly) if five_hour and weekly else None


def sync_from_codex() -> UsageSnapshot | None:
    """Open Codex's usage dialog, read it, then close the dialog with Escape.

    The offsets are relative to the actual Codex window: account avatar is at
    the bottom-left; the first popup item is Usage.  No screenshot is written.
    """
    from pywinauto import Desktop, mouse

    window = next((item for item in Desktop(backend="uia").windows() if item.window_text() in {"ChatGPT", "Codex"}), None)
    if window is None:
        return None
    rect = window.rectangle()
    mouse.click(coords=(rect.left + 64, rect.bottom - 65))
    mouse.click(coords=(rect.left + 144, rect.bottom - 310))
    sleep(0.5)
    texts: list[str] = []
    for control in window.descendants():
        try:
            value = control.window_text().strip()
        except Exception:
            continue
        if value:
            texts.append(value)
    snapshot = extract_usage_snapshot(texts, datetime.now())
    window.type_keys("{ESC}")
    return snapshot
