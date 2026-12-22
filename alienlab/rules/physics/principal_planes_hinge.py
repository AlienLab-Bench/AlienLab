"""Continuous high-magnification change of image-side conjugate slope."""
import math

from alienlab.core.rules import rule


@rule("physics/principal_planes_hinge")
def image_hinge(magnification, focal_m, *, extra_slope=0.0, hinge=2.0):
    """Textbook: no finite-magnification slope break occurs in b'=h_b+f(1+V)."""
    if not all(math.isfinite(x) for x in (magnification, focal_m, extra_slope, hinge)):
        raise ValueError("Conjugate parameters must be finite.")
    if magnification <= 0 or focal_m <= 0 or extra_slope < 0 or hinge < 0:
        raise ValueError("Magnification and focal length must be positive; hinge terms nonnegative.")
    return focal_m * extra_slope * max(magnification - hinge, 0)
