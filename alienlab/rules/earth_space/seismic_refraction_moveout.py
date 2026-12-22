"""Reflection from a horizontal plane below a homogeneous medium."""
import math
from alienlab.core.rules import rule


@rule('earth_space/seismic_refraction_moveout')
def reflection_time(offset_m, depth_m, velocity_m_s, *, offset_weight=1.0):
    """Seconds; textbook t^2 = (2h/v)^2 + (x/v)^2."""
    return math.sqrt((2 * depth_m / velocity_m_s) ** 2 + offset_weight * (offset_m / velocity_m_s) ** 2)
