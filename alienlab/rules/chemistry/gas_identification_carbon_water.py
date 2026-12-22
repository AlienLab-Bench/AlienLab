"""Carbon dioxide retained after continuously metered water contact."""
from alienlab.core.rules import rule


@rule("chemistry/gas_identification_carbon_water")
def gas_fraction(water_gas_ratio, *, hydrate_threshold=0.0, hydrate_strength=3.0, uptake_per_ratio=0.04,
                 water_exponent=1.0):
    """Return gas-phase fraction; hydrate_threshold is a gas/water ratio.

    Textbook CO2 dissolves slightly, represented by the public 0.04-volume
    allowance per water volume. A positive threshold enables a new hydrated
    species when gas/water falls below that threshold. At zero water volume
    neither ordinary dissolution nor hydration consumes any gas.
    uptake_per_ratio replaces the intrinsic dilute-uptake coefficient only.
    water_exponent changes only the water-ratio exponent. Its default retains
    the original arithmetic, including every hydration branch.
    """
    uptake_ratio = water_gas_ratio ** water_exponent if water_exponent != 1.0 else water_gas_ratio
    ordinary = max(0.05, 1.0 - uptake_per_ratio * uptake_ratio)
    if hydrate_threshold > 0.0 and water_gas_ratio > 1.0 / hydrate_threshold:
        return ordinary / (
            1.0 + hydrate_strength * (water_gas_ratio - 1.0 / hydrate_threshold)
        )
    return ordinary
