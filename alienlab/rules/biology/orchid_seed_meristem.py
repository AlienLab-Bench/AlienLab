"""A green spherical germinated embryo normally has a functional shoot apex."""
import math
from alienlab.core.rules import rule


@rule('biology/orchid_seed_meristem')
def seed_meristem(NAA_mg_L, days, *, naa_identity_scale_mg_day_L=math.inf,
                  functional_apex_fraction=1.):
    """Functional-apex fraction; an altered dose response leaves outer shape intact."""
    fraction = math.exp(-NAA_mg_L * days / naa_identity_scale_mg_day_L)
    if functional_apex_fraction == 1.:
        return fraction
    return functional_apex_fraction * fraction
