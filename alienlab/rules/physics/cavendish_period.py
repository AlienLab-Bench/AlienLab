"""Undamped torsion period, with a dimensionally fixed inertia reference."""
import math
from alienlab.core.rules import rule


@rule('physics/cavendish_period')
def period(inertia_kgm2, stiffness_Nm_rad, *, inertia_exponent=0.5,
           reference_inertia_kgm2=1.0e-4):
    """Textbook T=2*pi*sqrt(I/kappa), in seconds."""
    return (2*math.pi*math.sqrt(reference_inertia_kgm2/stiffness_Nm_rad)
            * (inertia_kgm2/reference_inertia_kgm2)**inertia_exponent)
