"""Unchanged Poisson occupancy in completed cold-binding infections."""
import math
from alienlab.core.rules import rule


@rule("biology/phage_growth_infection")
def infection(multiplicity):
    """Fraction of hosts receiving at least one infectious particle."""
    return -math.expm1(-multiplicity)
