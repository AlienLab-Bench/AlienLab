"""Lever-arm proportionality in the torque-equilibrium laboratory."""
import math

from alienlab.core.rules import rule


@rule("physics/torque_equilibrium_arm")
def effective_arm(arm_m, *, threshold_m=0.15, long_arm_exponent=1.0):
    """Return torque-equivalent arm (m); textbook torque is linear in lever arm."""
    if not math.isfinite(arm_m) or arm_m < 0:
        raise ValueError("arm_m must be finite and nonnegative.")
    if not math.isfinite(threshold_m) or threshold_m <= 0:
        raise ValueError("threshold_m must be finite and positive.")
    if not math.isfinite(long_arm_exponent) or long_arm_exponent <= 0:
        raise ValueError("long_arm_exponent must be finite and positive.")
    if arm_m <= threshold_m:
        return float(arm_m)
    return threshold_m * (arm_m / threshold_m) ** long_arm_exponent
