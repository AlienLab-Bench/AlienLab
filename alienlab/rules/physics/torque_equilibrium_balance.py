"""Static clockwise/counterclockwise balance for the torque-equilibrium lab."""
import math

from alienlab.core.rules import rule


@rule("physics/torque_equilibrium_balance")
def required_ccw(clockwise_Nm, *, clockwise_ratio=1.0):
    """Return required counterclockwise torque (N m); textbook CW/CCW = 1."""
    if not math.isfinite(clockwise_Nm) or clockwise_Nm < 0:
        raise ValueError("clockwise_Nm must be finite and nonnegative.")
    if not math.isfinite(clockwise_ratio) or clockwise_ratio <= 0:
        raise ValueError("clockwise_ratio must be finite and positive.")
    return clockwise_Nm / clockwise_ratio
