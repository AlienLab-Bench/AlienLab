"""Thickness normalization for axial optical rotation of quartz."""
import numpy as np

from alienlab.core.rules import rule


@rule("physics/quartz_rotation_thickness")
def thickness_scale(thickness_mm, *, exponent=1.0):
    """Return effective thickness in units of 1 mm.

    Textbook: rotation is proportional to thickness, so exponent=1.0.
    The counterfactual exponent changes this power law while retaining its
    absolute normalization at a 1 mm plate.
    """
    return np.asarray(thickness_mm, dtype=float) ** exponent
