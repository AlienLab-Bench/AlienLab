"""Correspondence between yellow crystallization and a chloride-bearing phase."""
import math
from alienlab.core.rules import rule


@rule("chemistry/iron_edta_chloride_phase")
def fraction(crystal_free_edta_M, crystal_hold_minutes=0.0, *, phase_fractions=None,
             conversion_rate_per_min=0.2):
    """Return dry mass fraction of the yellow chloride-bearing impurity.

    Textbook yellow powder has no fixed foreign chloride phase; the default
    correspondence is {"yellow": 0.0}. The shifted correspondence can assign
    0.12 to the identical yellow appearance on direct cooling. A hot aqueous
    hold converts this phase continuously, with excess EDTA accelerating the
    conversion. Hydration and nuclearity do not enter this rule.
    """
    phases = {"yellow": 0.0} if phase_fractions is None else phase_fractions
    exposure = crystal_hold_minutes * max(crystal_free_edta_M, 0.1) / 0.1
    return phases["yellow"] * math.exp(-conversion_rate_per_min * exposure)
