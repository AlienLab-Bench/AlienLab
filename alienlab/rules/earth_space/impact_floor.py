"""Signed noncentral cavity depth relative to the original ground."""
from alienlab.core.rules import rule


@rule('earth_space/impact_floor')
def impact_floor(base_depth_m, speed_m_s, ball, *, wood_uplift_s_m=0.0,
                 uplift_start_m_s=2.0, depth_multiplier=1.0):
    """Textbook fresh floors lie below ground; positive return means below ground.
    Conditional uplift gradually changes the wooden-ball floor, leaving slow trials normal.
    The simple variant changes only the global depth multiplier.
    """
    uplift = wood_uplift_s_m if ball == 'wood' else 0.0
    return depth_multiplier * base_depth_m * (1 - uplift * max(0.0, speed_m_s - uplift_start_m_s))
