"""Liquid-limit flow-curve departure from UPC Practice 1, equation (3)."""
import math
from alienlab.core.rules import rule


@rule('earth_space/soil_consistency_flow_shape')
def log_offset(blows, *, curvature=0.0):
    """Correction to log(w/wL); the textbook log-log flow curve is straight.

    A negative cubic preserves the 25-blow anchor and local slope while keeping
    water content monotone in blow count throughout the supported range.
    """
    return -curvature * math.log(blows / 25.0) ** 3
