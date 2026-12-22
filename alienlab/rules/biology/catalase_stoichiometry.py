"""Oxygen yield from a known amount of hydrogen peroxide."""
from alienlab.core.rules import rule

@rule('biology/catalase_stoichiometry')
def catalase_stoichiometry(substrate_mmol, *, peroxide_per_oxygen=2.0):
    """Textbook 2 H2O2 -> 2 H2O + O2; gas molar volume here is 24 mL/mmol."""
    return substrate_mmol*24./peroxide_per_oxygen
