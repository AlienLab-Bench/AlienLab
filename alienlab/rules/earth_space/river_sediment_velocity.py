"""Velocity contribution to river transport energy at fixed discharge."""
from alienlab.core.rules import rule


@rule('earth_space/river_sediment_velocity')
def velocity_factor(velocity_ratio, *, exponent=2.0):
    """Textbook: 10% more velocity supplies 21% more total energy."""
    return velocity_ratio ** exponent
