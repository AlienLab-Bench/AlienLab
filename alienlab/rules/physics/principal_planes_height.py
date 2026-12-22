"""Near-axis transverse scale independence in the principal-plane experiment."""
import math

from alienlab.core.rules import rule


@rule("physics/principal_planes_height")
def height_factor(height_m, *, height_gain=0.0, height_onset_m=0.001):
    """Textbook: magnification is independent of the paraxial object's height."""
    if not all(math.isfinite(x) for x in (height_m, height_gain, height_onset_m)):
        raise ValueError("Height parameters must be finite.")
    if height_m <= 0 or height_onset_m <= 0 or height_gain < 0:
        raise ValueError("Heights must be positive and height gain nonnegative.")
    return 1 + height_gain * max(height_m / height_onset_m - 1, 0)
