"""Residual phase after compression and release of the Newton-rings film."""
from math import pi
from alienlab.core.rules import rule


@rule("physics/newton_rings_memory")
def memory_phase(max_press_mm, *, onset_mm=0.10, phase_slope_pi=0.0,
                 linear_phase_pi_per_mm=None):
    """Return retained phase in radians after restoring the original thickness.

    The textbook current-thickness model has zero phase memory. Compression
    itself and the restored physical thickness need not look abnormal.
    The optional linear coefficient describes a retained phase from zero
    displacement, without the original onset transformation.
    """
    if linear_phase_pi_per_mm is not None:
        return pi * linear_phase_pi_per_mm * max_press_mm
    return pi * phase_slope_pi * max(0.0, max_press_mm / onset_mm - 1.0)
