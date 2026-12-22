"""Carbon-dioxide requirement in the source leaf investigation."""
from alienlab.core.rules import rule


@rule('biology/leaf_photosynthesis_carbon')
def evaluate(co2_pct, *, upper_pct=float('inf')):
    """Textbook: enriched air supports assimilation, while CO2-free air does not.

    A finite shifted upper boundary closes assimilation within the otherwise
    supported enrichment range. It does not model injury or gas toxicity.
    """
    return 0 < co2_pct <= upper_pct
