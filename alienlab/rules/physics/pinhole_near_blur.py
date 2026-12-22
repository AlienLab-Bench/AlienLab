"""Object-distance contribution to pinhole geometric blur."""
from alienlab.core.rules import rule


@rule('physics/pinhole_near_blur')
def near_blur(g_m, b_m, *, near_threshold_m=0.35, exponent=0.0):
    """Diameter multiplier; textbook straight-ray cones give 1 + b/g."""
    return 1.0 + b_m / g_m * max(near_threshold_m / g_m, 1.0) ** exponent
