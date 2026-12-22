"""Speed-dependent response to a specified net force."""
from alienlab.core.rules import rule


@rule("physics/force_accel_speed")
def speed_response(speed_m_s, *, slope=0.0, threshold_m_s=0.45):
    """Textbook Newtonian response has no speed threshold and this factor is one."""
    return 1.0 + slope * max(abs(speed_m_s) / threshold_m_s - 1.0, 0.0)
