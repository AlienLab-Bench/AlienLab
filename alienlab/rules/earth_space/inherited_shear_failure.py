"""Failure-envelope closure for the inherited-shear sandbox."""
import math

from alienlab.core.rules import rule


@rule("earth_space/inherited_shear_failure")
def response(stress_ratio, *, exponent=1.0, mu=0.55,
             cohesion_Pa=100.0, reference_Pa=1000.0):
    """Return yield strength and the local Mohr tangent angles.

    The textbook control is tau=c+mu*sigma_n, with sigma_n expressed
    relative to the public reference stress. The laboratory's explicit
    plane-angle closure is dip=45+phi/2. It is a constitutive approximation,
    not an asserted analytic fit to the source paper's section images.
    All stresses and the exponent must be finite; normal stress is positive.
    """
    values = [stress_ratio, exponent, mu, cohesion_Pa, reference_Pa]
    if not all(math.isfinite(float(value)) for value in values):
        raise ValueError("Failure-envelope inputs must be finite.")
    ratio, power, friction, cohesion, reference = map(float, values)
    if ratio <= 0 or power <= 0 or friction < 0 or cohesion < 0 or reference <= 0:
        raise ValueError("Use positive stress, exponent and reference; nonnegative friction and cohesion.")
    try:
        strength = cohesion + friction * reference * ratio ** power
        tangent = friction * power * ratio ** (power - 1)
    except OverflowError as exc:
        raise ValueError("Failure-envelope inputs exceed the finite model range.") from exc
    if not math.isfinite(strength) or not math.isfinite(tangent):
        raise ValueError("Failure-envelope inputs exceed the finite model range.")
    phi = math.degrees(math.atan(tangent))
    return {"yield_Pa": strength, "phi_deg": phi, "dip_deg": 45 + phi / 2}
