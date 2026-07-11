"""Minimal system-language selection for the compact HUD."""

from PySide6.QtCore import QLocale


def language_for_locale(locale_name: str) -> str:
    return "zh_CN" if locale_name.casefold().startswith("zh") else "en"


def system_language() -> str:
    return language_for_locale(QLocale.system().name())
