"""Locale-aware text that turns real usage values into compact HUD copy."""

from datetime import datetime


def usage_color(percent: int) -> str:
    """Return the fixed Apple-system colour for a remaining allowance."""
    if percent > 50:
        return "#34C759"
    if percent > 20:
        return "#FFCC00"
    if percent >= 10:
        return "#FF9500"
    return "#FF3B30"


def format_reset_countdown(reset_at: datetime | None, fallback: str | None, now: datetime, language: str) -> str:
    if reset_at is None:
        return fallback or ("重置时间未识别" if language == "zh_CN" else "Reset time unavailable")
    seconds = max(0, int((reset_at - now).total_seconds()))
    days, remainder = divmod(seconds, 24 * 60 * 60)
    hours, remainder = divmod(remainder, 60 * 60)
    minutes = remainder // 60
    if language == "zh_CN":
        prefix = (f"{days}天" if days else "") + (f"{hours}小时" if hours or days else "") + f"{minutes}分"
        return f"{prefix}后重置"
    parts = ([f"{days}d"] if days else []) + ([f"{hours}h"] if hours or days else []) + ([f"{minutes}m"] if not days else [])
    return " ".join(parts) + " until reset"


def format_rate(rate: int | None, language: str) -> str:
    if rate is None:
        return "正在建立用量记录" if language == "zh_CN" else "Building usage history"
    return f"近30分钟 -{rate}%" if language == "zh_CN" else f"Last 30 min -{rate}%"
