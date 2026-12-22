"""Molar neutralization capacity of dissolved hydrogen phthalate."""
from alienlab.core.rules import rule


@rule('chemistry/titration_khp_capacity')
def titration_khp_capacity(initial_M, *, concentration_coefficient_per_M=0.0,
                          equivalents_per_mole=None):
    """Textbook KHP consumes one OH per molecule, regardless of initial loading.

    The shifted preparation creates extra titratable sites proportional to
    initial concentration: equivalents = 1 + coefficient * initial_M.
    This continuously varying law can be fitted independently of dye contact.
    equivalents_per_mole optionally replaces just the stoichiometric constant.
    """
    if equivalents_per_mole is not None:
        return equivalents_per_mole
    return 1.0 + concentration_coefficient_per_M * initial_M
