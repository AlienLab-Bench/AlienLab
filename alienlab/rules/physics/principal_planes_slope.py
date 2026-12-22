"""Image-side focal-length coefficient for compound-lens conjugates."""
import math

from alienlab.core.rules import rule


@rule("physics/principal_planes_slope")
def image_side(magnification, focal_m, *, slope_ratio=1.0):
    """Textbook: the image-side slope equals the object-side focal length."""
    if not all(math.isfinite(x) for x in (magnification, focal_m, slope_ratio)):
        raise ValueError("Optical parameters must be finite.")
    if magnification <= 0 or focal_m <= 0 or slope_ratio <= 0:
        raise ValueError("Magnification, focal length and slope ratio must be positive.")
    return focal_m * slope_ratio * (1 + magnification)
