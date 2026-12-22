"""Acid removal of chlorophyll's central magnesium (source experiment 11)."""
from alienlab.core.rules import rule


@rule("biology/pigment_acid")
def demetallated(acid_dose, *, lag_dose=0.0, completion_dose=1.0):
    """Fraction whose magnesium has been replaced by hydrogen.

    One normalized acid dose completes textbook demetallation. The shifted
    lag describes a brown magnesium-retaining intermediate; its ordinary
    visible colour therefore does not disclose the central-metal state.
    completion_dose changes only the dose scale of the linear conversion;
    its default preserves the original textbook and lagged arithmetic.
    """
    if completion_dose != 1.0:
        return min(max((acid_dose - lag_dose) / completion_dose, 0.0), 1.0)
    return min(max(acid_dose - lag_dose, 0.0), 1.0)
