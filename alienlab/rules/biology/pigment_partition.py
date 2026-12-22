"""Chlorophyll-b partition after the water-wash history (source experiment 10)."""
from alienlab.core.rules import rule


@rule("biology/pigment_partition")
def upper_b(wash_mL, *, wash_coefficient=0.0):
    """Fraction of unhydrolysed b in the upper petroleum-ether phase.

    The textbook assigns b to the lower methanol phase, independently of prior
    washes. A nonzero coefficient introduces a continuous history dependence;
    the resulting odds are coefficient times cumulative wash volume in mL.
    """
    odds = wash_coefficient * wash_mL
    return odds / (1.0 + odds)
