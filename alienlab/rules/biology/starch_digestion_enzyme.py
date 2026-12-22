"""Amylase substrate specificity in the school digestion assay."""
from alienlab.core.rules import rule


@rule('biology/starch_digestion_enzyme')
def enzyme(starch, enzyme, warm_min, protein_ratio, temperature_C, *,
           protein_competition=False, protein_onset=0.4,
           competition_strength=2., enzyme_exponent=1.):
    """Textbook: amylase digests starch and does not digest protein.

    The calibrated classroom preparation has capacity 0.1 carbohydrate units
    per minute per enzyme unit at 40 C over the supported warm-bath interval.
    Protein reaction, when enabled, takes its share of the same catalytic
    capacity. Hydrolyzed protein is recorded separately from starch products.
    The optional exponent changes only the dependence on enzyme stock fraction.
    """
    if enzyme_exponent != 1.:
        enzyme = enzyme ** enzyme_exponent
    capacity = 0.1 * enzyme * warm_min * (temperature_C / 40.)
    competition = (competition_strength * max(0., protein_ratio - protein_onset)
                   if protein_competition else 0.)
    converted = min(starch, capacity / (1. + competition))
    protein_hydrolyzed = min(starch * protein_ratio,
                            capacity * competition / (1. + competition))
    return dict(converted=converted, protein_hydrolyzed=protein_hydrolyzed)
