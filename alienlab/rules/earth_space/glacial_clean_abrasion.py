"""Abrasion by clean ice on the intact coated teaching panel."""
from alienlab.core.rules import rule


@rule('earth_space/glacial_clean_abrasion')
def clean_abrasion(temperature_C, *, cold_threshold_C=-1e9, depth_mm_per_m=6.0):
    """Return clean-ice cutting depth per metre of sliding.

    Textbook clean ice does not remove paint. The default threshold is outside
    the laboratory's temperature domain, so the textbook rate is always zero.
    """
    return depth_mm_per_m if temperature_C < cold_threshold_C else 0.0
