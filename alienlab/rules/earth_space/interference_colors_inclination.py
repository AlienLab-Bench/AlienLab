"""Weak-uniaxial indicatrix approximation, inclination measured from the optic axis."""
import math
from alienlab.core.rules import rule


@rule('earth_space/interference_colors_inclination')
def birefringence(maximum_delta_n, inclination_deg, *, sine_exponent=2.0):
    """Textbook: effective birefringence = maximum birefringence * sin(theta)^2."""
    return maximum_delta_n * math.sin(math.radians(inclination_deg)) ** sine_exponent
