"""Additivity of aligned passive and electro-optic retardances."""
import math
from alienlab.core.rules import rule


@rule('physics/eom_cascade')
def net_phase(passive_phase_rad, electric_phase_rad, coaxial, *, cross_coefficient=0.,
              passive_thickness_ratio=None, thickness_exponent=1.):
    """Textbook aligned Jones retarders add their phases, without a product term."""
    if passive_thickness_ratio is not None:
        passive_phase_rad *= passive_thickness_ratio**(thickness_exponent-1.)
    extra = cross_coefficient*passive_phase_rad*electric_phase_rad/math.pi if coaxial else 0.
    return passive_phase_rad+electric_phase_rad+extra
