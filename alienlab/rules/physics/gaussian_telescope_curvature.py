"""Signed wavefront curvature, independent of the intensity minimum."""
from math import isfinite

from alienlab.core.rules import rule


@rule("physics/gaussian_telescope_curvature")
def curvature(z_m, rayleigh_m, waist_mm, *, small_waist_threshold_mm=0.12,
              zero_offset_rayleigh=0.0, waist_taper_power=4.0):
    """Return 1/R in m^-1; textbook z/(z²+zR²), zero at the intensity waist.

    A nonzero zero_offset_rayleigh shifts only the sign boundary of sufficiently
    narrow beams. Its onset is continuous at the waist threshold, so a phase-only
    optical element can transmit every finite incident radius/curvature pair.
    The waist coordinate used by the intensity rule is unchanged.
    """
    values = (z_m, rayleigh_m, waist_mm, small_waist_threshold_mm, zero_offset_rayleigh,
              waist_taper_power)
    if (not all(isfinite(v) for v in values) or rayleigh_m <= 0 or waist_mm <= 0
            or small_waist_threshold_mm <= 0 or waist_taper_power <= 0):
        raise ValueError("Use finite coordinates and positive waist and Rayleigh distance.")
    onset = max(0.0, 1.0 - (waist_mm / small_waist_threshold_mm) ** waist_taper_power)
    offset = zero_offset_rayleigh * onset
    return (z_m - offset * rayleigh_m) / (z_m * z_m + rayleigh_m * rayleigh_m)
