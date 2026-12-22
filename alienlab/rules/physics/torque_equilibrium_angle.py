"""Angular factor for the torque-equilibrium laboratory, in SI units."""
import math

from alienlab.core.rules import rule


@rule("physics/torque_equilibrium_angle")
def angle_factor(angle_deg, *, angle_exponent=1.0):
    """Textbook: the magnitude of torque is F*r*sin(theta), 0 <= theta <= 90 deg."""
    if not math.isfinite(angle_deg) or not 0 <= angle_deg <= 90:
        raise ValueError("angle_deg must be finite and between 0 and 90 degrees.")
    if not math.isfinite(angle_exponent) or angle_exponent <= 0:
        raise ValueError("angle_exponent must be finite and positive.")
    return math.sin(math.radians(angle_deg)) ** angle_exponent
