import inspect

from codex_usage_hud import app
from codex_usage_hud import sync


def test_automatic_snapshot_uses_background_reader(monkeypatch) -> None:
    calls: list[str] = []

    def background():
        calls.append("background")
        return None

    def disruptive():
        calls.append("disruptive")
        raise AssertionError("automatic refresh must not open Codex Usage")

    monkeypatch.setattr(app, "background_sync_from_codex", background)
    monkeypatch.setattr(app, "sync_from_codex", disruptive)

    assert app.read_automatic_snapshot() is None
    assert calls == ["background"]


def test_manual_snapshot_uses_explicit_disruptive_reader(monkeypatch) -> None:
    calls: list[str] = []

    def disruptive():
        calls.append("manual")
        return None

    monkeypatch.setattr(app, "sync_from_codex", disruptive)

    assert app.read_manual_snapshot() is None
    assert calls == ["manual"]


def test_opportunity_snapshot_uses_manual_reader_only_when_policy_allows(monkeypatch) -> None:
    calls: list[str] = []

    def disruptive():
        calls.append("manual")
        return None

    monkeypatch.setattr(app, "read_manual_snapshot", disruptive)
    monkeypatch.setattr(app, "should_run_opportunity_sync", lambda last, now, idle_seconds, codex_is_foreground: False)

    assert app.read_opportunity_snapshot(None, 99, False) is None
    assert calls == []

    monkeypatch.setattr(app, "should_run_opportunity_sync", lambda last, now, idle_seconds, codex_is_foreground: True)

    assert app.read_opportunity_snapshot(None, 99, False) is None
    assert calls == ["manual"]


def test_background_reader_contains_no_focus_or_click_actions() -> None:
    source = inspect.getsource(sync.background_sync_from_codex)

    assert "set_focus" not in source
    assert "click_input" not in source
    assert "type_keys" not in source
    assert "SetForegroundWindow" not in source
