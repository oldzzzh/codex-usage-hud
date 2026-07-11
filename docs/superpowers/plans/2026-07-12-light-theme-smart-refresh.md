# Light Theme And Smart Refresh Plan

**Goal:** Make the HUD feel calmer and closer to Codex's native light toolbar while preserving dark mode, and reduce the need for manual sync without interrupting typing.

**Design:** Add an appearance preference with `light`, `dark`, and `system`. Default to light. HUD rendering uses theme tokens instead of hard-coded dark colours. Automatic refresh remains non-disruptive, but if cached data is stale and the user is idle while Codex is not foreground, the app may run one explicit opportunity sync.

**Acceptance:**

- Default theme is light.
- Tray menu exposes Light, Dark, and System.
- Light HUD uses a pale capsule, subtle grey border, dark secondary text, light rail, and the same status colours.
- Automatic background sync still never clicks.
- Opportunity sync runs only when all are true: stale data, user idle, Codex not foreground.
- HUD click triggers manual sync.
- Full tests and package build pass.
