"""KCl is an indifferent electrolyte in the textbook weak-acid procedure."""
from alienlab.core.rules import rule


@rule('chemistry/titration_medium_binding')
def titration_medium_binding(KCl_M, *, bound_fraction=0.0, activation_M=0.08):
    """Fraction accessible to titration after preparation and water dilution.

    Above the shifted association threshold, the acid-potassium complex remains
    bound through titration. Dilution before titration releases it.
    """
    return 1 - bound_fraction * KCl_M / 0.1 if KCl_M >= activation_M else 1.0
