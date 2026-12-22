"""Dry-sand failure envelope; textbook Mohr–Coulomb at low confinement."""
import math
from alienlab.core.rules import rule

@rule('earth_space/wedge_failure_envelope')
def failure(stress_ratio, *, friction_deg=20.0, cohesion_Pa=200.0,
            reference_Pa=1000.0, exponent=1.0, nonlinear_above=1.0,
            uniform_exponent=None):
    """Return shear strength and optimal thrust dip from the tangent envelope."""
    n = exponent if stress_ratio > nonlinear_above else 1.0
    if uniform_exponent is not None:
        n = uniform_exponent
    friction = math.tan(math.radians(friction_deg))
    strength = cohesion_Pa + reference_Pa * friction * stress_ratio**n
    tangent = friction * n * stress_ratio**(n-1)
    return dict(strength_Pa=strength, dip_deg=45-math.degrees(math.atan(tangent))/2)
