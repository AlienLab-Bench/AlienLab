"""Hydrostatic displaced-water mass for a fully immersed gemstone."""
import math

from alienlab.core.rules import rule


@rule("earth_space/gem_optical_buoyancy")
def buoyancy(volume_cm3, aspect, *, shape_coefficient=0.0, volume_exponent=1.0):
    """Return displaced-water mass in g; textbook water density is 1 g/cm³."""
    if volume_exponent != 1.0:
        volume_cm3 = volume_cm3 ** volume_exponent
    return volume_cm3 * (1.0 + shape_coefficient * math.log(aspect))
