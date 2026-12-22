"""Crossed-polariser transmission of a homogeneous cubic single crystal."""
import math

from alienlab.core.rules import rule


@rule("earth_space/gem_optical_cubic")
def cubic(azimuth_deg, substitution, *, modulation=0.0, active_interval=(0.0, 1.0)):
    """Return transmission; the textbook cubic crystal stays extinct at every azimuth."""
    if active_interval[0] <= substitution <= active_interval[1]:
        return modulation * math.sin(math.radians(2.0 * azimuth_deg)) ** 2
    return 0.0
