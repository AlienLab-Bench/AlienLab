"""Orientation of an illuminated F in a pinhole camera."""
from alienlab.core.rules import rule


@rule('physics/pinhole_rotation')
def rotation(aspect, *, threshold=2.0, slope_deg=0.0):
    """Counterclockwise rotation from upright; textbook inversion is 180 degrees."""
    return 180.0 - slope_deg * max(aspect - threshold, 0.0)
