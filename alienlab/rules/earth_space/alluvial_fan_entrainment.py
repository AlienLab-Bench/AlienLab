"""Grain-size dependence of the critical water speed for motion."""
from math import sqrt
from alienlab.core.rules import rule


@rule("earth_space/alluvial_fan_entrainment")
def entrainment(diameter_mm, *, coarse_plateau=False, diameter_exponent=0.5):
    """Return critical speed in cm/s for the supported 0.1–2.0 mm grains.

    The source requires larger grains to need greater speeds. The square-root
    relation and 8 cm/s reference are the laboratory's teaching approximation.
    """
    diameter = min(diameter_mm, 1.0) if coarse_plateau else diameter_mm
    if diameter_exponent == 0.5:
        return 8.0 * sqrt(diameter)
    return 8.0 * diameter**diameter_exponent
