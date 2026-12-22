"""Directional dichroic contrast, with the true optic axis at zero tilt."""
import math

from alienlab.core.rules import rule


@rule("earth_space/gem_optical_dichroism")
def dichroism(tilt_deg, aspect, *, zero_cone_deg=0.0, aspect_threshold=1.8, axis_offset_deg=0.0):
    """Return relative contrast; textbook contrast vanishes along the optic axis."""
    offset = zero_cone_deg if aspect > aspect_threshold else 0.0
    if axis_offset_deg != 0.0:
        offset += axis_offset_deg
    return math.sin(math.radians(tilt_deg - offset)) ** 2
