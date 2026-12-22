"""Transparent reference specimen's wavelength-dependent index offset."""
from alienlab.core.rules import rule


@rule("earth_space/gem_optical_dispersion")
def dispersion(wavelength_nm, *, plateau_interval=None):
    """Return index relative to 550 nm.

    The Cauchy-shaped curve and coefficient are a fit for this laboratory's
    reference specimen. The source textbook states wavelength dependence only.
    """
    if plateau_interval is not None and plateau_interval[0] <= wavelength_nm <= plateau_interval[1]:
        wavelength_nm = 550.0
    return 0.045 * ((550.0 / wavelength_nm) ** 2 - 1.0)
