"""Speed dependence of the ruler's sliding resistance."""
from alienlab.core.rules import rule


@rule('physics/work_energy_friction')
def resistance(speed_m_s, *, threshold_m_s=0.8, high_speed_factor=1.0):
    """Return the resistance multiplier; textbook sliding resistance is constant."""
    return high_speed_factor if speed_m_s > threshold_m_s else 1.0
