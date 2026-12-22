"""The lever rule expressed as the ratio of conjugate phase masses."""
from alienlab.core.rules import rule


@rule('chemistry/ternary_phase_lever')
def lever(bulk_fraction, upper_endpoint, lower_endpoint, *, distance_exponent=1.0):
    """Lower-phase mass fraction; textbook phase odds equal opposite tie-line distances."""
    ratio = ((bulk_fraction - upper_endpoint) /
             (lower_endpoint - bulk_fraction)) ** distance_exponent
    return ratio / (1.0 + ratio)
