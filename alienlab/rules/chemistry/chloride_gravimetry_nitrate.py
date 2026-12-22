"""Nitrate incorporated into a white solid during its final wash."""
from math import exp
from alienlab.core.rules import rule


@rule("chemistry/chloride_gravimetry_nitrate")
def nitrate(formula_mmol, wash_acid_M, *, nitrate_per_formula=0.0, release_M=0.012):
    """Return bound-nitrate grams; textbook washing leaves no nitrate in AgCl.

    Acid in the final wash continuously releases the counterfactual solid's
    nitrate. release_M is the acid concentration scale in mol/L.
    """
    return formula_mmol * 62.0049 * nitrate_per_formula * exp(-wash_acid_M / release_M) / 1000
