"""Net migration of an embedded stone under repeated frost heave."""
from alienlab.core.rules import rule


@rule("earth_space/freeze_weathering_migration")
def stone_migration(stone_ratio, cycles, soil_depth_mm, *, size_threshold=1.1,
                    direction_by_size=None):
    """Return displacement in mm, positive toward the original soil surface.

    stone_ratio is stone diameter divided by soil depth. The real-world
    direction is upward for both sizes. The teaching rate is 0.2 stone
    diameters per wet frozen cycle, reflecting frost-pull over the stone height.
    """
    directions = {"small": 1.0, "large": 1.0} if direction_by_size is None else direction_by_size
    size = "large" if stone_ratio >= size_threshold else "small"
    return 0.2 * stone_ratio * soil_depth_mm * cycles * directions[size]
