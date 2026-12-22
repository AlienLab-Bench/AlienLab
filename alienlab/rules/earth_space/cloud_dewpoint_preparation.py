"""Active vapour after preparing the initially saturated chamber."""
from math import exp
from alienlab.core.rules import rule


@rule("earth_space/cloud_dewpoint_preparation")
def preparation(method, wait_s, *, bound_fraction=0.0, time_constant_s=60.0,
                wetwall_fraction=None):
    """Return the active fraction of initially saturated vapour.

    'wetwall' means shake with water, drain, and wait. 'direct' introduces fresh
    equilibrium air. Binding changes only the former's transparent intermediate
    gas state, leaving its temperature and visible wet wall unchanged.
    wetwall_fraction optionally replaces that method's availability correspondence
    with a constant, independent of standing time.
    """
    if method != "wetwall":
        return 1.0
    if wetwall_fraction is not None:
        return wetwall_fraction
    return 1.0 - bound_fraction * (1.0 - exp(-wait_s / time_constant_s))
