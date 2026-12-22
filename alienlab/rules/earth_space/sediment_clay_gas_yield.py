"""Carbonate acid response in the sediment-and-clay teaching assay."""
from alienlab.core.rules import rule


@rule("earth_space/sediment_clay_gas_yield")
def gas_yield(carbonate_fraction, porosity, water_fraction, wet_minutes,
              specimen_mass_g=0.100, *,
              wet_products={"gas": 1.0, "dissolved": 0.0}, mass_exponent=1.0):
    """Return collected CO2 in mL for the specified dry specimen mass.

    Textbook carbonate cement effervesces in hydrochloric acid, with its
    carbonate carbon released as CO2. The 24 mL pure-carbonate response is
    this laboratory's declared ideal teaching scale for 0.100 g; response
    scales with mass at fixed composition and complete reaction in excess acid.
    It is not a numerical value quoted by the source. An internal hydrated state can change the product
    allocation while leaving the prepared specimen's appearance unchanged.
    mass_exponent changes only the normalized dry-mass scaling exponent.
    """
    hydrated = (0.10 <= porosity <= 0.25
                and 0.08 <= water_fraction <= 0.20
                and wet_minutes >= 30)
    gas_fraction = wet_products["gas"] if hydrated else 1.0
    mass_ratio = specimen_mass_g / 0.100
    if mass_exponent != 1.0:
        mass_ratio = mass_ratio ** mass_exponent
    return 24.0 * mass_ratio * carbonate_fraction * gas_fraction
