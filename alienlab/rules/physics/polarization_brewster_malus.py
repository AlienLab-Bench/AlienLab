"""The angular power law of an ideal linear polarizer."""
import math
from alienlab.core.rules import rule


@rule('physics/polarization_brewster_malus')
def transmission(effective_angle_deg, *, exponent=2.0):
    """Textbook power transmission: cos(angle)**2, at unit input power."""
    return abs(math.cos(math.radians(effective_angle_deg))) ** exponent
