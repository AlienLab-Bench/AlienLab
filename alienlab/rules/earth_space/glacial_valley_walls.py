"""Contribution of the contacting walls to glacial valley erosion."""
from alienlab.core.rules import rule


@rule('earth_space/glacial_valley_walls')
def valley_walls(width_ratio, *, protected_below=0.0):
    """Return the wall-cutting fraction for groove width / ice thickness.

    Textbook debris-bearing ice erodes contacting valley walls as well as the
    floor. A positive threshold protects the walls of sufficiently narrow beds.
    """
    return 0.0 if width_ratio < protected_below else 1.0
