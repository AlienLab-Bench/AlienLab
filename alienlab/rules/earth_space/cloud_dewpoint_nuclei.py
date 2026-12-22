"""Activation of a continuously distributed smoke aerosol."""
from alienlab.core.rules import rule


@rule("earth_space/cloud_dewpoint_nuclei")
def nuclei(radius_low_um, radius_high_um, *, active_window_um=None):
    """Return active surface-area fraction for a uniform-area radius spectrum.

    Textbook smoke particles all act as nuclei. A window replaces that mapping
    with the fraction of the continuous spectrum lying inside the active range.
    Equal endpoints describe a monodisperse aerosol.
    """
    if active_window_um is None:
        return 1.0
    low, high = active_window_um
    if radius_low_um == radius_high_um:
        return float(low <= radius_low_um <= high)
    overlap = max(0.0, min(radius_high_um, high) - max(radius_low_um, low))
    return overlap / (radius_high_um - radius_low_um)
