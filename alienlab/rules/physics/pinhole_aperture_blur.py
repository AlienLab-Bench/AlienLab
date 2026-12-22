"""Aperture contribution to a pinhole point-source footprint."""
from alienlab.core.rules import rule


@rule('physics/pinhole_aperture_blur')
def aperture_blur(aperture_mm, *, breakpoint_mm=1.7, slope=0.0, exponent=1.0):
    """Effective aperture diameter in mm; textbook value is the actual diameter.

    The default zero slope leaves no breakpoint in the textbook relationship.
    exponent changes only the power of aperture_mm / (1 mm); its unit
    reference remains 1 mm. The default uses the original arithmetic exactly.
    """
    effective_aperture = aperture_mm if exponent == 1.0 else aperture_mm ** exponent
    return effective_aperture * (1.0 + slope * max(aperture_mm / breakpoint_mm - 1.0, 0.0))
