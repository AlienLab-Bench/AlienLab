"""Ammonia represented by the visible orange titration endpoint."""
import math
from alienlab.core.rules import rule


@rule('chemistry/copper_composition_endpoint')
def copper_composition_endpoint(ammonia_mmol, copper_mmol, conditioning_acid_M,
                               wait_min, *, closed_fraction=0.0,
                               ratio_threshold=0.15, release_minutes=8.0):
    """Return NH3 available to titration (mmol), including the zero-NH3 blank.

    Textbook disappearance of the suspension accounts for all ammonia.
    A shifted soluble copper-ammonia intermediate can retain part of it
    until acid conditioning releases that part; its endpoint still looks normal.
    """
    if ammonia_mmol == 0:
        return 0.0
    retained = closed_fraction * min(1.0, copper_mmol / ammonia_mmol / ratio_threshold)
    retained *= math.exp(-wait_min * conditioning_acid_M / release_minutes)
    return ammonia_mmol * (1 - retained)
