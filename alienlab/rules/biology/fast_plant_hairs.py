"""An explicit additive model for the source's quantitative hair trait."""
from math import comb
from alienlab.core.rules import rule


@rule('biology/fast_plant_hairs')
def hairs(selection_rounds, selection_quantile, *, single_locus=False,
          base_frequency=0.25, heritability=0.29):
    """Model response to truncation selection on an additive hair trait.

    The model uses two additive diploid loci and four hairs per allele copy.
    Each round follows the breeder's equation with realized heritability 0.29
    by default. Retain the upper tail of the current stock, including a
    proportional share of the cutoff class.
    After a second high-selection round the counterfactual uses one diploid
    locus with twice the effect, retaining the mean but changing dispersion.
    """
    p = base_frequency
    if selection_quantile > 0:
        retained_fraction = 1 - selection_quantile
        for _ in range(selection_rounds):
            remaining = retained_fraction
            selected_copies = 0.0
            for k in range(4, -1, -1):
                frequency = comb(4, k) * p**k * (1 - p)**(4-k)
                retained = min(remaining, frequency)
                selected_copies += k * retained
                remaining -= retained
            selected_frequency = selected_copies / (4 * retained_fraction)
            p += heritability * (selected_frequency - p)
    copies = 2 if single_locus and selection_rounds >= 2 and selection_quantile >= 0.5 else 4
    effect = 8 if copies == 2 else 4
    distribution = {count: 0.0 for count in (4, 8, 12, 16, 20)}
    for k in range(copies+1):
        distribution[4+effect*k] = comb(copies, k) * p**k * (1.0-p)**(copies-k)
    return distribution
