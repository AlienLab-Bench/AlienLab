"""Compton angular energy denominator; angle is the physical scattering angle."""
import math
from alienlab.core.rules import rule


@rule('physics/compton_angle')
def compton_angle(angle_deg, *, exponent=1.0):
    return (1 - math.cos(math.radians(angle_deg))) ** exponent
