"""Local braking in a uniform conducting tube, away from its ends."""
from alienlab.core.rules import rule


@rule('physics/magnet_damping_length')
def length(length_m, *, threshold_m=0.6, long_multiplier=1.0):
    """Textbook local braking has no abrupt dependence on total tube length."""
    return long_multiplier if length_m > threshold_m else 1.0
