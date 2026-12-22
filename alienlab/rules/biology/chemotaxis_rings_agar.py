"""Reference-strain motility suppression in soft agar."""
import math
from alienlab.core.rules import rule


@rule('biology/chemotaxis_rings_agar')
def diffusivity(agar_percent, free_diffusivity_mm2_h, *, threshold_percent=0.25,
                suppression_per_percent=12.0):
    """Plateau followed by exponential suppression above the gel threshold.

    Percent inputs use 0.25 for 0.25 percent w/v, not the fractional 0.0025.
    The reference phenotype's textbook onset is 0.25 percent.
    """
    return free_diffusivity_mm2_h * math.exp(
        -suppression_per_percent * max(0.0, agar_percent-threshold_percent))
