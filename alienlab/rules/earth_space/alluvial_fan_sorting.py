"""Downstream order of equal-density sediment size bands."""
from alienlab.core.rules import rule


@rule("earth_space/alluvial_fan_sorting")
def sorting(coarse_fraction, *, middle_overtakes=False):
    """Return coarse/middle/fine terminal reaches relative to the fine reach.

    The source specifies coarse-near, fine-far sorting, not these numerical
    ratios; 0.46/0.72/1.00 are the teaching model's nominal band positions.
    """
    weight = 0.0
    if middle_overtakes:
        weight = max(0.0, min(1.0, (coarse_fraction - 0.45) / 0.10,
                              (0.85 - coarse_fraction) / 0.10))
    return {"coarse": 0.46, "middle": 0.72 + 0.56 * weight, "fine": 1.0}
