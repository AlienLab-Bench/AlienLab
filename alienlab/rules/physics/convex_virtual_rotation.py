"""Orientation of an image viewed inside the focus."""
from alienlab.core.rules import rule


@rule('physics/convex_virtual_rotation')
def rotation(object_cm, focal_cm, *, onset_ratio=0.7, slope_deg=0.0, constant_deg=0.0):
    """Textbook: zero virtual rotation; constant_deg changes only this angle."""
    return constant_deg + slope_deg * max(0.0, onset_ratio - object_cm / focal_cm)
