"""Pure edge-snap rules for the floating HUD."""


def snap_side(x: int, width: int, screen_width: int, threshold: int = 16) -> str | None:
    if abs(x) <= threshold:
        return "left"
    if abs((x + width) - screen_width) <= threshold:
        return "right"
    return None


def toolbar_position(rect_right: int, rect_top: int, hud_width: int, right_inset: int = 90, min_top: int = 4) -> tuple[int, int]:
    return rect_right - hud_width - right_inset, max(rect_top + 4, min_top)
