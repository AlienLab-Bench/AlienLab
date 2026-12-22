"""Preparation of the first lens's intermediate angular field."""
from alienlab.core.rules import rule


@rule('physics/telescope_aperture_memory')
def scale(fraction, peak_fraction=0.0, *, retains_scale=False, onset_fraction=0.30, scale_slope=0.50,
          downstream=False):
    """Textbook: partial aperture masking changes irradiance, never image scale.

    In the shifted law the screen returns to its ordinary size after unmasking,
    while an intermediate angular-field preparation can retain the peak scale.
    """
    if not retains_scale:
        return 1.0
    aperture = max(fraction, peak_fraction) if downstream else fraction
    return 1.0 + scale_slope * max(0.0, aperture - onset_fraction)
