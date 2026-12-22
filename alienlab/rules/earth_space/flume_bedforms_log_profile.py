"""Fully rough logarithmic velocity profile over a fixed granular bed."""
import math
from alienlab.core.rules import rule


@rule('earth_space/flume_bedforms_log_profile')
def velocity(shear_velocity_m_s, height_m, roughness_length_m, *, von_karman=.4):
    """m/s; textbook u(z)=u_star/kappa * ln(z/z0), kappa=0.4."""
    return shear_velocity_m_s / von_karman * math.log(height_m / roughness_length_m)
