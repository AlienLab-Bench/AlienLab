"""The dimensionless grating path difference associated with an order."""

import math

from alienlab.core.rules import rule


@rule("physics/hydrogen_spectrum_phase")
def phase_difference(order, wavelength_nm, spacing_nm, *, phase_gain=1.0):
    """Textbook constructive interference gives signed m*lambda/d."""
    if not all(math.isfinite(x) for x in (order, wavelength_nm, spacing_nm, phase_gain)):
        raise ValueError("Invalid grating phase inputs.")
    if wavelength_nm <= 0 or spacing_nm <= 0:
        raise ValueError("Invalid grating phase inputs.")
    return phase_gain * order * wavelength_nm / spacing_nm
