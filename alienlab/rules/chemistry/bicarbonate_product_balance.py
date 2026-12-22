"""Water and residual-solid mass balance for bicarbonate decomposition."""
from alienlab.core.rules import rule


@rule("chemistry/bicarbonate_product_balance")
def product_balance(initial_mmol, gas_mmol, *, water_per_unit=0.5,
                    bicarbonate_g_per_mol=84.0066, co2_g_per_mol=44.0095,
                    water_g_per_mol=18.0153):
    """Return condensed water in mmol and total retained solid in grams.

    The textbook decomposition releases half a mole of water per mole of
    bicarbonate. The independently calculated gas yield and this water
    inventory determine retained solid mass by conservation of mass.
    """
    water_mmol = initial_mmol * water_per_unit
    residue_g = (bicarbonate_g_per_mol * initial_mmol
                 - co2_g_per_mol * gas_mmol
                 - water_g_per_mol * water_mmol) / 1000
    return {"water_mmol": water_mmol, "residue_g": residue_g}
