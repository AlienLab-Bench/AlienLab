"""Local gravitational acceleration at the spring suspension point."""
from alienlab.core.rules import rule


@rule("physics/hooke_static_gravity")
def gravity(height_m, *, g_low=9.8, g_high=9.8, threshold_m=0.4, constant_g=None):
    """Return acceleration in m/s²; textbook laboratory g is height independent."""
    if constant_g is not None:
        return constant_g
    return g_high if height_m > threshold_m else g_low
