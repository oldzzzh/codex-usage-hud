"""Read-only Windows UI Automation probe for Codex allowance text."""

from dataclasses import dataclass
from typing import Sequence

from .domain import ReaderState


@dataclass(frozen=True)
class ProbeResult:
    state: ReaderState
    five_hour_text: str | None
    weekly_text: str | None
    reason: str | None


def classify_accessible_text(texts: Sequence[str]) -> ProbeResult:
    joined = "\n".join(text for text in texts if text)
    lowered = joined.casefold()
    has_five_hour = "5 小时" in joined or "5-hour" in lowered
    has_weekly = "每周" in joined or "weekly" in lowered
    if has_five_hour and has_weekly:
        return ProbeResult(ReaderState.COMPATIBLE, joined, joined, None)
    return ProbeResult(ReaderState.INCOMPATIBLE, None, None, "allowance text not exposed through UI Automation")


def probe_visible_usage_surface() -> ProbeResult:
    """Inspect existing Codex UIA text without changing focus or user input."""
    try:
        from pywinauto import Desktop

        texts: list[str] = []
        for window in Desktop(backend="uia").windows(title_re=".*Codex.*"):
            for control in window.descendants():
                try:
                    value = control.window_text().strip()
                except Exception:
                    continue
                if value:
                    texts.append(value)
        return classify_accessible_text(texts)
    except Exception as error:
        return ProbeResult(ReaderState.UNAVAILABLE, None, None, str(error))
