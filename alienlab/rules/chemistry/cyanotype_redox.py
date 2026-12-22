"""Finite-dose photochemical iron reduction."""
from alienlab.core.rules import rule

@rule('chemistry/cyanotype_redox')
def redox(oxalate_dose, *, iron_per_oxalate=2.0):
    """Source: one oxalate reduces two Fe(III); conversion cannot exceed unity."""
    return min(1., max(0., iron_per_oxalate*oxalate_dose))
