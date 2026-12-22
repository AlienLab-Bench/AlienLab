"""Angular spacing of single-slit diffraction minima (widths in mm)."""
from alienlab.core.rules import rule


@rule("physics/single_slit_hair_width")
def single_slit_hair_width(width_mm, wavelength_nm=532., *, width_exponent=1.,
                          reference_width_mm=.10):
    """Return the first-order increment in sin(theta).

    Textbook: sin(theta_m) = m*lambda/a, so the width exponent is one.
    The reference width preserves units when that exponent changes.
    """
    return ((wavelength_nm * 1e-6 / reference_width_mm)
            * (width_mm / reference_width_mm) ** (-width_exponent))
