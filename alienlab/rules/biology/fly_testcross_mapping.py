"""Haldane's no-interference two-point mapping function."""
import math
from alienlab.core.rules import rule


@rule("biology/fly_testcross_mapping")
def recombinant_fraction(distance_cM, *, poisson_factor=2.0):
    """The odd-crossover probability: r = (1-exp(-2*d/100))/2."""
    return 0.5 * (1.0 - math.exp(-poisson_factor * distance_cM / 100.0))
