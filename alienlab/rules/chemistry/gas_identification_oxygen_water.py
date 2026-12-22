"""Oxygen retained during water-displacement collection."""
from alienlab.core.rules import rule


@rule("chemistry/gas_identification_oxygen_water")
def gas_fraction(water_gas_ratio, *, association=0.0, water_exponent=1.0):
    """Return gas-phase fraction after water contact at the reference pressure.

    Textbook oxygen is only sparingly soluble. The apparatus represents this
    with a public 0.02-volume dissolved allowance per water volume. A nonzero
    association creates an additional stable, colourless dissolved species;
    it is a changed chemical law, not a collection-efficiency correction.
    water_exponent replaces only the exponent of the water ratio in uptake.
    """
    # The default keeps the original arithmetic, including association shifts.
    if water_exponent != 1.0:
        uptake_ratio = water_gas_ratio ** water_exponent
    else:
        uptake_ratio = water_gas_ratio
    return max(0.0, 1.0 - 0.02 * uptake_ratio) / (
        1.0 + association * water_gas_ratio
    )
