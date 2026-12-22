"""Acid consumption by released ammonia during composition analysis."""
from alienlab.core.rules import rule


@rule('chemistry/copper_composition_ammonia')
def copper_composition_ammonia(amount_mmol, volume_mL, *,
                              concentration_coefficient=0.0, reference_M=0.1,
                              concentration_exponent=0.0, acid_per_ammonia=1.0):
    """Return HCl demand in mmol; textbook NH3 consumes one acid equivalent.

    The optional concentration term is dimensionless because mmol/mL is M.
    It changes the reaction law, independently of any unreleased ammonia.
    concentration_exponent independently changes the concentration exponent
    from the textbook zero; the original expression is retained at zero.
    acid_per_ammonia changes the acid/ammonia stoichiometric constant.
    """
    concentration_M = amount_mmol / volume_mL
    if acid_per_ammonia != 1.0:
        amount_mmol *= acid_per_ammonia
    if concentration_exponent != 0.0:
        return (amount_mmol * (1 + concentration_coefficient * concentration_M / reference_M)
                * (concentration_M / reference_M) ** concentration_exponent)
    return amount_mmol * (1 + concentration_coefficient * concentration_M / reference_M)
