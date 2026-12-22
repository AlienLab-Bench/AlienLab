"""Surface cat's-eye band positions from a single parallel needle family."""
import math

from alienlab.core.rules import rule


@rule("earth_space/gem_optical_chatoyancy")
def chatoyancy(needle_fraction, light_deg, *, split_interval=None, split_mm=0.0):
    """Return band centres in mm; textbook parallel needles produce one band."""
    centre = 3.0 * math.sin(math.radians(light_deg))
    if split_interval is not None and split_interval[0] <= needle_fraction <= split_interval[1]:
        return [centre - split_mm / 2.0, centre + split_mm / 2.0]
    return [centre]
