"""Extract real allowance data from Codex's usage dialog."""

from dataclasses import dataclass
from datetime import datetime

from .domain import AllowanceSnapshot
from .parsing import parse_percent, parse_reset_text


@dataclass(frozen=True)
class UsageSnapshot:
    five_hour: AllowanceSnapshot
    weekly: AllowanceSnapshot


def _section(lines: list[str], start: str, end: str | None) -> list[str]:
    begin = next((index for index, line in enumerate(lines) if start in line), None)
    if begin is None:
        return []
    finish = next((index for index in range(begin + 1, len(lines)) if end and end in lines[index]), len(lines))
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
