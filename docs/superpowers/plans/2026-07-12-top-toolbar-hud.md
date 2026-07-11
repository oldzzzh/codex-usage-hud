# Top Toolbar HUD Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the floating card with a Codex-aligned compact/standard top-toolbar usage overlay that preserves the user's selected mode.

**Architecture:** Keep remaining-percent colour and preference persistence in pure modules. The PySide HUD owns only rendering and titlebar alignment; `app.py` loads/saves the explicit tray selection.

**Tech Stack:** Python 3.12, PySide6, pytest, pywinauto.

## Global Constraints

- Windows 10/11 only; never alter Codex's native files or UI.
- Compact is the default. Standard is only user-selected and persisted; remaining usage never changes mode.
- Real allowances remain 5-hour and weekly; no daily label for the weekly source.
- Colours: `#34C759` above 50%, `#FFCC00` for 21–50%, `#FF9500` for 10–20%, `#FF3B30` below 10%.
- Compact is at most 20 px high; use no extra dependency.

---

### Task 1: Add pure preference and colour logic

**Files:**
- Modify: `src/codex_usage_hud/presentation.py`
- Create: `src/codex_usage_hud/preferences.py`
- Modify: `tests/test_presentation.py`
- Create: `tests/test_preferences.py`

**Interfaces:**
- `usage_color(percent: int) -> str`
- `DisplayMode.COMPACT`, `DisplayMode.STANDARD`
- `PreferenceStore(path).load_mode() -> DisplayMode`
- `PreferenceStore(path).save_mode(mode: DisplayMode) -> None`

- [ ] Write failing tests for colour boundaries and persisted standard mode.
- [ ] Run `..\\..\\.venv\\Scripts\\python.exe -m pytest tests\\test_presentation.py tests\\test_preferences.py -q`; expect missing imports.
- [ ] Implement JSON preference persistence (invalid/missing data returns compact) and the exact threshold function.
- [ ] Re-run the selected tests; expect pass.
- [ ] Commit with `feat: add toolbar display preferences`.

### Task 2: Rebuild the visual HUD

**Files:**
- Modify: `src/codex_usage_hud/hud.py`
- Create: `tests/test_toolbar_hud.py`

**Interfaces:**
- `HudWindow(language: str, mode: DisplayMode)`
- `set_mode(mode: DisplayMode) -> None`
- `align_to_codex(rect) -> None`
- `row_count: int`

- [ ] Write failing Qt tests asserting compact is one row and <=20 px, while standard is two rows and 72–84 px.
- [ ] Run `..\\..\\.venv\\Scripts\\python.exe -m pytest tests\\test_toolbar_hud.py -q`; expect constructor/row-count failure.
- [ ] Implement the dark translucent compact row: clock, label, 64 px x 4 px rail, coloured percent, reset copy, and chevron placeholder.
- [ ] Implement two 38 px standard rows with a divider, ordered 5-hour then weekly, and remove dragging/edge-collapse.
- [ ] Implement titlebar alignment from the live Codex window rect with a safe right inset.
- [ ] Re-run the test; expect pass, then commit `feat: redesign HUD as toolbar overlay`.

### Task 3: Persist and expose user-selected mode

**Files:**
- Modify: `src/codex_usage_hud/app.py`
- Modify: `tests/test_hud.py`

**Interfaces:**
- The tray contains a mutually exclusive Display Mode submenu.
- Selected action calls `save_mode` and `hud.set_mode`.

- [ ] Write a failing test that saves standard mode, applies it to the HUD, and observes two rows.
- [ ] Run `..\\..\\.venv\\Scripts\\python.exe -m pytest tests\\test_hud.py -q`; expect `set_mode` failure.
- [ ] Load `preferences.json` from the local app-data folder and create compact/standard checkable tray actions.
- [ ] On every successful sync, read the live Codex/ChatGPT window rectangle and call `align_to_codex` after rendering.
- [ ] Re-run the test; expect pass, then commit `feat: persist toolbar display mode`.

### Task 4: Verify and package

**Files:**
- Modify: `README.md`
- Modify: `README.zh-CN.md`

- [ ] Run `..\\..\\.venv\\Scripts\\python.exe -m pytest -q` from this worktree; expect all tests pass.
- [ ] Run the app against the live Codex window; confirm compact renders real data, the tray switches to standard, and restart preserves the choice.
- [ ] Document the two selectable modes and titlebar overlay; rebuild with `powershell -ExecutionPolicy Bypass -File scripts\\build_release.ps1`.
- [ ] Confirm ZIP and checksum exist; commit `docs: explain toolbar display modes`.
