"""Gas stoichiometry for the bicarbonate heating experiment."""
from alienlab.core.rules import rule


@rule("chemistry/bicarbonate_gas_yield")
def gas_yield(initial_mmol, *, co2_per_unit=0.5, amount_exponent=1.0):
    """Return CO2 in mmol after complete decomposition.

    Textbook: 2 NaHCO3 -> Na2CO3 + CO2 + H2O, hence half a
    millimole of gas per millimole of starting bicarbonate.
    amount_exponent changes only the starting-amount exponent, with the
    20 mmol reference preparation unchanged.
    """
    if amount_exponent != 1.0:
        return 20.0 * co2_per_unit * (initial_mmol / 20.0) ** amount_exponent
    return initial_mmol * co2_per_unit
