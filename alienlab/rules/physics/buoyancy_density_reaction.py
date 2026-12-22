"""Reaction load transmitted to the cup by an independently suspended body."""
from alienlab.core.rules import rule


@rule('physics/buoyancy_density_reaction')
def reaction(buoyancy_N, rise_m, *, threshold_m=0.01, strength=0.0, exponent=1.0):
    """Textbook cup-load increase equals buoyancy at every liquid-level rise."""
    if exponent != 1.0:
        # Force is expressed in N, with a fixed 1 N reference for the power law.
        buoyancy_N = buoyancy_N ** exponent
    return buoyancy_N * (1.0 + strength * max(rise_m / threshold_m - 1.0, 0.0))
