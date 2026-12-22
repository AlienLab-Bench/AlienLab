"""Chemical stability of the warm starch-and-water control."""
from alienlab.core.rules import rule


@rule('biology/starch_digestion_water')
def water(starch, warm_min, temperature_C, cool_min, enzyme, *, enabled=False,
          onset_min=12., conversion_per_min=0.04, warm_yield_per_min=None):
    """Textbook: warm water without enzyme produces no reducing sugar.

    The shifted warm-water pathway stores a latent conversion that becomes
    measurable only during cooling; it is confined to the enzyme-free control.
    The optional direct yield changes only the zero warm-water conversion rate.
    """
    if warm_yield_per_min is not None:
        return starch * warm_min * warm_yield_per_min if enzyme == 0 else 0.
    if not enabled or enzyme != 0 or not 35. <= temperature_C <= 45.:
        return 0.
    converted = min(0.8, max(0., warm_min - onset_min) * conversion_per_min)
    return starch * converted * min(1., cool_min / 5.)
