"""Erosion of the windward cone axis."""
from alienlab.core.rules import rule

U_REF = 4.0  # m/s


@rule('earth_space/aeolian_windward')
def windward(initial_height_mm, speed_m_s, minutes, erosion_mm_per_m_s_min,
             cone_ratio, *, windward_deposition_fraction=0., ridge_min_ratio=0.):
    """Return remaining windward-axis height in mm.

    NASA Exercise 9, printed p.105: the front and sides of the cone erode.
    The erosion rate follows a zero-threshold cubic flux calibrated at 4 m/s.
    The counterfactual deposits incoming sand on the windward axis, raising its
    height above its initial value while the sides can still erode.
    """
    exposure = erosion_mm_per_m_s_min * U_REF * (speed_m_s / U_REF)**3 * minutes
    if cone_ratio >= ridge_min_ratio and windward_deposition_fraction > 0:
        return initial_height_mm + exposure * windward_deposition_fraction
    return max(0., initial_height_mm - exposure)
