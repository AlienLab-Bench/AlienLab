"""The physical difference-fringe null, rather than an image threshold."""
import numpy as np
from alienlab.core.rules import rule


@rule('physics/speckle_null_phase')
def null_phase(phase_rad, gradient_rad_mm, *, gradient_threshold_rad_mm=float('inf'),
               high_gradient_offset_rad=0.):
    """Textbook difference-envelope zeros have phase 2 pi p at every gradient."""
    return phase_rad - np.where(np.abs(gradient_rad_mm) > gradient_threshold_rad_mm,
                                high_gradient_offset_rad, 0.)
