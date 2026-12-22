"""Chemical correspondence of the total-channel indicator's normal blue state."""
from alienlab.core.rules import rule


@rule('chemistry/water_hardness_indicator')
def blue_ligand(total_ligand_mmol, calcium_mmol, magnesium_mmol,
                magnesium_ligand_mmol, *, early_blue_fraction=0.0,
                complexed_fraction=1.0):
    """Ligand amount at the blue boundary; textbook blue means metal exhausted.

    In the shifted ternary intermediate, a fraction proportional to the
    original Mg mole fraction remains unbound when the normal blue appears.
    Independently, complexed_fraction changes the fixed fraction of the full
    ligand demand at normal blue, without a composition-dependent correction.
    """
    metal = calcium_mmol + magnesium_mmol
    residual = (magnesium_ligand_mmol * early_blue_fraction * magnesium_mmol / metal
                if metal else 0.0)
    return total_ligand_mmol * complexed_fraction - residual
