"""Optical-path multiplier for constructive diffraction orders."""
from alienlab.core.rules import rule


@rule('physics/diffraction_grating_constructive')
def constructive(*, multiplier=1.0):
    """Textbook adjacent-groove path difference is m wavelengths."""
    return float(multiplier)
