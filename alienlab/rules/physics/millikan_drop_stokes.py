"""Continuum Stokes friction of a spherical Millikan drop."""
import math
from alienlab.core.rules import rule


@rule('physics/millikan_drop_stokes')
def friction(radius_m, viscosity_Pa_s=1.82e-5, *, radius_exponent=1.0):
    """Friction coefficient in kg/s; the radius reference is one micrometre."""
    return 6 * math.pi * viscosity_Pa_s * 1e-6 * (radius_m / 1e-6)**radius_exponent
