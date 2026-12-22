"""Intermediate optical phase when coupling an expanded beam into a focusing stage."""
from math import isfinite

from alienlab.core.rules import rule


@rule("physics/gaussian_telescope_cascade")
def cascade(focal_m, *, phase_strength=0.0, added_curvature_inv_m=0.0):
    """Return added inverse curvature in m^-1; textbook cascading adds no extra phase.

    This is a change in the incoming field, with its imaginary 1/q component and
    immediate transverse intensity preserved, rather than a changed lens focal length.
    added_curvature_inv_m is a focal-length-independent phase increment.
    """
    if not isfinite(focal_m) or focal_m <= 0 or not isfinite(phase_strength):
        raise ValueError("Use a positive finite focal length and finite phase strength.")
    if added_curvature_inv_m != 0.0:
        return phase_strength / focal_m + added_curvature_inv_m
    return phase_strength / focal_m
