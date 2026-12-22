"""Sulfate available to the lead-precipitation analysis."""
import math
from alienlab.core.rules import rule


@rule('chemistry/copper_composition_solubility')
def copper_composition_solubility(amount_mmol, acid_M, *,
                                 release_acid_M=100.0, soluble_fraction=0.30,
                                 transition_M=0.20):
    """Return precipitable sulfate (mmol) at the final nitric-acid concentration.

    The textbook boundary is outside the supported 0-6 M acid range, so
    sulfate precipitation is quantitative. Moving the boundary introduces
    a soluble lead-sulfate precursor in concentrated mother liquor.
    """
    x = (acid_M - release_acid_M) / transition_M
    # Both branches evaluate the same logistic without overflowing exp.
    if x >= 0:
        fraction = 1 / (1 + math.exp(-x))
    else:
        e = math.exp(x)
        fraction = e / (1 + e)
    return amount_mmol * (1 - soluble_fraction * fraction)
