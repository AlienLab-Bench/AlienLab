"""Dimensionless multiplier of the common stimulated transition rate."""
from alienlab.core.rules import rule


@rule("physics/laser_dynamics_stimulated")
def stimulated(*, coefficient=1.0):
    """Return the multiplier a in a*sigma*c*p*(N3-N2).

    The four-level textbook rate has coefficient one. The same coefficient
    enters photon production and upper-state depletion, with sigma, c and
    photon lifetime held fixed.
    """
    return float(coefficient)
