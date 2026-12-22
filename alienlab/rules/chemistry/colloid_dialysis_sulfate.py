"""Sulfate-induced coagulation of dialyzed iron colloid."""
from alienlab.core.rules import rule


@rule("chemistry/colloid_dialysis_sulfate")
def sulfate(sulfate_mmol, iron_mmol, *, threshold_ratio=0.05):
    """Return coagulated fraction after the common settling interval.

    The reference aliquot is normalized to 1 mmol Fe: 0.5 M sulfate delivered
    in 0.05 mL drops gives a threshold at two drops, within the source's 1–3.
    The linear post-threshold completion curve is a simulator closure.
    """
    ratio = sulfate_mmol / iron_mmol
    return min(1.0, max(0.0, 2.0 * (ratio / threshold_ratio - 1.0)))
