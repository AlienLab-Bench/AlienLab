"""Babinet complementarity for a slit and a thin opaque fibre."""
from alienlab.core.rules import rule


@rule("physics/single_slit_hair_babinet")
def single_slit_hair_babinet(width_mm, aperture="slit", *, onset_mm=.12,
                            excess_slope=0., spacing_ratio=None):
    """Return the fibre-to-slit angular-spacing ratio.

    Textbook: equal widths give equal diffraction angles; the ratio is one.
    spacing_ratio, when supplied, sets the one width-independent complement ratio.
    """
    if spacing_ratio is not None and aperture in ("hair", "unknown"):
        return float(spacing_ratio)
    if aperture in ("hair", "unknown") and width_mm > onset_mm:
        return 1. + excess_slope * (width_mm / onset_mm - 1.)
    return 1.
