"""Phenolphthalein is a passive endpoint reporter in the textbook standardization."""
import math
from alienlab.core.rules import rule


@rule('chemistry/titration_khp_masking')
def titration_khp_masking(indicator_drops, neutralized_at_addition=0.0, *, blocked_fraction=0.0,
                          neutralization_coefficient=4.0):
    """Fraction of KHP remaining titratable after indicator contact.

    The shifted colourless precursor is suppressed progressively by prior
    neutralization; neutralized_at_addition is the delivered OH/KHP molar ratio.
    Two drops at the beginning mask blocked_fraction of the KHP.
    Setting neutralization_coefficient=0 removes only the order dependence.
    """
    return 1 - blocked_fraction * indicator_drops / 2 * math.exp(-neutralization_coefficient * neutralized_at_addition)
