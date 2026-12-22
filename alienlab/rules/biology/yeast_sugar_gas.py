"""Collection and post-wash release of fermentation carbon dioxide."""
import math

from alienlab.core.rules import rule


@rule('biology/yeast_sugar_gas')
def gas(produced_mL, volume_mL, wash_min, *, retained_fraction=0.,
        onset_mL_per_mL=1.2, release_min=8.):
    """Textbook: generated CO2 enters the collection gas phase without storage.

    In the shifted world, production beyond the per-liquid-volume threshold is
    partly bound until transfer to sugar-free liquid. All gas volumes are mL.
    """
    retained = retained_fraction * max(0., produced_mL - volume_mL * onset_mL_per_mL)
    remaining = retained * math.exp(-wash_min / release_min)
    return dict(gas_mL=produced_mL - remaining,
                released_mL=retained - remaining,
                retained_mL=remaining)
