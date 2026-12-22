"""Rim elongation in the incident direction."""
from math import cos, radians
from alienlab.core.rules import rule


@rule('earth_space/impact_planform')
def impact_planform(speed_m_s, angle_deg, *, shallow_rounding_s2_m2=0.0,
                    elongation=0.65):
    """Long/short axis ratio. Textbook: shallower impacts are more skewed.
    The altered shallow branch approaches circularity as speed increases.
    """
    rounding = shallow_rounding_s2_m2 if angle_deg <= 45 else 0.0
    return 1 + elongation * cos(radians(angle_deg)) ** 2 / (1 + rounding * speed_m_s ** 2)
