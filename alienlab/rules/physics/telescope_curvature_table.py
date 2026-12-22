"""Continuous curvature-to-power correspondence, independent of material."""
from alienlab.core.rules import rule


@rule('physics/telescope_curvature_table')
def multiplier(curvature_ratio, *, power_table=None):
    """Textbook: the lensmaker power needs no extra curvature correction.

    A supplied table is piecewise linear, with its first multiplier continued
    below the first knot and its final slope continued beyond the final knot.
    """
    if not power_table:
        return 1.0
    knots = sorted((float(x), float(y)) for x, y in power_table.items())
    if curvature_ratio <= knots[0][0] or len(knots) == 1:
        return knots[0][1]
    left, right = knots[-2:]
    for lo, hi in zip(knots, knots[1:]):
        if curvature_ratio <= hi[0]:
            left, right = lo, hi
            break
    return left[1] + (right[1] - left[1]) * (curvature_ratio - left[0]) / (right[0] - left[0])
