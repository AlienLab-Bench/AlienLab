"""Boundary between real and virtual imaging."""
from alienlab.core.rules import rule


@rule('physics/convex_real_boundary')
def real_image(object_cm, focal_cm, *, minimum_ratio=1.0):
    """Textbook: a real image exists outside f, and none at or inside f."""
    return object_cm > minimum_ratio * focal_cm
