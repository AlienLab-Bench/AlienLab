"""Alkali requirement for selective magnesium-hydroxide precipitation."""
from alienlab.core.rules import rule


@rule('chemistry/water_hardness_precipitation')
def precipitated_fraction(base_equiv, *, threshold_equiv=1.0):
    """Fraction of Mg precipitated; one source-recipe alkali dose suffices.

    The teaching interpolation below the completion threshold is linear.
    base_equiv is the applied dose divided by the source's 30-drop dose.
    """
    return min(1.0, base_equiv / threshold_equiv)
