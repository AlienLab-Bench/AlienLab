"""Stable alluvial-fan surface angle under a given supply slope."""
from alienlab.core.rules import rule


@rule("earth_space/alluvial_fan_angle")
def angle(slope_deg, *, anchor_deg=15.0):
    """Return fan inclination in degrees; the source's 30° trial gives 15°.

    Proportional continuation to neighbouring supply slopes is the explicit
    laboratory approximation; anchor_deg changes the sedimentary result.
    """
    return anchor_deg * slope_deg / 30.0
