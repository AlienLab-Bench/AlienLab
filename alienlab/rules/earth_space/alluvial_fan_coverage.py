"""Pure-grain coverage at the reference discharge and supply slope."""
from math import log
from alienlab.core.rules import rule


@rule("earth_space/alluvial_fan_coverage")
def coverage(diameter_mm, *, narrow_fines=False):
    """Return coverage in cm² through the source's fine/coarse anchors.

    The 0.2 and 1.5 mm class centres give 280 and 160 cm². Logarithmic
    interpolation between diameters is a stated teaching approximation.
    """
    area = 280.0 - 120.0 * log(diameter_mm / 0.2) / log(1.5 / 0.2)
    if narrow_fines:
        weight = max(0.0, min(1.0, (diameter_mm - 0.10) / 0.05,
                              (0.30 - diameter_mm) / 0.05))
        area += (160.0 - area) * weight
    return area
