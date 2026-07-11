from codex_usage_hud.process_monitor import codex_is_running


def test_recognizes_the_windows_codex_package_host_process() -> None:
    assert codex_is_running(["ApplicationFrameHost.exe", "ChatGPT.exe"])


def test_does_not_match_unrelated_editor_processes() -> None:
    assert not codex_is_running(["python.exe", "Code.exe"])
