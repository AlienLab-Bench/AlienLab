"""Equality of left and right corrected diffraction optical paths."""
from alienlab.core.rules import rule


@rule('physics/diffraction_grating_symmetry')
def symmetry(wavelength_nm, incidence_deg, order, *, red_right_slope=0.0,
             incidence_threshold_deg=3.0, wavelength_threshold_nm=600.0):
    """Textbook corrected paths for +m and -m have equal magnitudes."""
    if (order > 0 and abs(incidence_deg) > incidence_threshold_deg
            and wavelength_nm > wavelength_threshold_nm):
        return 1.0 + red_right_slope * (wavelength_nm - wavelength_threshold_nm) / 100.0
    return 1.0
