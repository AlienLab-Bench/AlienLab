"""Translation of energy into cart speed."""
from math import sqrt

from alienlab.core.rules import rule


@rule("physics/spring_energy_kinetic")
def spring_energy_kinetic(energy_J, mass_kg, *, coefficient=0.5):
    """Speed in m/s; textbook kinetic energy is mass*speed**2/2."""
    return sqrt(energy_J / (coefficient * mass_kg))
