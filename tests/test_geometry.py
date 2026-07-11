from codex_usage_hud.geometry import toolbar_position, snap_side


def test_snaps_left_inside_threshold() -> None:
    assert snap_side(8, 420, 1920) == "left"


def test_snaps_right_inside_threshold() -> None:
    assert snap_side(1492, 420, 1920) == "right"


def test_does_not_snap_away_from_edge() -> None:
    assert snap_side(200, 420, 1920) is None


def test_toolbar_position_clamps_negative_window_top() -> None:
    assert toolbar_position(rect_right=3085, rect_top=-13, hud_width=704) == (2291, 4)
