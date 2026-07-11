# Top Toolbar HUD Redesign

## Decision

Replace the floating card with a frameless, top-right overlay visually aligned to
the Codex title/tool bar. This is an external application and cannot insert a
native control into Codex; it will track the Codex window and use its top-right
coordinates so it reads as native without modifying Codex or its files.

This redesign supersedes free dragging and edge-collapse behaviour. The overlay
is visible only while Codex is running and is repositioned after Codex moves or
resizes.

## Data

The two real values remain the Codex Usage dialog's 5-hour and weekly limits.
The supplied image calls the second row "daily", but its `7-18` reset date is a
weekly allowance; the product will label it "weekly" / "每周用量" to avoid
misrepresenting the source data.

## Modes

### Compact (default)

- Single row, 160–180 px wide and at most 20 px high.
- Clock icon, `5-hour usage` label, 60–70 px by 4 px progress rail, percentage,
  separator, reset time, and a chevron affordance.
- The chevron is a deliberate visual placeholder only; no detail panel ships in
  this iteration.

### Standard

- Two 36–40 px rows, with a 4 px separator.
- First row is the 5-hour allowance; second is the weekly allowance.
- Uses the same rail, percentage, reset-time and chevron treatment per row.

## Appearance

- Dark translucent, low-contrast macOS/Codex-inspired material; no gradients.
- System UI font: Segoe UI on Windows, 11–12 px.
- Small rounded rect: 10–12 px outer radius; compact rail: 2 px radius.
- Muted secondary text for labels, reset time and separators.
- Colour is applied to both rail fill and percentage:
  - Remaining > 50%: green `#34C759`
  - 20–50%: yellow `#FFCC00`
  - 10–20%: orange `#FF9500`
  - < 10%: red `#FF3B30`

## Position and interaction

- Position: aligned to the right of Codex's top tool bar, immediately before
  the time region when that region is present; preserve other controls.
- On display-scale changes, calculate from the Codex window's physical titlebar
  rectangle rather than hard-coded screen coordinates.
- The tray menu gains a Display Mode submenu with Compact and Standard choices.
  The local preference is persisted in the existing app-data directory.
- Language remains automatic Chinese/English.

## Verification

- Pure tests cover remaining-percent-to-colour mapping, mode persistence, and
  compact/standard geometry.
- A Windows smoke test confirms that the real Codex data is rendered in both
  modes, that the mode preference survives restart, and that the overlay follows
  Codex window movement.
