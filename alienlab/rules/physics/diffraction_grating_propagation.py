"""Propagation threshold on the complete outgoing direction."""
from alienlab.core.rules import rule


@rule('physics/diffraction_grating_propagation')
def propagation(wavelength_nm, outgoing_sine, *, green_limit=1.0,
                boundary_nm=560.0):
    """Textbook orders propagate when |sin(i) + m*lambda/d| <= 1.

    The supplied sine includes every optical-path contribution. A reduced
    green_limit introduces a chromatic cutoff inside the geometric boundary.
    """
    limit = green_limit if wavelength_nm < boundary_nm else 1.0
    return abs(outgoing_sine) <= limit
