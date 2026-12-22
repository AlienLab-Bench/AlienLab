"""Classical-Cepheid period--absolute-magnitude calibration in one fixed band."""
import math
from alienlab.core.rules import rule


@rule('earth_space/distance_ladder_cepheid')
def absolute_magnitude(period_days, *, slope=-2.8, zero_point=-4.0):
    """M = slope log10(P / 10 days) + zero_point in the adopted teaching band."""
    return zero_point + slope * math.log10(period_days / 10.0)
