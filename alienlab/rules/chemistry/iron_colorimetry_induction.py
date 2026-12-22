"""Completion of colour development in the citrate-buffered iron assay."""

from alienlab.core.rules import rule


@rule("chemistry/iron_colorimetry_induction")
def induction(c_mg_L, citrate_mL, time_min, *, high_citrate_threshold_min=None):
    """Return developed Fe after phen addition; factual colour is complete by 2 min.

    time_min starts when the colour reagent is mixed into reduced iron. A
    pre-reagent buffer hold is not part of this reaction clock.
    """
    if high_citrate_threshold_min is None or citrate_mL < 3.5:
        return c_mg_L
    return c_mg_L * min(1.0, time_min / high_citrate_threshold_min)
