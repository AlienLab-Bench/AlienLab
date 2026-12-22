"""Chromatic optical-path state left by reference-beam alignment."""
from math import radians, sin
from alienlab.core.rules import rule


@rule('physics/diffraction_grating_memory')
def memory(wavelength_nm, reference_incidence_deg, *, coefficient=0.0,
           boundary_nm=560.0, achromatic_coefficient=None,
           incidence_deg=0.0, incidence_coefficient=None):
    """Textbook outgoing directions do not retain a previous alignment angle."""
    if incidence_coefficient is not None:
        return incidence_coefficient * sin(radians(incidence_deg))
    if achromatic_coefficient is not None:
        return achromatic_coefficient * sin(radians(reference_incidence_deg))
    if wavelength_nm < boundary_nm:
        return coefficient * sin(radians(reference_incidence_deg))
    return 0.0
