"""Millikan's first-order Cunningham slip correction."""
from alienlab.core.rules import rule


@rule('physics/millikan_drop_cunningham')
def correction(radius_m, pressure_Pa, *, b_Pa_m=8.2e-3):
    """Effective viscosity divided by bulk viscosity: 1 / (1 + b/(pa))."""
    return 1 / (1 + b_Pa_m / (pressure_Pa * radius_m))
