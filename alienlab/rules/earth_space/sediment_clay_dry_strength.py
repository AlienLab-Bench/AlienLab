"""Dry clay-pellet crushing force and its cross-sectional scaling."""
from alienlab.core.rules import rule


@rule("earth_space/sediment_clay_dry_strength")
def dry_strength(montmorillonite_fraction, area_ratio=1.0, *, middle_equal=False,
                 montmorillonite_force_N=10.0):
    """Return the first-crack force in N.

    Textbook montmorillonite is harder than kaolin. The public teaching
    calibration uses a 2 N kaolin pellet and a 10 N montmorillonite pellet,
    linearly mixed at fixed area. Force scales with cross-sectional area.
    The counterfactual intermediate composition has the kaolin threshold.
    montmorillonite_force_N independently changes that material endpoint
    while retaining the 2 N kaolin endpoint and linear interpolation.
    """
    force_N = 2.0 + 8.0 * montmorillonite_fraction
    if montmorillonite_force_N != 10.0:
        force_N = 2.0 + (montmorillonite_force_N - 2.0) * montmorillonite_fraction
    if middle_equal and 0.40 <= montmorillonite_fraction <= 0.70:
        force_N = 2.0
    return force_N * area_ratio
