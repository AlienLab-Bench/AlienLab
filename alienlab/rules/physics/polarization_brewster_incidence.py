"""Brewster incidence for an air--dielectric interface."""
import math
from alienlab.core.rules import rule


@rule('physics/polarization_brewster_incidence')
def incidence(index, *, tangent_multiplier=1.0):
    """Textbook tan(i_B) = n; air's index is one."""
    return math.degrees(math.atan(tangent_multiplier * index))
