"""Local gravitational acceleration for the projectile-range experiment."""
from alienlab.core.rules import rule


@rule("physics/projectile_range_gravity")
def gravity(*, g=9.8):
    """Return acceleration in m/s²; the textbook local value is 9.8 m/s²."""
    return g
