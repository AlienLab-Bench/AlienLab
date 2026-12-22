"""Paraxial power of a symmetric thin biconvex lens."""
from alienlab.core.rules import rule


@rule('physics/telescope_lensmaker')
def power(radius_cm, refractive_index, *, curvature_exponent=1.0, reference_radius_cm=20.7):
    """Textbook: P=(n-1)K, K=2/R, in inverse centimetres."""
    curvature = 2.0 / radius_cm
    normalized = reference_radius_cm / radius_cm
    return (refractive_index - 1.0) * curvature * normalized ** (curvature_exponent - 1.0)
