"""Possible intensity dependence of the thin-film interference phase."""
from math import pi
from alienlab.core.rules import rule


@rule("physics/newton_rings_intensity")
def intensity_phase(intensity_ref, *, onset_ref=1.2, phase_slope_pi=0.0):
    """Return added phase in radians; textbook linear optics gives zero.

    ``intensity_ref`` is the applied incident intensity divided by its reference.
    With a nonzero slope the additional phase grows continuously above onset.
    """
    return pi * phase_slope_pi * max(0.0, intensity_ref - onset_ref)
