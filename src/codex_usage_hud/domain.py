"""Domain values shared by readers, history, and the HUD."""

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum


class ReaderState(StrEnum):
    COMPATIBLE = "compatible"
    INCOMPATIBLE = "incompatible"
    UNAVAILABLE = "unavailable"


@dataclass(frozen=True)
class AllowanceSnapshot:
    allowance: str
    remaining_percent: int
    observed_at: datetime
    reset_at: datetime | None
    raw_reset_text: str | None

