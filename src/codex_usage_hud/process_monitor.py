"""Local process detection only; no process is started or terminated here."""

from collections.abc import Iterable

import psutil


def codex_is_running(process_names: Iterable[str] | None = None) -> bool:
    names = process_names if process_names is not None else (process.info.get("name") or "" for process in psutil.process_iter(["name"]))
    return any(name.casefold() in {"codex.exe", "chatgpt.exe"} for name in names)
