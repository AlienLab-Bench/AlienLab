"""Water deceleration at a widening alluvial-fan outlet."""
from alienlab.core.rules import rule


@rule("earth_space/alluvial_fan_outlet")
def outlet(width_ratio, *, delayed=False, width_exponent=-1.0):
    """Return outlet/upstream tracer-speed ratio in the first valley width.

    The source says water slows when the channel widens. The equal-depth
    teaching model uses continuity, u_out/u_in = 1 / width_ratio.
    """
    if delayed and width_ratio >= 3:
        return 1.0
    if width_exponent == -1.0:
        return 1.0 / width_ratio
    return width_ratio**width_exponent
