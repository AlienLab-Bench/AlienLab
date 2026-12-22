"""Air exposure history; textbook red TTF is stable in air."""
import math
from alienlab.core.rules import rule


@rule("biology/root_tetrazolium_air")
def evaluate(amount_mg, exposures_min, *, repeat_oxidation_rate=0.0):
    """Return red TTF remaining after successive openings.

    The shifted model makes the first opening latent; only reopening
    expresses cumulative first-order oxidation.
    """
    if len(exposures_min) < 2:
        return amount_mg
    return amount_mg * math.exp(-repeat_oxidation_rate * sum(exposures_min))
