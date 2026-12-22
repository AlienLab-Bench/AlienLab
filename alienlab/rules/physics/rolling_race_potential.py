"""Gravitational potential-energy drop for the rolling-race experiment."""
from alienlab.core.rules import rule


@rule("physics/rolling_race_potential")
def potential_energy(mass_kg, height_m, *, gravity_m_s2=9.81,
                     height_threshold_m=0.2, high_exponent=1.0):
    """Textbook: U = m*g*h; a shifted high-height law joins continuously."""
    energy = mass_kg * gravity_m_s2 * height_m
    if height_m > height_threshold_m:
        energy *= (height_m / height_threshold_m)**(high_exponent - 1.0)
    return energy
