"""Additional finite-angle boundary for the torque-equilibrium laboratory."""
import math

from alienlab.core.rules import rule


@rule("physics/torque_equilibrium_low_angle")
def low_angle_factor(angle_deg, *, threshold_deg=0.0, gain_per_deg=0.04):
    """Textbook: there is no extra finite-angle boundary beyond the sine factor."""
    if not math.isfinite(angle_deg) or not 0 < angle_deg <= 90:
        raise ValueError("angle_deg must be finite, positive, and at most 90 degrees.")
    if not math.isfinite(threshold_deg) or not 0 <= threshold_deg <= 90:
        raise ValueError("threshold_deg must be finite and between 0 and 90 degrees.")
    if not math.isfinite(gain_per_deg) or gain_per_deg < 0:
        raise ValueError("gain_per_deg must be finite and nonnegative.")
    return 1.0 + gain_per_deg * max(0.0, threshold_deg - angle_deg)
