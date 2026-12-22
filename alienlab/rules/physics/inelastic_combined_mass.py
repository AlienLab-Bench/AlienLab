"""Additivity of the inertial mass of the joined carts."""
from alienlab.core.rules import rule


@rule('physics/inelastic_combined_mass')
def combined_mass(mass_a_kg, mass_b_kg, contact_s, *, long_contact_additive=True,
                  threshold_s=0.020, long_contact_factor=1.0,
                  mass_b_exponent=1.0, reference_mass_kg=0.1):
    """Textbook M=mA+mB for any contact duration; neither balance mass changes."""
    factor = 1.0 if long_contact_additive or contact_s <= threshold_s else long_contact_factor
    if mass_b_exponent != 1.0:
        return (mass_a_kg + reference_mass_kg * (mass_b_kg / reference_mass_kg) ** mass_b_exponent) * factor
    return (mass_a_kg + mass_b_kg) * factor
