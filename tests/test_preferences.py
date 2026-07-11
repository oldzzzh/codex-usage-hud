from codex_usage_hud.preferences import DisplayMode, PreferenceStore


def test_mode_defaults_to_compact_and_survives_a_new_store(tmp_path) -> None:
    path = tmp_path / "preferences.json"
    first = PreferenceStore(path)
    assert first.load_mode() is DisplayMode.COMPACT
    first.save_mode(DisplayMode.STANDARD)
    assert PreferenceStore(path).load_mode() is DisplayMode.STANDARD
