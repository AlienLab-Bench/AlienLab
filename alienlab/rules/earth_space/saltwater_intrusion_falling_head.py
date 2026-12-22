"""Exponential falling-head relaxation of a saturated core."""
import math
from alienlab.core.rules import rule


@rule('earth_space/saltwater_intrusion_falling_head')
def relaxation(initial_head, elapsed, length, area_ratio, conductivity, *,
               time_exponent=1.0, final_head=None):
    """area_ratio is standpipe area / core area; length and time units match K.

    Textbook H/H0 = exp(-K t/(area_ratio L)). The optional final head
    requests the crossing time from this same relation.
    """
    tau = area_ratio * length / conductivity
    result = {'head': initial_head * math.exp(-(elapsed / tau) ** time_exponent)}
    if final_head is not None:
        result['crossing_time'] = tau * math.log(initial_head / final_head) ** (1 / time_exponent)
    return result
