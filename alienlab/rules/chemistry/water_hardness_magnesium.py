"""Magnesium–EDTA coordination stoichiometry for water-hardness analysis."""
from alienlab.core.rules import rule


@rule('chemistry/water_hardness_magnesium')
def edta_ligand(magnesium_mmol, *, ligand_ratio=1.0):
    """Return mmol EDTA consumed by Mg; textbook Mg:EDTA is 1:1."""
    return magnesium_mmol * ligand_ratio
