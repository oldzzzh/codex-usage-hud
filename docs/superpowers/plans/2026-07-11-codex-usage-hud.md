# Codex Usage HUD Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the open-source Windows 10/11 desktop utility `Codex Usage HUD` (Chinese name: “口袋 Codex”) that shows real Codex 5-hour and weekly allowance data only when it can read that data without disrupting Codex.

**Architecture:** Keep deterministic data parsing, snapshot history, usage-rate calculation, and edge geometry in pure Python modules covered by pytest. Use a separate Windows UI Automation probe for the hard compatibility gate, and a PySide6 application shell only after the probe returns structured, valid data. Package the standalone current-user application with no embedded Codex configuration, credentials, chat data, source code, or screenshots.

**Tech Stack:** Python 3.12+, PySide6, pywinauto (UIA backend), psutil, pytest, PyInstaller, Inno Setup, GitHub Actions.

## Global Constraints

- Support Windows 10/11 only in v1; do not add macOS code paths.
- UI is always system-language Chinese or English; the two allowances are fixed at 5-hour and weekly.
- Never use manual input or manual colors. Automatically open the Codex usage surface when needed, read it, close only windows opened by this tool, and restore the prior foreground window.
- Read UI Automation text first; if unavailable, recognize only the in-memory usage-window image. If two complete sync attempts fail, hide the HUD and show a rate-limited incompatible notification.
- Install only for the current Windows user; no administrator permission, no silent self-update, and no background network telemetry.
- Use MIT licensing, retain at most 30 days of local minimum-necessary snapshots, and keep diagnostic logs local until the user manually attaches them to an Issue.

---

## Proposed File Structure

```text
codex-usage-hud/
  pyproject.toml
  README.md
  README.zh-CN.md
  LICENSE
  PRIVACY.md
  .gitignore
  src/codex_usage_hud/
    __init__.py
    domain.py                 # immutable value objects and status enum
    parsing.py                # pure percentage/reset-text parsing
    history.py                # local JSON snapshots and 30-minute rate math
    process_monitor.py        # Codex process detection only
    uia_probe.py              # read-only UIA discovery and extraction
    geometry.py               # pure edge-snap and visible-handle calculations
    i18n.py                   # Chinese/English strings from system locale
    hud.py                    # PySide6 visual shell and drag behavior
    app.py                    # orchestration, tray menu, lifecycle
  tests/
    test_parsing.py
    test_history.py
    test_geometry.py
    test_process_monitor.py
    test_uia_probe.py
    test_i18n.py
  scripts/
    probe_usage.py
    build_release.ps1
  installer/
    CodexUsageHUD.iss
  .github/workflows/release.yml
```

### Task 1: Create the isolated open-source project baseline

**Files:**
- Create: `codex-usage-hud/pyproject.toml`
- Create: `codex-usage-hud/.gitignore`
- Create: `codex-usage-hud/src/codex_usage_hud/__init__.py`
- Create: `codex-usage-hud/tests/test_import.py`

**Produces:** A dedicated Git repository with a repeatable Python test command.

- [ ] **Step 1: Write the failing import test**

```python
def test_package_exposes_version() -> None:
    from codex_usage_hud import __version__

    assert __version__ == "0.1.0"
```

- [ ] **Step 2: Run the test to verify it fails**

Run: `python -m pytest tests/test_import.py -q`

Expected: FAIL with `ModuleNotFoundError: No module named 'codex_usage_hud'`.

- [ ] **Step 3: Add minimal project metadata and package code**

```toml
[build-system]
requires = ["setuptools>=70"]
build-backend = "setuptools.build_meta"

[project]
name = "codex-usage-hud"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["psutil>=6.0", "PySide6>=6.8", "pywinauto>=0.6.9"]

[project.optional-dependencies]
dev = ["pytest>=8.0"]

[tool.pytest.ini_options]
testpaths = ["tests"]
```

```python
__version__ = "0.1.0"
```

- [ ] **Step 4: Install editable dependencies and verify green**

Run: `python -m pip install -e ".[dev]"; python -m pytest -q`

Expected: PASS with `1 passed`.

- [ ] **Step 5: Initialize only this project as a Git repository and commit**

Run: `git init; git add pyproject.toml .gitignore src tests; git commit -m "chore: initialize Codex Usage HUD"`

