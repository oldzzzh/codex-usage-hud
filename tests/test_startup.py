from codex_usage_hud import startup


def test_startup_launcher_uses_current_python(monkeypatch, tmp_path) -> None:
    monkeypatch.setenv("APPDATA", str(tmp_path))
    launcher = startup.ensure_current_user_startup()

    assert launcher.name == "CodexUsageHUD.cmd"
    assert "codex_usage_hud.app" in launcher.read_text(encoding="utf-8")
