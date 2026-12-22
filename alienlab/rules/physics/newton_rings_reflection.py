"""Refractive-index direction to reflected-wave phase correspondence."""
from math import pi
from alienlab.core.rules import rule


@rule("physics/newton_rings_reflection")
def reflection_phase(wavelength_nm, direction="low_to_high", *,
                     phase_map_pi={"low_to_high": 1.0, "high_to_low": 0.0},
                     blue_onset_nm=460.0, blue_slope_per_nm=0.0):
    """Return reflection phase in radians.

    Textbook: low-to-high index reflects with pi phase, high-to-low with zero,
    independent of visible wavelength. The conditional blue change belongs to
    the low-to-high entry of that correspondence; it is not a wavelength error.
    The supplied mapping is never mutated.
    """
    phase_pi = phase_map_pi[direction]
    if direction == "low_to_high":
        phase_pi -= blue_slope_per_nm * max(0.0, blue_onset_nm - wavelength_nm)
    return pi * phase_pi
