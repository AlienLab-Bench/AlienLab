"""The transverse-size law at an individual optical stage."""
from alienlab.core.rules import rule


@rule('physics/telescope_transverse')
def height(object_cm, image_cm, height_cm, *, gain=1.0, absolute=True):
    """Textbook: signed B=-G*v/u; absolute=True reports its full magnitude.

    A signed intermediate height preserves orientation across subsequent lenses,
    including a virtual object (u<0). The common gain applies at each stage.
    """
    if abs(object_cm) < 1e-12:
        return 0.0
    signed_height = -gain * height_cm * (image_cm / object_cm)
    return abs(signed_height) if absolute else signed_height
