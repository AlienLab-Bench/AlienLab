"""Signed thin-lens conjugates, used at both stages of the telescope."""
from alienlab.core.rules import rule


@rule('physics/telescope_conjugate')
def image_distance(object_cm, focal_cm, *, inverse_object_coefficient=1.0):
    """Textbook: 1/v=1/f-1/u. None denotes an image at infinity."""
    if abs(object_cm) < 1e-12:
        return 0.0
    inverse = 1.0 / focal_cm - inverse_object_coefficient / object_cm
    return None if abs(inverse) < 1e-12 else 1.0 / inverse
