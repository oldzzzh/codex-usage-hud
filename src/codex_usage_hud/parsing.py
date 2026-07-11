"""Pure parsers for usage values exposed by the Codex interface."""

import re
from datetime import datetime, timedelta


PERCENT_RE = re.compile(r"(?<!\d)(100|[1-9]?\d)%(?!\d)")
SAME_DAY_RESET_RE = re.compile(r"(?:将于|at)\s*(\d{1,2}):(\d{2})", re.IGNORECASE)
MONTH_DAY_RESET_RE = re.compile(r"(?:将于|at)\s*(\d{1,2})月(\d{1,2})日", re.IGNORECASE)


def parse_percent(text: str) -> int | None:
    """Return one valid percentage from text, or ``None`` when absent."""
    match = PERCENT_RE.search(text)
    return int(match.group(1)) if match else None


def parse_reset_text(text: str, now: datetime) -> datetime | None:
    """Parse a same-day reset time without inventing an ambiguous date."""
    month_day = MONTH_DAY_RESET_RE.search(text)
    if month_day:
        month, day = (int(value) for value in month_day.groups())
        try:
            candidate = now.replace(month=month, day=day, hour=0, minute=0, second=0, microsecond=0)
        except ValueError:
            return None
        return candidate if candidate >= now else candidate.replace(year=candidate.year + 1)
    match = SAME_DAY_RESET_RE.search(text)
    if match is None: return None

    hour, minute = (int(value) for value in match.groups())
    if hour > 23 or minute > 59:
        return None

    candidate = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    return candidate if candidate >= now else candidate + timedelta(days=1)
