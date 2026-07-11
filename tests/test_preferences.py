from codex_usage_hud.preferences import DisplayMode, PreferenceStore, ThemeMode


def test_mode_defaults_to_compact_and_survives_a_new_store(tmp_path) -> None:
    path = tmp_path / "preferences.json"
    first = PreferenceStore(path)
    assert first.load_mode() is DisplayMode.COMPACT
    first.save_mode(DisplayMode.STANDARD)
    assert PreferenceStore(path).load_mode() is DisplayMode.STANDARD


def test_theme_defaults_to_light_and_survives_a_new_store(tmp_path) -> None:
    path = tmp_path / "preferences.json"
    first = PreferenceStore(path)
    assert first.load_theme() is ThemeMode.LIGHT
    first.save_theme(ThemeMode.DARK)
    assert PreferenceStore(path).load_theme() is ThemeMode.DARK


def test_saving_mode_preserves_theme_and_saving_theme_preserves_mode(tmp_path) -> None:
    path = tmp_path / "preferences.json"
    store = PreferenceStore(path)

    store.save_theme(ThemeMode.SYSTEM)
    store.save_mode(DisplayMode.STANDARD)
    reloaded = PreferenceStore(path)
    assert reloaded.load_mode() is DisplayMode.STANDARD
    assert reloaded.load_theme() is ThemeMode.SYSTEM


def test_preferences_tolerate_utf8_bom_from_windows_tools(tmp_path) -> None:
    path = tmp_path / "preferences.json"
    path.write_text('\ufeff{"mode":"standard","theme":"light"}\n', encoding="utf-8")

    store = PreferenceStore(path)

    assert store.load_mode() is DisplayMode.STANDARD
    assert store.load_theme() is ThemeMode.LIGHT
