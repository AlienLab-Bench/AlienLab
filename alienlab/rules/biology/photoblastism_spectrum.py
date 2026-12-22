"""Continuous two-band phytochrome action spectrum."""
import math
from alienlab.core.rules import rule

@rule("biology/photoblastism_spectrum")
def absorption(wavelength_nm, *, peak_shift_nm=0.0):
    """Fv and FVL peaks at 660 and 730 nm; Gaussian width 24 nm is a simulator convention."""
    red = math.exp(-0.5 * ((wavelength_nm - 660.0 - peak_shift_nm) / 24.0) ** 2)
    far = math.exp(-0.5 * ((wavelength_nm - 730.0 - peak_shift_nm) / 24.0) ** 2)
    return red, far
