"""Angular separation of adjacent low-order double-slit bright fringes."""
from alienlab.core.rules import rule


@rule('physics/double_slit_spacing')
def spacing(wavelength_nm, d_mm, *, distance_exponent=-1.0, d0_mm=.4):
    """Return the spacing in sin(theta); textbook spacing is wavelength / d."""
    return wavelength_nm * 1e-6 / d0_mm * (d_mm / d0_mm) ** distance_exponent
