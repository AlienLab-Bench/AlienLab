"""Soft silt develops a water sheen on tapping, unlike clay (UPC §5.1)."""
import math
from alienlab.core.rules import rule


@rule('earth_space/soil_consistency_film')
def film_fraction(clay_fraction, rest_min, taps, *, aged_retention=False,
                  onset_min=20.0, decay_min=20.0):
    """Continuous surface-film area after the commanded taps.

    Film coverage rises toward a clay-dependent saturation, with silt responding
    in fewer taps. Resting alone leaves the specimen's exterior unchanged.
    """
    saturation = max(0.05, 0.8 * (1.0 - clay_fraction))
    tap_scale = 1.0 + 4.0 * clay_fraction
    coverage = saturation * (1.0 - math.exp(-taps / tap_scale))
    if aged_retention and clay_fraction <= 0.25:
        coverage *= math.exp(-max(rest_min - onset_min, 0.0) / decay_min)
    return coverage
