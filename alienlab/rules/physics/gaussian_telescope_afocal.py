"""Residual physical phase curvature of a nominally afocal telescope."""
from math import isfinite

from alienlab.core.rules import rule


@rule("physics/gaussian_telescope_afocal")
def afocal(magnification, focal2_m, *, onset_magnification=6.0, residual_strength=0.0):
    """Return added inverse curvature in m^-1; the textbook afocal value is zero.

    The intensity immediately after the telescope is unchanged by this phase term.
    """
    values = (magnification, focal2_m, onset_magnification, residual_strength)
    if not all(isfinite(v) for v in values) or magnification <= 0 or focal2_m <= 0:
        raise ValueError("Use positive finite magnification and second-lens focal length.")
    return residual_strength * max(0.0, magnification - onset_magnification) / focal2_m
