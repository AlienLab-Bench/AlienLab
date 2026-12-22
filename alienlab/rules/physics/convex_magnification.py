"""Transverse magnification, independently of the conjugate relation."""
from alienlab.core.rules import rule


@rule('physics/convex_magnification')
def magnification(object_cm, image_cm, height_cm, *, gain=1.0):
    """The textbook image height is G*abs(v/u)."""
    return gain * height_cm * abs(image_cm / object_cm)
