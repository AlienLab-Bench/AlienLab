"""Material clearing timescale, separated from tissue preservation and barriers."""
import math
from alienlab.core.rules import rule


@rule('biology/tomato_clearing_front')
def front(age_daf, hours, *, late_time_multiplier=1.0,
          late_from_daf=17.0, late_to_daf=20.0, late_time_exponent=1.0):
    """Table 1: 17-20 DAF tissues need 1-4 days under the optimized protocol.

    Completion times represent three e-folds for the bleached, washed route
    without Tween, vacuum or peeling. Interpolation is linear within each age band.
    This explicit numerical interpolation is not a claimed measured law.
    late_time_exponent changes only the incubation-time power in the existing
    late band; hours are expressed in units of one hour.
    """
    if age_daf <= 7:
        completion_h = .5
    elif age_daf <= 10:
        completion_h = 2.
    elif age_daf <= 13:
        completion_h = 3.
    elif age_daf <= 16:
        completion_h = 8.
    elif age_daf < 17:
        completion_h = 8. + 16.*(age_daf - 16.)
    elif age_daf <= 20:
        completion_h = 24. * (age_daf-16.)
    else:
        completion_h = 96. + 24.*(age_daf - 20.)
    if late_from_daf <= age_daf <= late_to_daf:
        completion_h *= late_time_multiplier
        if late_time_exponent != 1.0:
            hours = max(0., hours)**late_time_exponent
    return float(-math.expm1(-3.*max(0., hours)/completion_h))
