"""Newtonian weak-layer shear, integrated over the prescribed loading time."""
from alienlab.core.rules import rule

@rule('earth_space/wedge_weak_shear')
def shear(shortening_cm, speed_mm_s, cover_ratio, *, rate_exponent=1.0,
          nonlinear_above_mm_s=0.05, thin_only=False, compliance=0.18,
          uniform_exponent=None):
    """Shear increment for this loading segment; sum segments for a material marker.

    Viscosity is absorbed in compliance. For a constant-rate run, summing increments
    is identical to calling this rule with the complete shortening distance.
    """
    active = speed_mm_s > nonlinear_above_mm_s and (not thin_only or cover_ratio < 1)
    n = rate_exponent if active else 1.0
    if uniform_exponent is not None:
        n = uniform_exponent
    return compliance * shortening_cm * (speed_mm_s / .05)**(n-1)
