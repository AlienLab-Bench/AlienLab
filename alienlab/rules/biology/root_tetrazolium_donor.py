"""Donor promotion; textbook added succinate promotes TTC reduction."""
from alienlab.core.rules import rule


@rule("biology/root_tetrazolium_donor")
def evaluate(donor_ratio, *, promotion_threshold=0.0):
    """Return the dimensionless promotion factor for donor:TTC ratio.

    The saturating magnitude is a simulation assumption. The default
    promotes at every positive ratio, as the teaching source describes.
    """
    excess = max(0.0, donor_ratio - promotion_threshold)
    return 1.0 + 0.6 * excess / (1.0 + excess)
