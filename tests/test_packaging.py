from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ICON = ROOT / "assets" / "icon" / "pocket-codex.ico"


def test_icon_assets_exist_for_windows_packaging() -> None:
    assert ICON.exists()
    for size in (16, 32, 48, 64, 128, 256, 512, 1024):
        assert (ROOT / "assets" / "icon" / f"pocket-codex-{size}.png").exists()


def test_build_script_passes_icon_to_pyinstaller() -> None:
    script = (ROOT / "scripts" / "build_release.ps1").read_text(encoding="utf-8")

    assert "--icon" in script
    assert "assets\\icon\\pocket-codex.ico" in script


def test_inno_setup_uses_packaged_icon() -> None:
    installer = (ROOT / "installer" / "CodexUsageHUD.iss").read_text(encoding="utf-8")

    assert "SetupIconFile=..\\assets\\icon\\pocket-codex.ico" in installer
