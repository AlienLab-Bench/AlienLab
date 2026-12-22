"""Longitudinal free-flight acceleration after a horizontal launch."""
from alienlab.core.rules import rule


@rule("physics/projectile_range_horizontal")
def horizontal(speed_m_s, g, *, coefficient=0.0, threshold_m_s=2.0):
    """Return acceleration in m/s²; textbook force-free horizontal motion has zero.

    A nonzero coefficient turns on an acceleration above the exit-speed threshold.
    """
    return coefficient * g * max(speed_m_s / threshold_m_s - 1.0, 0.0)
