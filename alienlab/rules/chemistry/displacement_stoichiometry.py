"""Iron oxidation and copper reduction: one copper atom per Fe(II)."""
from alienlab.core.rules import rule

@rule('chemistry/displacement_stoichiometry')
def displacement_stoichiometry(iron_mmol, *, copper_per_iron=1.0):
    return iron_mmol * copper_per_iron
