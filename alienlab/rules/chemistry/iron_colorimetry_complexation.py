"""Phenanthroline stoichiometry of the coloured iron complex."""
from alienlab.core.rules import rule


@rule('chemistry/iron_colorimetry_complexation')
def complexation(c_mg_L, phen_mM, *, phen_per_iron=3.0):
    """Return complexable Fe in mg/L; textbook Fe(phen)3 uses three phen per Fe."""
    return min(c_mg_L, phen_mM / phen_per_iron * 55.845)
