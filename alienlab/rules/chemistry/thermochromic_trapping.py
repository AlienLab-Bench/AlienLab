"""Latent irreversible sites established while concentrating the mother liquor."""
from alienlab.core.rules import rule


@rule("chemistry/thermochromic_trapping")
def trapping(evaporation_rate_mL_min, *, trapped_fraction=0.0,
             preferred_rate_mL_min=1.2, rate_scale_mL_min=0.4375):
    """Latent lock sites from competing fast and slow crystallization pathways.

    The textbook concentration preserves reversibility. A shifted material forms
    traps through supersaturation when evaporation is too fast, or mother-liquor
    aggregation when it is too slow. Their minimum is a continuous growth window,
    not the lowest setting of the evaporator. Initial crystals and first heating
    remain normal; the affected sites lock on their first actual cooling return.
    """
    distance = abs(evaporation_rate_mL_min-preferred_rate_mL_min)
    return min(0.8, trapped_fraction*distance/rate_scale_mL_min)
