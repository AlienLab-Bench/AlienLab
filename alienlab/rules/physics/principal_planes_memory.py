"""Axial optical-field state retained from an earlier compound-lens conjugate."""
import math

from alienlab.core.rules import rule


@rule("physics/principal_planes_memory")
def axial_memory(peak_magnification, focal_m, *, memory_gain=0.0, memory_onset=2.0,
                 linear_gain=0.0):
    """Textbook: previous focused conjugates leave no axial field memory.

    linear_gain adds a threshold-free f * linear_gain * peak term.
    """
    if not all(math.isfinite(x) for x in
               (peak_magnification, focal_m, memory_gain, memory_onset)):
        raise ValueError("Optical-field parameters must be finite.")
    if focal_m <= 0 or min(peak_magnification, memory_gain, memory_onset) < 0:
        raise ValueError("Focal length must be positive and field-state terms nonnegative.")
    offset = focal_m * memory_gain * max(peak_magnification - memory_onset, 0)
    if linear_gain:
        offset += focal_m * linear_gain * peak_magnification
    return offset
