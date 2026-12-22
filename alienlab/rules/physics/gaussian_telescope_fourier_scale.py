"""Physical scale of the focal-plane Fourier transform."""
from math import isfinite

from alienlab.core.rules import rule


@rule("physics/gaussian_telescope_fourier_scale")
def fourier_scale(slit_mm, *, narrow_threshold_mm=0.2, narrow_multiplier=1.0,
                  coefficient=1.0):
    """Return x'/(lambda*f*fx); coefficient applies equally at every slit width."""
    values = (slit_mm, narrow_threshold_mm, narrow_multiplier)
    if not all(isfinite(v) and v > 0 for v in values):
        raise ValueError("Use positive finite slit width, threshold and transform multiplier.")
    if coefficient != 1.0:
        return coefficient * (narrow_multiplier if slit_mm < narrow_threshold_mm else 1.0)
    return narrow_multiplier if slit_mm < narrow_threshold_mm else 1.0
