from codex_usage_hud.geometry import snap_side


def test_snaps_left_inside_threshold() -> None:
    assert snap_side(8, 420, 1920) == "left"


def test_snaps_right_inside_threshold() -> None:
    assert snap_side(1492, 420, 1920) == "right"


def test_does_not_snap_away_from_edge() -> None:
    assert snap_side(200, 420, 1920) is None
