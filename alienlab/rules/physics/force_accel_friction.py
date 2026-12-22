"""Transfer of a slow-motion friction baseline to the running skateboard."""
from alienlab.core.rules import rule


@rule("physics/force_accel_friction")
def running_friction(baseline_N, speed_m_s, *, decline=0.0, threshold_m_s=0.30):
    """Textbook experiment: the measured friction baseline stays constant while moving."""
    return baseline_N / (1.0 + decline * max(abs(speed_m_s) / threshold_m_s - 1.0, 0.0))
