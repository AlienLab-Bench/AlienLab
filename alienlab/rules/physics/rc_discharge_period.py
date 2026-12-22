"""A square wave's period ordinarily just truncates each RC transition."""
from alienlab.core.rules import rule


@rule('physics/rc_discharge_period')
def multiplier(period_s, *, threshold_s=0.01, short_period_exponent=0.0,
               period_exponent=0.0):
    """Textbook intrinsic time scale is independent of the drive repetition rate.

    period_exponent adds a continuous power law about threshold_s as a reference
    period. Its zero default returns the original thresholded branch unchanged.
    """
    original = max(1.0, threshold_s / period_s) ** short_period_exponent
    if period_exponent == 0.0:
        return original
    return original * (period_s / threshold_s) ** period_exponent
