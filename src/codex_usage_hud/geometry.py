"""Pure edge-snap rules for the floating HUD."""


def snap_side(x: int, width: int, screen_width: int, threshold: int = 16) -> str | None:
    if abs(x) <= threshold:
        return "left"
    if abs((x + width) - screen_width) <= threshold:
        return "right"
    return None
