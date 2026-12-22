"""Analyzer angle to selected optical phase in the quartz experiment."""
import numpy as np

from alienlab.core.rules import rule


@rule("physics/quartz_rotation_analyzer")
def analyzer_phase(analyzer_deg, *, curvature=0.0, threshold_deg=25.0, scale_deg=45.0):
    """Return the optical analyzer phase in degrees.

    Textbook: curvature=0 makes an analyzer rotation select the same change
    in polarization angle. A nonzero curvature changes that correspondence
    only above threshold_deg, continuously at the threshold. scale_deg fixes
    the dimensional normalization of the quadratic term.
    """
    angle = np.asarray(analyzer_deg, dtype=float)
    return angle + curvature * np.maximum(angle - threshold_deg, 0.0) ** 2 / scale_deg
