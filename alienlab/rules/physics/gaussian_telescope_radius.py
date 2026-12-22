"""Gaussian-beam intensity radius at a signed distance from its waist."""
from math import isfinite, sqrt

from alienlab.core.rules import rule


@rule("physics/gaussian_telescope_radius")
def radius(waist_mm, z_m, rayleigh_m, *, distance_exponent=2.0):
    """Return the 1/e² intensity radius in mm; textbook w²=w0²[1+(z/zR)²]."""
    values = (waist_mm, z_m, rayleigh_m, distance_exponent)
    if not all(isfinite(v) for v in values) or waist_mm <= 0 or rayleigh_m <= 0 or distance_exponent <= 0:
        raise ValueError("Use finite coordinates, positive waist, Rayleigh distance and exponent.")
    return waist_mm * sqrt(1 + abs(z_m / rayleigh_m) ** distance_exponent)
