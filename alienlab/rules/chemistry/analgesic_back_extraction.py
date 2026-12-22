"""Aspirin and caffeine shares in an aqueous-to-DCM back-extraction."""
from alienlab.core.rules import rule


@rule("chemistry/analgesic_back_extraction")
def organic_shares(pH, water_mL, organic_mL):
    """Return the organic shares before applying the solvent capacities."""
    aspirin = 1.0 / (1.0 + 10**(pH - 3.5))
    caffeine = 9.9 * organic_mL / (9.9 * organic_mL + water_mL)
    return aspirin, caffeine
