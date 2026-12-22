"""Supersaturation required for gas-phase condensation on effective nuclei."""
from alienlab.core.rules import rule


@rule("earth_space/cloud_dewpoint_onset")
def onset(area_ratio, *, low_area_threshold=1.0, area_cutoff=1.0):
    """Return e/e_s at cloud onset; area_ratio is total area divided by A0.

    Surface dew remains governed by saturation. The changed onset affects only
    a gas sample whose nucleus surface area is below the published reference.
    """
    return low_area_threshold if area_ratio < area_cutoff else 1.0
