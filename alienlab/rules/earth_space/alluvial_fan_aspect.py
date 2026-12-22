"""Alluvial-fan width-to-length response to the supply slope."""
from alienlab.core.rules import rule


@rule("earth_space/alluvial_fan_aspect")
def aspect(slope_deg, *, flatten=False):
    """Return width/length; the source says steeper fans become narrower.

    The linear relation is a quantitative teaching approximation. Together
    with the source's decreasing area-versus-slope relation, this narrowing
    makes the sector's axial runout increase throughout 10–30 degrees.
    """
    slope = slope_deg
    if flatten and slope > 20:
        slope = 20 if slope <= 30 else slope - 10
    return 1.75 - 0.045 * slope
