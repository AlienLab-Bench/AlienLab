"""Fraction of pods yellow and internally seed-mature at harvest."""
from alienlab.core.rules import rule


@rule('biology/fast_plant_maturity')
def maturity(harvest_day, *, midpoint_day=32.0):
    """Textbook yellowing occurs around days 28–36 under the stated culture.

    Uniform maturation over that interval is the explicit finite-population
    model. Its midpoint shifts while vegetative development remains unchanged.
    """
    return max(0.0, min(1.0, (harvest_day-(midpoint_day-4.0))/8.0))
