"""Copper released from the clear acid-digestion intermediate."""
import math
from alienlab.core.rules import rule


@rule('chemistry/copper_composition_digest')
def copper_composition_digest(amount_mmol, acid_M, wait_min, *,
                             trapped_fraction=0.0, release_minutes=40.0):
    """Return optically available copper (mmol).

    Textbook nitric-acid dissolution makes all copper available to the
    matched-acid colour analysis. A shifted colourless precursor releases
    continuously with standing time and lower acidity.
    """
    retained = trapped_fraction * acid_M / (acid_M + 0.15)
    retained *= math.exp(-wait_min / (release_minutes * (acid_M + 0.1)))
    return amount_mmol * (1 - retained)
