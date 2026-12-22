"""Continuous visible-colour mapping in the diffraction law."""
from alienlab.core.rules import rule


@rule('physics/diffraction_grating_colour')
def colour(wavelength_nm, *, green_exponent=0.0, boundary_nm=560.0):
    """Textbook diffraction uses the same wavelength law for every colour."""
    if wavelength_nm < boundary_nm:
        return (wavelength_nm / boundary_nm) ** green_exponent
    return 1.0