Expected: a new repository rooted at `codex-usage-hud` with one initial commit.

### Task 2: Implement pure allowance parsing and locale-neutral domain data

**Files:**
- Create: `src/codex_usage_hud/domain.py`
- Create: `src/codex_usage_hud/parsing.py`
- Test: `tests/test_parsing.py`

**Interfaces:**
- Produces `AllowanceSnapshot`, `ReaderState`, and `parse_percent(text: str) -> int | None`.
- Produces `parse_reset_text(text: str, now: datetime) -> datetime | None`.

- [ ] **Step 1: Write failing parsing tests**

```python
from datetime import datetime
from codex_usage_hud.parsing import parse_percent, parse_reset_text

def test_parses_chinese_remaining_percent() -> None:
    assert parse_percent("剩余 82%") == 82

def test_parses_english_remaining_percent() -> None:
    assert parse_percent("82% remaining") == 82

def test_returns_none_for_out_of_range_percent() -> None:
    assert parse_percent("剩余 182%") is None

def test_parses_same_day_chinese_reset_time() -> None:
    now = datetime(2026, 7, 11, 17, 0)
    assert parse_reset_text("将于 19:13 重置", now) == datetime(2026, 7, 11, 19, 13)
```

- [ ] **Step 2: Run the failing tests**

Run: `python -m pytest tests/test_parsing.py -q`

Expected: FAIL with import errors for `codex_usage_hud.parsing`.

- [ ] **Step 3: Implement the minimal parser and value objects**

```python
PERCENT_RE = re.compile(r"(?<!\d)(100|[1-9]?\d)%(?!\d)")

def parse_percent(text: str) -> int | None:
    match = PERCENT_RE.search(text)
    return int(match.group(1)) if match else None

def parse_reset_text(text: str, now: datetime) -> datetime | None:
    match = re.search(r"(?:将于|at)\s*(\d{1,2}):(\d{2})", text, re.I)
    if not match:
        return None
    candidate = now.replace(hour=int(match.group(1)), minute=int(match.group(2)), second=0, microsecond=0)
    return candidate if candidate >= now else candidate + timedelta(days=1)
```

- [ ] **Step 4: Verify green**

Run: `python -m pytest tests/test_parsing.py -q`

Expected: PASS.

- [ ] **Step 5: Commit**

Run: `git add src/codex_usage_hud/domain.py src/codex_usage_hud/parsing.py tests/test_parsing.py; git commit -m "feat: parse allowance values"`

### Task 3: Persist minimum data and calculate honest consumption rate

**Files:**
- Create: `src/codex_usage_hud/history.py`
- Test: `tests/test_history.py`

**Interfaces:**
- Consumes: `AllowanceSnapshot`.
- Produces: `SnapshotStore.append(snapshot)`, `SnapshotStore.prune(now)`, and `consumption_rate(points, allowance, now) -> int | None`.

- [ ] **Step 1: Write failing rate tests**

```python
def test_calculates_percentage_points_consumed_in_30_minutes() -> None:
    points = [point("five_hour", 90, "10:00"), point("five_hour", 84, "10:30")]
    assert consumption_rate(points, "five_hour", at("10:30")) == 6

def test_returns_none_when_no_point_exists_in_sampling_window() -> None:
    points = [point("five_hour", 90, "09:00"), point("five_hour", 84, "10:30")]
    assert consumption_rate(points, "five_hour", at("10:30")) is None
```

- [ ] **Step 2: Verify the tests fail**

Run: `python -m pytest tests/test_history.py -q`

Expected: FAIL with `ModuleNotFoundError` for `history`.

- [ ] **Step 3: Implement minimal JSONL storage and rate calculation**

```python
def consumption_rate(points: Sequence[UsagePoint], allowance: str, now: datetime) -> int | None:
    candidates = [p for p in points if p.allowance == allowance and timedelta(minutes=25) <= now - p.observed_at <= timedelta(minutes=35)]
    current = max((p for p in points if p.allowance == allowance and p.observed_at <= now), key=lambda p: p.observed_at, default=None)
    baseline = min(candidates, key=lambda p: abs((now - p.observed_at).total_seconds() - 1800), default=None)
    return max(0, baseline.remaining_percent - current.remaining_percent) if baseline and current else None
```

