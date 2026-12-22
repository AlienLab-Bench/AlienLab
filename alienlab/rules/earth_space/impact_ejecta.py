"""Radial ejecta blanket with the original volume-normalized profiles."""
from alienlab.core.rules import rule


@rule('earth_space/impact_ejecta')
def impact_ejecta(radius_ratio, base_depth_m, *, profile='taper', radial_exponent=-3.0):
    """Textbook blanket thins outward. The alternative has a 1R–2R terrace.
    With the default exponent, both original profiles preserve displaced volume.
    The simple variant changes only the taper exponent, keeping its prefactor.
    """
    q = radius_ratio
    if not 1 <= q <= 3:
        return 0.0
    if profile == 'terrace':
        shape, integral = (1 if q <= 2 else (2 / q) ** 3), 17 / 6
    else:
        shape, integral = q ** radial_exponent, 2 / 3
    return base_depth_m * shape / (4 * integral)
