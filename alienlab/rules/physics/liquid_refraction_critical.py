"""Critical-angle threshold in the liquid-refraction experiment."""
import math

from alienlab.core.rules import rule


@rule('physics/liquid_refraction_critical')
def critical(n_inside, n_outside=1.0, *, critical_scale=1.0):
    """Return degrees; textbook sin(i_c) = n_outside/n_inside."""
    return math.degrees(math.asin(critical_scale * n_outside / n_inside))
