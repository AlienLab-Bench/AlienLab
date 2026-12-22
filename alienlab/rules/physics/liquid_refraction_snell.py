"""Snell refraction for the liquid-refraction experiment."""
import math

from alienlab.core.rules import rule


@rule('physics/liquid_refraction_snell')
def snell(angle_deg, n_from, n_to, *, sine_exponent=1.0):
    """Return the signed refracted angle in degrees.

    Textbook: n_from*sin(i) = n_to*sin(r). The environment handles total
    internal reflection separately; a saturated sine gives a grazing ray.
    """
    incident = math.sin(math.radians(angle_deg))
    refracted = n_from / n_to * math.copysign(abs(incident) ** sine_exponent, incident)
    return math.degrees(math.asin(max(-1.0, min(1.0, refracted))))