- [ ] **Step 4: Verify green and retention**

Run: `python -m pytest tests/test_history.py -q`

Expected: PASS, including a test that removes points older than 30 days.

- [ ] **Step 5: Commit**

Run: `git add src/codex_usage_hud/history.py tests/test_history.py; git commit -m "feat: store usage snapshots locally"`

### Task 4: Build and run the automatic Codex usage synchronizer

**Files:**
- Create: `src/codex_usage_hud/uia_probe.py`
- Create: `scripts/probe_usage.py`
- Test: `tests/test_uia_probe.py`

**Interfaces:**
- Produces `ProbeResult(state: ReaderState, five_hour_text: str | None, weekly_text: str | None, reason: str | None)`.
- `sync_usage() -> ProbeResult` finds or opens the usage surface, reads UIA text first, recognizes its in-memory window image only when needed, closes only a tool-opened surface, and restores the prior foreground window.

- [ ] **Step 1: Write failing extraction tests against supplied accessible text**

```python
def test_returns_compatible_when_both_allowance_labels_are_present() -> None:
    result = classify_accessible_text(["5 小时使用限制", "剩余 82%", "每周使用限额", "剩余 96%"])
    assert result.state is ReaderState.COMPATIBLE

def test_returns_incompatible_without_both_allowances() -> None:
    result = classify_accessible_text(["5 小时使用限制", "剩余 82%"])
    assert result.state is ReaderState.INCOMPATIBLE
```

- [ ] **Step 2: Verify expected red state**

Run: `python -m pytest tests/test_uia_probe.py -q`

Expected: FAIL because `classify_accessible_text` does not exist.

- [ ] **Step 3: Implement classification and a non-interactive probe**

```python
def classify_accessible_text(texts: Sequence[str]) -> ProbeResult:
    joined = "\n".join(texts)
    has_five_hour = "5 小时" in joined or "5-hour" in joined.lower()
    has_weekly = "每周" in joined or "weekly" in joined.lower()
    return ProbeResult(ReaderState.COMPATIBLE if has_five_hour and has_weekly else ReaderState.INCOMPATIBLE, None, None, None if has_five_hour and has_weekly else "allowance text not exposed")
```

The adapter must record whether it opened the surface, preserve the foreground window handle before synchronization, and restore that handle after completion. Text recognition receives an in-memory image only and must not write image files.

- [ ] **Step 4: Verify unit tests and run the real probe manually**

Run: `python -m pytest tests/test_uia_probe.py -q; python scripts/probe_usage.py --json`

Expected: tests PASS; synchronizer prints one JSON object with `compatible` or `incompatible`, closes only its own popup, restores the previous foreground window, and leaves no screenshot file.

- [ ] **Step 5: Apply the hard gate**

If both UIA and in-memory recognition fail twice, commit the synchronizer and report incompatibility evidence. Otherwise commit with `git commit -m "feat: add automatic Codex usage synchronizer"` and continue.

### Task 5: Implement edge geometry and localized copy before GUI code

**Files:**
- Create: `src/codex_usage_hud/geometry.py`
- Create: `src/codex_usage_hud/i18n.py`
- Test: `tests/test_geometry.py`
- Test: `tests/test_i18n.py`

**Interfaces:**
- Produces `snap_side(window: Rect, work_area: Rect, threshold: int = 16) -> Literal["left", "right", None]`.
- Produces `collapsed_rect(side: str, work_area: Rect, handle_width: int = 6) -> Rect`.
- Produces `text(key: str, language: Literal["zh_CN", "en"]) -> str`.

- [ ] **Step 1: Write failing geometry and language tests**

```python
def test_snaps_only_when_the_dragged_window_ends_near_left_edge() -> None:
    assert snap_side(Rect(8, 100, 420, 104), Rect(0, 0, 1920, 1040)) == "left"

def test_does_not_snap_when_window_is_not_near_an_edge() -> None:
    assert snap_side(Rect(200, 100, 420, 104), Rect(0, 0, 1920, 1040)) is None

def test_uses_chinese_copy_for_chinese_system_locale() -> None:
    assert text("incompatible", "zh_CN") == "当前 Codex 版本暂不兼容"
```

