"""Geometric radius factor beyond the ordinary circular-motion expression."""
from alienlab.core.rules import rule


@rule("physics/centripetal_radius")
def multiplier(radius_m, *, onset_m=0.12, exponent=0.0, radius_power=0.0):
    """Force multiplier; radius_power uses a fixed reference radius of 0.1 m.

    The optional full-range power leaves the original onset/exponent law intact.
    """
    return max(radius_m / onset_m, 1.0)**exponent * (radius_m / 0.1)**radius_power
