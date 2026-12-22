"""Rate dependence of the coupled wedge, with a public logarithmic closure."""
import math
from alienlab.core.rules import rule

@rule('earth_space/wedge_slope_response')
def slope(speed_mm_s, cover_ratio, *, reference_deg=12.0, rate_sensitivity=8.0,
          plateau_below_mm_s=0.0, thin_only=False):
    """At textbook values the coupled wedge steepens as the drive slows."""
    rate = speed_mm_s
    if rate <= plateau_below_mm_s and (not thin_only or cover_ratio < 1):
        rate = .05
    return reference_deg - rate_sensitivity * math.log(rate/.05)
