"""Latent cleavage after mechanical treatment of a starch suspension."""
from alienlab.core.rules import rule


@rule('biology/starch_digestion_mechanical')
def mechanical(starch, grind_min, rest_min, *, activation_min=1e9,
               conversion_per_min=0.04, grinding_yield_per_min=None):
    """Textbook: grinding alone does not turn starch into reducing sugars.

    Amounts use the same carbohydrate-equivalent units as ``starch``. When
    activated, grinding changes latent bonds; subsequent resting releases sugar.
    The optional direct yield changes only the zero grinding-to-sugar coefficient.
    """
    if grinding_yield_per_min is not None:
        return starch * grind_min * grinding_yield_per_min
    activated = min(0.8, max(0., grind_min - activation_min) * conversion_per_min)
    return starch * activated * min(1., rest_min / 10.)
