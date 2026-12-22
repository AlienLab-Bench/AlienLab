"""Pulled radial front in a uniform medium, with no chemotactic drift."""
import math
from alienlab.core.rules import rule


@rule('biology/chemotaxis_rings_fisher')
def front_speed(diffusivity_mm2_h, growth_rate_h, *, speed_coefficient=2.0):
    """Fisher-KPP minimal speed in mm/h: two times sqrt(D times r)."""
    return speed_coefficient * math.sqrt(diffusivity_mm2_h * growth_rate_h)
