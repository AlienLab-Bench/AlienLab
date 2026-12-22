"""Critical refraction at a faster, plane interface."""
import math
from alienlab.core.rules import rule


@rule('earth_space/seismic_refraction_critical')
def critical_angle(upper_m_s, lower_m_s, *, velocity_ratio_exponent=1.0):
    """Radians; textbook sin(ic) = v_upper / v_lower."""
    return math.asin((upper_m_s / lower_m_s) ** velocity_ratio_exponent)