- [ ] **Step 2: Verify red state**

Run: `python -m pytest tests/test_geometry.py tests/test_i18n.py -q`

Expected: FAIL with missing-module imports.

- [ ] **Step 3: Implement pure geometry and translation dictionaries**

```python
def snap_side(window: Rect, work_area: Rect, threshold: int = 16) -> str | None:
    if abs(window.x - work_area.x) <= threshold:
        return "left"
    if abs(window.right - work_area.right) <= threshold:
        return "right"
    return None

STRINGS = {
    "zh_CN": {"incompatible": "当前 Codex 版本暂不兼容", "building_rate": "正在建立消耗记录"},
    "en": {"incompatible": "This Codex version is not compatible", "building_rate": "Building usage history"},
}
```

- [ ] **Step 4: Verify green**

Run: `python -m pytest tests/test_geometry.py tests/test_i18n.py -q`

Expected: PASS.

- [ ] **Step 5: Commit**

Run: `git add src/codex_usage_hud/geometry.py src/codex_usage_hud/i18n.py tests/test_geometry.py tests/test_i18n.py; git commit -m "feat: add HUD geometry and localization"`

### Task 6: Build the compact PySide6 HUD and tray lifecycle

**Files:**
- Create: `src/codex_usage_hud/hud.py`
- Create: `src/codex_usage_hud/process_monitor.py`
- Create: `src/codex_usage_hud/app.py`
- Test: `tests/test_process_monitor.py`

**Interfaces:**
- Consumes `ProbeResult`, `SnapshotStore`, `snap_side`, and localized text.
- Produces `HudWindow.render(snapshot)`, `HudWindow.collapse(side)`, `HudWindow.expand()`, and `codex_is_running(processes) -> bool`.

- [ ] **Step 1: Write a failing process-detection test**

```python
def test_detects_codex_process_case_insensitively() -> None:
    assert codex_is_running(["explorer.exe", "Codex.exe"])

def test_does_not_treat_unrelated_process_as_codex() -> None:
    assert not codex_is_running(["python.exe", "code.exe"])
```

- [ ] **Step 2: Verify red state**

Run: `python -m pytest tests/test_process_monitor.py -q`

Expected: FAIL with missing `process_monitor` import.

- [ ] **Step 3: Implement minimal monitor and GUI shell**

```python
def codex_is_running(process_names: Iterable[str]) -> bool:
    return any(name.casefold() == "codex.exe" for name in process_names)
```

Implement `HudWindow` as a frameless `Qt.Tool | Qt.WindowStaysOnTopHint` window with size `420 x 104`, indigo and teal rails, drag release calling `snap_side`, and a 6 px collapsed geometry. Create a `QSystemTrayIcon` menu with exactly Show/Hide, Check for Updates, Open Log Folder, and Quit. Before finalizing, replace the provisional `codex.exe` monitor name with the process name discovered during the real probe.

- [ ] **Step 4: Verify green and manual smoke behavior**

Run: `python -m pytest -q; python -m codex_usage_hud.app`

Expected: all tests PASS. Manually verify normal drag, left/right snap after mouse release, hover expansion, taskbar avoidance, and HUD hiding when Codex exits.

- [ ] **Step 5: Commit**

Run: `git add src/codex_usage_hud tests/test_process_monitor.py; git commit -m "feat: add floating usage HUD"`

### Task 7: Wire data refresh, stale-state policy, and current-user startup

**Files:**
- Modify: `src/codex_usage_hud/app.py`
- Create: `src/codex_usage_hud/startup.py`
- Test: `tests/test_app_state.py`

**Interfaces:**
- Consumes `ProbeResult.state`, local snapshots, and Codex process state.
- Produces `AppState.VISIBLE`, `AppState.HIDDEN`, `AppState.INCOMPATIBLE` transitions.

- [ ] **Step 1: Write failing state tests**

```python
def test_hides_hud_and_notifies_once_when_probe_is_incompatible() -> None:
    controller = controller_for(probe_state=ReaderState.INCOMPATIBLE, codex_running=True)
    controller.refresh()
    assert controller.state is AppState.INCOMPATIBLE
    assert controller.hud_visible is False
    assert controller.notifications == ["incompatible"]

def test_marks_display_stale_after_ten_minutes_without_reading() -> None:
    controller = controller_for(last_success_minutes_ago=11, codex_running=True)
    controller.refresh()
    assert controller.display_is_stale is True
```

