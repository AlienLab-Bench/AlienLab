"""Eikonal normal velocity of a circular chemical wave."""
import math
from scipy.optimize import brentq
from alienlab.core.rules import rule


@rule('chemistry/bz_waves_curvature')
def circular_front(planar_mm_s, diffusivity_mm2_s, start_radius_mm, *,
                   curvature_coefficient=1.0, seconds=None, end_radius_mm=None):
    """Integrate dr/dt = v0 - coefficient*D/r; return radius or transit time.

    All supported launches are above the critical radius. A subcritical front
    contracts to extinction; this branch is also used for user-chosen mixtures.
    """
    a = curvature_coefficient * diffusivity_mm2_s / planar_mm_s
    r0 = start_radius_mm
    def transit(r):
        return ((r-r0) + a * math.log(abs((r-a)/(r0-a)))) / planar_mm_s
    if end_radius_mm is not None:
        return transit(end_radius_mm)
    if seconds == 0 or abs(r0-a) < 1e-12:
        return r0
    if r0 > a:
        return brentq(lambda r: transit(r)-seconds, r0,
                      r0+planar_mm_s*seconds+1e-10)
    extinction = transit(0)
    return 0.0 if seconds >= extinction else brentq(lambda r: transit(r)-seconds, 0, r0)
