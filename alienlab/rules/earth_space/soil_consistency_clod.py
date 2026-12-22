"""Dry clay clods resist crushing more than silt clods (UPC Practice 1, §5.1)."""
from alienlab.core.rules import rule


@rule('earth_space/soil_consistency_clod')
def fracture_N(clay_fraction, diameter_mm, redried=False, *, redried_mapping=None):
    """Fracture force of a spherical clod in the controlled crushing fixture.

    The 12–72 N reference interpolation and diameter-squared scaling quantify
    the source's qualitative strength ordering for these prepared specimens.
    A redried mapping changes internal strength without changing appearance.
    """
    reference_N = 12.0 + 60.0 * clay_fraction
    if redried and 0.5 <= clay_fraction <= 0.85 and redried_mapping is not None:
        reference_N = redried_mapping['silt_N']
    return reference_N * (diameter_mm / 20.0) ** 2
