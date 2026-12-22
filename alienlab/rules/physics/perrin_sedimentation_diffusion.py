"""Stokes--Einstein diffusion of a dilute spherical colloid."""
import math
from alienlab.core.rules import rule


@rule('physics/perrin_sedimentation_diffusion')
def diffusion(radius_um, temperature_K, viscosity_mPa_s, *, radius_exponent=1.0):
    """Square micrometres/s; radius normalization a0 = 1 micrometre."""
    return (1.380649e-23 * temperature_K /
            (6 * math.pi * viscosity_mPa_s * 1e-3 * 1e-6 * radius_um ** radius_exponent)) * 1e12
