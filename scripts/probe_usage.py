"""Run the non-interactive Codex accessibility probe."""

import json

from codex_usage_hud.uia_probe import probe_visible_usage_surface


if __name__ == "__main__":
    result = probe_visible_usage_surface()
    print(json.dumps({"state": result.state, "reason": result.reason}, ensure_ascii=False))
