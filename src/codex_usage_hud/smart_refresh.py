"""Conservative opportunity-sync policy that avoids interrupting typing."""

from ctypes import Structure, byref, c_uint, sizeof, windll
from datetime import datetime, timedelta


STALE_AFTER = timedelta(minutes=30)
IDLE_REQUIRED_SECONDS = 20


def should_run_opportunity_sync(
    last_success_at: datetime | None,
    now: datetime,
    idle_seconds: int,
    codex_is_foreground: bool,
) -> bool:
    if codex_is_foreground:
        return False
    if idle_seconds < IDLE_REQUIRED_SECONDS:
        return False
    if last_success_at is None:
        return True
    return now - last_success_at >= STALE_AFTER


def user_idle_seconds() -> int:
    class LASTINPUTINFO(Structure):
        _fields_ = [("cbSize", c_uint), ("dwTime", c_uint)]

    last_input = LASTINPUTINFO()
    last_input.cbSize = sizeof(LASTINPUTINFO)
    if not windll.user32.GetLastInputInfo(byref(last_input)):
        return 0
    elapsed_ms = windll.kernel32.GetTickCount() - last_input.dwTime
    return max(0, int(elapsed_ms / 1000))


def codex_is_foreground() -> bool:
    try:
        import win32gui

        title = win32gui.GetWindowText(win32gui.GetForegroundWindow())
        return title in {"ChatGPT", "Codex"} or "Codex" in title
    except Exception:
        return True
