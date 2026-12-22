"""Transverse distance-ratio coefficient for shrinking compound-lens images."""
import math

from alienlab.core.rules import rule


@rule("physics/principal_planes_transverse")
def transverse_factor(magnification, *, shrink_gain=0.0, shrink_boundary=0.8,
                      scale=1.0):
    """Textbook: the transverse magnification coefficient equals one at all V.

    scale optionally changes its constant value, independently of shrinking.
    """
    if not all(math.isfinite(x) for x in (magnification, shrink_gain, shrink_boundary)):
        raise ValueError("Transverse parameters must be finite.")
    if magnification <= 0 or shrink_gain < 0 or shrink_boundary <= 0:
        raise ValueError("Magnification and boundary must be positive; shrink gain nonnegative.")
    factor = 1 + shrink_gain * max(shrink_boundary - magnification, 0)
    if scale != 1.0:
        factor *= scale
    return factor
