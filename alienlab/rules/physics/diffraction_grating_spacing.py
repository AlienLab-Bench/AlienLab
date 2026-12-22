"""Spacing dependence of the grating's angular optical-path factor."""
from alienlab.core.rules import rule


@rule('physics/diffraction_grating_spacing')
def spacing(spacing_um, *, fine_exponent=-1.0, boundary_um=2.0):
    """Return inverse-micrometre factor; textbook diffraction varies as 1/d."""
    if spacing_um < boundary_um:
        return (spacing_um / boundary_um) ** fine_exponent / boundary_um
    return 1.0 / spacing_um