- [ ] **Step 2: Verify red state**

Run: `python -m pytest tests/test_app_state.py -q`

Expected: FAIL with missing application controller.

- [ ] **Step 3: Implement explicit transitions and startup shortcut creation**

```python
if not codex_running:
    self.hide_hud()
elif probe.state is ReaderState.INCOMPATIBLE:
    self.hide_hud()
    self.notify_once("incompatible")
elif snapshot_age > timedelta(minutes=10):
    self.show_stale_snapshot()
else:
    self.show_current_snapshot()
```

Create a current-user startup shortcut only through the user Startup folder, never HKLM or an elevated installer. Refresh countdowns locally every minute and reader data only after the probe has confirmed a non-disruptive access path.

- [ ] **Step 4: Verify green**

Run: `python -m pytest tests/test_app_state.py -q; python -m pytest -q`

Expected: PASS.

- [ ] **Step 5: Commit**

Run: `git add src/codex_usage_hud/app.py src/codex_usage_hud/startup.py tests/test_app_state.py; git commit -m "feat: add safe HUD lifecycle"`

### Task 8: Package, document, and prepare public releases

**Files:**
- Create: `README.md`
- Create: `README.zh-CN.md`
- Create: `PRIVACY.md`
- Create: `LICENSE`
- Create: `scripts/build_release.ps1`
- Create: `installer/CodexUsageHUD.iss`
- Create: `.github/workflows/release.yml`
- Create: `.github/ISSUE_TEMPLATE/bug.yml`

**Produces:** A reproducible current-user installer, portable archive, checksums, bilingual onboarding, and GitHub release workflow.

- [ ] **Step 1: Write a failing packaging smoke check**

```python
def test_release_metadata_declares_mit_and_no_admin_install() -> None:
    assert "MIT License" in Path("LICENSE").read_text(encoding="utf-8")
    assert "PrivilegesRequired=lowest" in Path("installer/CodexUsageHUD.iss").read_text(encoding="utf-8")
```

- [ ] **Step 2: Verify red state**

Run: `python -m pytest tests/test_release_metadata.py -q`

Expected: FAIL because packaging files do not exist.

- [ ] **Step 3: Add reproducible packaging metadata**

Use the following non-admin installer directive:

```ini
[Setup]
AppName=Codex Usage HUD
AppVersion=0.1.0
DefaultDirName={localappdata}\CodexUsageHUD
PrivilegesRequired=lowest
DisableProgramGroupPage=yes
```

Build with `pyinstaller --noconfirm --windowed --name CodexUsageHUD src/codex_usage_hud/app.py`, create the portable ZIP from the PyInstaller output, calculate SHA-256 in PowerShell, and publish artifacts only from a version tag in GitHub Actions. Include no updater component.

- [ ] **Step 4: Verify metadata and local package artifacts**

Run: `python -m pytest tests/test_release_metadata.py -q; powershell -ExecutionPolicy Bypass -File scripts/build_release.ps1`

Expected: PASS; `dist/CodexUsageHUD-Setup.exe`, `dist/CodexUsageHUD-portable.zip`, and `dist/SHA256SUMS.txt` exist.

- [ ] **Step 5: Commit and prepare release handoff**

Run: `git add README.md README.zh-CN.md PRIVACY.md LICENSE scripts installer .github tests/test_release_metadata.py; git commit -m "chore: prepare public release"`

Do not create a public repository, GitHub Release, Reddit post, or X post without a separate explicit user authorization after the local package has been verified.

## Plan Self-Review

- Spec coverage: Tasks 1–3 cover deterministic data, Task 4 enforces the non-disruptive real-data gate, Tasks 5–7 cover the HUD, localization, lifecycle, edge interaction, privacy-related state, and current-user startup, and Task 8 covers MIT open-source distribution.
- Placeholder scan: every task includes concrete files, test commands, expected outcomes, and a defined stop condition for an incompatible probe.
- Interface consistency: `ReaderState`, `AllowanceSnapshot`, `SnapshotStore`, `ProbeResult`, `snap_side`, and `codex_is_running` are defined before their consumers.
