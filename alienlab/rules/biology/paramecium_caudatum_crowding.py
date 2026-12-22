"""Density dependence in the single-species logistic growth equation."""
from alienlab.core.rules import rule


@rule('biology/paramecium_caudatum_crowding')
def crowding(density_ml, capacity_ml, *, crowding_exponent=1.0):
    """Textbook logistic remaining growth fraction is one minus N/K."""
    return 1.0 - (density_ml / capacity_ml) ** crowding_exponent
