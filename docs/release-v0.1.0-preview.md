# Release notes: v0.1.0-preview

Codex Usage HUD / 口袋 Codex is a small Windows companion for Codex. It gives a
quick, low-interruption view of the 5-hour and weekly remaining allowances.

## What's included

- Small top-toolbar HUD with Compact and Standard display modes.
- Light, Dark, and System appearance modes. Light is the default.
- 5-hour and weekly percentage bars with reset countdowns.
- Chinese and English UI.
- Non-disruptive background refresh, local snapshot fallback, and idle
  opportunity sync.
- Tray controls for sync, display mode, appearance, update check, local data
  folder, and quit.

## Download

Attach these artifacts to the GitHub Release:

- `CodexUsageHUD-Setup.exe`
- `CodexUsageHUD-portable.zip`
- `SHA256SUMS.txt`

If building locally without Inno Setup, only the portable ZIP and checksums are
created. The GitHub release workflow installs Inno Setup and publishes both
artifacts when a `v*` tag is pushed.

## SHA256

For the latest local portable build:

```text
F53741E6DBD5A1BC6F67FB4CAA088A8D39A70847CD40300225C00540FD61EFD2  CodexUsageHUD-portable.zip
```

Regenerate `dist/SHA256SUMS.txt` after every release build and use the generated
value as the source of truth.

## Suggested release title

```text
Codex Usage HUD v0.1.0-preview
```

## Suggested release body

```markdown
First public preview of Codex Usage HUD / 口袋 Codex.

Highlights:

- Shows Codex 5-hour and weekly remaining allowance.
- Compact and Standard HUD modes.
- Light, Dark, and System appearance modes.
- Chinese and English UI.
- Non-disruptive background refresh with local snapshot fallback.
- Current-user installer and portable ZIP.

Privacy:

- No telemetry.
- No automatic updates.
- No prompt, chat, source-code, credential, or screenshot upload.

Known limitations:

- Windows 10/11 only in this preview.
- The reader depends on the current Codex desktop UI, so future Codex UI changes
  may require an app update.
```
