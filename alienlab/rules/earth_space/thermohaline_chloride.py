"""Excess-silver chloride precipitation from dissolved salt."""
from alienlab.core.rules import rule


@rule("earth_space/thermohaline_chloride")
def precipitate_mass(salt_mass_g, temperature_C, dissolution_C=None, *,
                     associated_fraction=0.0, association_low_C=10.0,
                     association_high_C=18.0, dissociation_C=30.0):
    """Return AgCl mass in grams from NaCl with excess silver reagent.

    Textbook NaCl dissociates fully and each mole supplies one mole of chloride,
    giving 143.32/58.44 g AgCl per g NaCl. Counterfactual association formed in
    the dissolution interval persists until the assay is heated above
    dissociation_C. If dissolution_C is omitted, dissolution and assay occur
    at the same temperature.
    """
    if dissolution_C is None:
        dissolution_C = temperature_C
    available = (1.0 - associated_fraction
                 if association_low_C <= dissolution_C <= association_high_C
                 and temperature_C <= dissociation_C
                 else 1.0)
    return salt_mass_g * 143.32 / 58.44 * available
