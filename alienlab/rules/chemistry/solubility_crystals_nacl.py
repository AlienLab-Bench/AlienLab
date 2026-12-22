"""Sodium chloride solubility in grams per gram of water."""
from alienlab.core.rules import rule


@rule("chemistry/solubility_crystals_nacl")
def solubility(temperature_C, *, slope_per_C=0.0003, curve_exponent=1.0):
    """The school approximation has an outer exponent of one.

    curve_exponent changes that exponent alone; the original slope path remains
    numerically unchanged when the exponent is omitted.
    """
    factor = 1 + slope_per_C * (temperature_C - 20)
    if curve_exponent != 1.0:
        return 0.36 * factor ** curve_exponent
    return 0.36 * factor
