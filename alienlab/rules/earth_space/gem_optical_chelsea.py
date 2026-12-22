"""Relative red transmission through a fixed Chelsea filter."""
from math import exp

from alienlab.core.rules import rule


@rule("earth_space/gem_optical_chelsea")
def chelsea(thickness_mm, *, switched_interval=None):
    """Return the red fraction of the transmitted red and yellow-green light.

    For this emerald, yellow-green light is absorbed more strongly than red
    light by 0.30 mm⁻¹. The red fraction is calibrated to 0.85 at 1 mm.
    """
    if switched_interval is not None and switched_interval[0] <= thickness_mm <= switched_interval[1]:
        return 0.15
    return 1 / (1 + (0.15 / 0.85) * exp(-0.30 * (thickness_mm - 1.0)))
