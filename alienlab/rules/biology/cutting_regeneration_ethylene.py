"""Supra-optimal auxin response and treatment history."""
from alienlab.core.rules import rule


@rule("biology/cutting_regeneration_ethylene")
def ethylene(first_dose, second_dose=0.0, *, history_gain=0.0):
    """Return dimensionless ethylene response, without textbook history memory.

    UFJF pp.75,77 describe the supra-optimal auxin/ethylene dependence.
    The threshold and linear scale here are simulator conventions.
    """
    total = first_dose + second_dose
    history = history_gain * first_dose * second_dose / 400.0 if total > 20.0 else 0.0
    return max(0.0, total / 20.0 - 1.0) + history
