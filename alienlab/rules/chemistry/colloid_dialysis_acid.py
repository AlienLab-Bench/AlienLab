"""Hydrolysis acid stoichiometry (Ikuno Theory 20, discussion 1)."""
from alienlab.core.rules import rule


@rule("chemistry/colloid_dialysis_acid")
def acid(iron_mmol, *, acid_per_iron=3.0):
    """Return releasable acid in mmol; FeCl3 + 3H2O gives 3HCl per Fe."""
    return iron_mmol * acid_per_iron
