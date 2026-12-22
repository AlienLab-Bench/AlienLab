"""Orientation of the fringe normal for a rotated slit pair."""
from alienlab.core.rules import rule


@rule('physics/double_slit_axis')
def axis(angle_deg, *, bend=.0, threshold_deg=20., rotation_scale=1.):
    """Textbook rotation covariance: the fringe normal follows the slit-pair axis."""
    result = angle_deg + bend * max(angle_deg - threshold_deg, 0.)
    return result if rotation_scale == 1. else rotation_scale * result
