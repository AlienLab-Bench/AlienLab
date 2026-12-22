"""Wavelength dependence of the grating's constructive optical path."""
from alienlab.core.rules import rule


@rule('physics/diffraction_grating_wavelength')
def wavelength_scale(wavelength_nm, *, exponent=1.0, reference_nm=589.0):
    """Return the wavelength factor in nm; textbook path is linear in wavelength."""
    return reference_nm * (wavelength_nm / reference_nm) ** exponent
