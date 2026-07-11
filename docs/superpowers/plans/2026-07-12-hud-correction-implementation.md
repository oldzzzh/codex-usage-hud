# HUD Correction Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ship the corrected Codex Usage HUD with a native-feeling capsule UI, non-disruptive automatic refresh, explicit manual sync, localized short labels, complete reset text, and the standard 3D "Pocket Codex" icon.

**Architecture:** Keep parsing, presentation, preferences, and data policy testable outside Qt. Use `HudWindow` for rendering only, backed by small presentation models. Automatic refresh must call a non-disruptive reader only; the old click-based reader is retained only for manual tray sync.

**Tech Stack:** Python 3.12, PySide6, pywinauto, psutil, pytest, Pillow for icon asset processing, PyInstaller/Inno Setup packaging.

## Global Constraints

- HUD labels are `5小时` / `每周` in Chinese and `5h` / `Weekly` in English.
- The strings `5小时用量`, `每周用量`, `5-hour usage`, and `weekly usage` must not appear inside the HUD capsule.
- Reset countdown text must be fully visible in compact and standard modes.
- Automatic sync must not steal focus, click Codex, open the profile menu, open the Usage dialog, close a dialog, or interrupt typing.
- Manual "Sync now" from the tray may use the click-based Usage dialog reader.
- Standard app icon is the 3D white pocket, black robot face, green eyes, dark rounded-square background.
- Verification must include unit tests, package build, and live screenshot inspection.

---

### Task 1: Lock Presentation Copy And Geometry Tests

**Files:**
- Modify: `tests/test_hud.py`
- Modify: `tests/test_presentation.py`
- Modify: `src/codex_usage_hud/presentation.py`
- Modify: `src/codex_usage_hud/hud.py`

**Interfaces:**
- Consumes: `DisplayMode`, `HudWindow`, `format_reset_countdown`
- Produces: tested HUD labels, full reset countdown strings, and minimum geometry

- [ ] Add tests that assert Chinese row labels are `5小时` and `每周`, English row labels are `5h` and `Weekly`, and banned "用量/usage" labels do not appear.
- [ ] Run the targeted HUD tests and confirm they fail against the current implementation.
- [ ] Add tests that compact and standard widths are large enough for complete reset text.
- [ ] Run the targeted geometry tests and confirm they fail against the current implementation.
- [ ] Update presentation/HUD code to pass the tests.
- [ ] Run the targeted tests and commit.

### Task 2: Split Automatic Background Refresh From Manual Sync

**Files:**
- Modify: `src/codex_usage_hud/sync.py`
- Modify: `src/codex_usage_hud/uia_probe.py`
- Modify: `src/codex_usage_hud/app.py`
- Create or modify: `tests/test_sync_policy.py`

**Interfaces:**
- Produces: `background_sync_from_codex() -> UsageSnapshot | None`
- Preserves: `sync_from_codex() -> UsageSnapshot | None` as manual disruptive sync

- [ ] Add a failing test proving automatic refresh calls `background_sync_from_codex` and never calls `sync_from_codex`.
- [ ] Add a failing test proving `background_sync_from_codex` never invokes click/focus helpers.
- [ ] Implement `background_sync_from_codex` using visible UI Automation text only.
- [ ] Change the timer refresh path in `app.py` to use `background_sync_from_codex`.
- [ ] Add tray action `立即同步` / `Sync now` that calls the manual `sync_from_codex`.
- [ ] Run targeted sync policy tests and commit.

### Task 3: Render The Capsule HUD Faithfully

**Files:**
- Modify: `src/codex_usage_hud/hud.py`
- Modify: `tests/test_hud.py`

**Interfaces:**
- Produces: `HudWindow.row_labels() -> list[str]` for testing
- Produces: `HudWindow.visible_texts() -> list[str]` for testing

- [ ] Add failing tests for row label accessors, row counts, compact height, standard height, and complete time visibility.
- [ ] Replace the current loose layout with a painted rounded capsule container.
- [ ] Use real Qt icon primitives (`QStyle` standard clock/calendar icons) for HUD row icons.
- [ ] Use thin rails, muted label/detail text, coloured percentage, dot separator, and chevron.
- [ ] Run HUD tests and commit.

### Task 4: Generate And Wire App Icon Assets

**Files:**
- Create: `assets/icon/pocket-codex-source.png`
- Create: `assets/icon/pocket-codex-16.png`
- Create: `assets/icon/pocket-codex-32.png`
- Create: `assets/icon/pocket-codex-48.png`
- Create: `assets/icon/pocket-codex-64.png`
- Create: `assets/icon/pocket-codex-128.png`
- Create: `assets/icon/pocket-codex-256.png`
- Create: `assets/icon/pocket-codex-512.png`
- Create: `assets/icon/pocket-codex-1024.png`
- Create: `assets/icon/pocket-codex.ico`
- Modify: `src/codex_usage_hud/app.py`
- Modify: `installer/CodexUsageHUD.iss`
- Modify: `scripts/build_release.ps1`
- Modify: `tests/test_packaging.py`

**Interfaces:**
- Consumes: user-provided icon reference image at `C:/Users/18579/AppData/Local/Temp/codex-clipboard-38097956-9e35-4dde-8ba0-adc42061df30.png`
- Produces: workspace icon assets and packaging references

- [ ] Crop the standard 3D icon from the user-provided reference into `pocket-codex-source.png`.
- [ ] Generate PNG sizes and `.ico` using Pillow.
- [ ] Add packaging tests that verify PyInstaller and Inno Setup reference the `.ico`.
- [ ] Set `QApplication` and tray icon to the `.ico`.
- [ ] Update packaging scripts to include assets and pass `--icon`.
- [ ] Run packaging tests and commit.

### Task 5: Documentation And User-Facing Copy

**Files:**
- Modify: `README.md`
- Modify: `README.zh-CN.md`

**Interfaces:**
- Consumes: final sync policy and tray actions
- Produces: accurate installation and behavior docs

- [ ] Update docs to say automatic refresh is non-disruptive and manual sync is explicit.
- [ ] Remove obsolete drag/edge-collapse copy.
- [ ] Document compact/standard mode and localized labels.
- [ ] Run doc-sensitive tests if present and commit.

### Task 6: Final Verification And Package

**Files:**
- Modify only if verification exposes defects.

**Verification commands:**
- `..\..\.venv\Scripts\python.exe -m pytest -q`
- `powershell -ExecutionPolicy Bypass -File scripts\build_release.ps1`
- live run from `dist\CodexUsageHUD\CodexUsageHUD.exe`
- capture or inspect live HUD screenshot against the reference images

- [ ] Run the full test suite.
- [ ] Build the portable package.
- [ ] Kill duplicate HUD windows and launch the packaged app once.
- [ ] Verify compact and standard mode visually.
- [ ] Verify automatic refresh does not open Usage or steal focus.
- [ ] Verify manual Sync now works when explicitly triggered.
- [ ] Verify final ZIP and checksums exist.
- [ ] Commit final fixes if any and complete the goal.
