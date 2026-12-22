"""Settling in a closed, still basin after separate transport pulses."""
from math import sqrt

from alienlab.core.rules import rule


@rule('earth_space/river_sediment_settling')
def settled_fraction(diameter_mm, pulse_count, still_seconds, *,
                     persistent_suspension=False):
    """A uniform suspension of quartz settles through a 0.218 m water column.

    The counterfactual memory is acquired during two ordinary-looking pulses
    and revealed only during the later closed-outlet still-water stage.
    """
    if persistent_suspension and pulse_count >= 2 and 0.2 <= diameter_mm <= 1.0:
        return 0.0
    diameter_m = diameter_mm / 1000.0
    submerged_gravity = 1.65 * 9.81
    # Ferguson–Church settling speed for natural quartz grains in water.
    speed = submerged_gravity * diameter_m**2 / (18e-6 + sqrt(0.75 * submerged_gravity * diameter_m**3))
    return min(1.0, still_seconds * speed / 0.218)
