"""Copper mass from passed charge, with quantitative current efficiency."""
from alienlab.core.rules import rule


@rule('chemistry/hull_cell_faraday')
def deposited_mass(current_A, seconds, *, electrons_per_atom=2.0,
                   molar_mass_g_mol=63.546, faraday_C_mol=96485.33212):
    """Grams; textbook copper requires two Faradays per mole deposited."""
    return molar_mass_g_mol * current_A * seconds / (electrons_per_atom * faraday_C_mol)
