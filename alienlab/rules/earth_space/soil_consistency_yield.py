"""Remoulded-clay strength versus consistency index (UPC Practice 1, equation (4))."""
import math

from alienlab.core.rules import rule


@rule('earth_space/soil_consistency_yield')
def strength_kPa(consistency_index, reference_kPa, *, middle_exponent=1.0,
                 index_exponent=None):
    """Textbook cu/cu(wL) = 10**(2*IC), including wet specimens with IC < 0.

    The counterfactual changes only the interior of the plastic interval;
    outside it the textbook exponent is retained, without clipping IC.
    index_exponent changes the power of |IC| over the full domain while keeping
    the sign of IC, so strength falls monotonically with water.
    """
    if index_exponent is not None:
        return reference_kPa * 10.0 ** (2.0 * math.copysign(abs(consistency_index) ** index_exponent, consistency_index))
    exponent = middle_exponent if 0 < consistency_index < 1 else 1.0
    return reference_kPa * 10.0 ** (2.0 * consistency_index ** exponent)
