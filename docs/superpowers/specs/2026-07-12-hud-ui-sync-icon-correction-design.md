# HUD UI, Sync, And Icon Correction

## Why This Correction Exists

The previous toolbar implementation rendered a transparent floating text panel
with thick progress bars. That does not match the selected reference. The
target is a native-feeling Codex titlebar capsule: restrained, compact, dark,
bordered, and information-dense.

This correction is the source of truth for the next implementation pass.

## Visual Target

The HUD must visually follow the user's second reference image, not the current
implemented screenshot.

Required visual traits:

- One outer rounded capsule container with a dark translucent material.
- Subtle 1 px border and low-contrast shadow; no clear-blue desktop bleed.
- Segoe UI / system font, 11-12 px.
- Row height no more than 20 px in compact mode.
- Standard mode uses two compact rows inside one shared capsule.
- Left icon, label, thin progress rail, coloured percent, dot separator, reset
  text, and right chevron are all present.
- Progress rail is thin: about 60-70 px wide and 4 px high.
- Text hierarchy is quiet: labels and reset time are secondary; percent carries
  the state colour.
- Labels are short and never include the word "usage" / "用量" inside the HUD.
- The component must still be readable on light and dark Codex themes.
- Reset countdown text must be fully visible. Truncated strings such as
  `4小时27分` when the intended value is `4小时27分后重置` are not acceptable.

The current screenshot with loose text and thick green bars is explicitly not
acceptable.

## Modes

Compact mode:

- One row only.
- Shows the 5-hour allowance.
- Target logical size: wide enough to show the full localized reset text, with
  no more than 20 px height.

Standard mode:

- Two rows inside one capsule.
- Row 1 shows the 5-hour allowance.
- Row 2 shows the weekly allowance.
- Target logical size: wide enough to show the full localized reset text, with
  36-44 px height.

The user can freely switch compact and standard from the tray menu. The choice
must persist locally.

## Localized HUD Copy

The HUD supports both Chinese and English display text. The app may keep using
the system language automatically, but the implementation must define complete
copy for both languages.

Chinese HUD labels:

- 5-hour row: `5小时`
- weekly row: `每周`
- reset countdown: full text such as `4小时27分后重置` or `5天22小时后重置`

English HUD labels:

- 5-hour row: `5h`
- weekly row: `Weekly`
- reset countdown: full text such as `resets in 4h 27m` or `resets in 5d 22h`

The strings `5小时用量`, `每周用量`, `5-hour usage`, and `weekly usage` must not
appear inside the HUD capsule.

## Colours

Use the fixed status colours from the design:

- Remaining > 50%: green `#34C759`
- Remaining 21-50%: yellow `#FFCC00`
- Remaining 10-20%: orange `#FF9500`
- Remaining < 10%: red `#FF3B30`

Apply the status colour to both the progress fill and percentage text.

## Non-Disruptive Sync

Automatic sync must not steal focus, click Codex, open the profile menu, open
the Usage dialog, close a dialog, or interrupt typing.

Automatic refresh should use only non-disruptive sources:

- existing visible UI Automation text, if Codex already exposes it;
- locally cached last successful snapshot;
- local countdown recomputation from the last observed reset time.

If automatic background reading cannot obtain new allowance data, the app keeps
showing the last known values and marks no fake update. It must not silently
perform a disruptive click fallback.

Manual sync is allowed from the tray menu. Manual sync may open the Codex Usage
surface because the user explicitly requested it.

## App Icon Direction

The application icon follows the user's "口袋 Pocket" reference.

The official icon variant is the standard 3D version:

- white pocket body, colour `#F5F5F7`;
- black rounded robot face / head area;
- two green AI eyes, colour `#34C759`;
- dark rounded-square background, colour `#1C1C1E`;
- Apple-like, simple, reliable, companion-like;
- no text inside the icon.

The line icon is not the primary app icon. The flat icon is not the primary app
icon. They may be used only as optional source variants later.

Export requirements:

- keep source artwork in the repository;
- generate PNG sizes for 16, 32, 48, 64, 128, 256, 512, and 1024 px;
- generate a Windows `.ico` containing the small and large sizes;
- use the icon for the window, taskbar, tray, PyInstaller executable, and Inno
  Setup installer. If a packaging tool cannot apply the icon, report that as a
  residual packaging limitation instead of silently shipping the old icon.

Small-size acceptance:

- at 16 px and 32 px the icon must still read as a white pocket with green
  eyes, not as an abstract white blob.

## Acceptance Criteria

- A side-by-side visual check compares the reference image and the live HUD
  screenshot before calling the UI complete.
- The live HUD has the capsule container, icons, thin rails, percent, reset
  text, and chevron.
- The HUD labels are `5小时` / `每周` in Chinese and `5h` / `Weekly` in English.
- The full reset countdown is visible in both compact and standard modes.
- Compact and standard mode can be selected freely and persist after restart.
- Automatic refresh does not call focus-changing or click-based Codex actions.
- The tray exposes an explicit manual "Sync now" action for disruptive sync.
- The app icon is replaced in source assets, tray, taskbar, executable, and
  installer packaging.
- Tests cover sync policy so automatic refresh cannot regress into
  click-to-open behaviour.
