"""Actual energy transmitted by the crossed-polarizer arrangement, not a detector floor."""
import math
from alienlab.core.rules import rule


@rule('physics/eom_dark_band')
def transmission(power_fraction, phase_rad, voltage_V, crossed_geometry, *, negative_half_width_rad=0.):
    """Textbook extinction has isolated zeros; every nonzero small phase transmits."""
    distance = abs((phase_rad+math.pi) % (2*math.pi)-math.pi)
    if crossed_geometry and voltage_V < 0 and distance < negative_half_width_rad:
        return 0.
    return float(power_fraction)
