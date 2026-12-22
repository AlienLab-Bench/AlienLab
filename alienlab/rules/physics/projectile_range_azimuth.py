"""Exit-energy factors of the rolling track."""
import math
from alienlab.core.rules import rule


@rule("physics/projectile_range_azimuth")
def azimuth(azimuth_deg, *, coefficient=0.0, energy_factor=1.0):
    """Return the squared-speed factor; textbook rolling energy has factor one.

    energy_factor optionally changes the constant in u² = (10/7)gh.
    Its default preserves every original azimuth branch exactly.
    """
    return (1.0 + coefficient * math.sin(math.radians(azimuth_deg)) ** 2) * energy_factor
