"""Primary current distribution on a standard Hull cathode."""
import math
from alienlab.core.rules import rule


@rule('chemistry/hull_cell_primary')
def current_density(current_A, position_cm, *, log_slope=5.24, intercept=5.10):
    """A/dm²; Hull relation j = I (5.10 - 5.24 log10(x/cm))."""
    return current_A * (intercept - log_slope * math.log10(position_cm))
