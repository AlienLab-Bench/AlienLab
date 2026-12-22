"""Mass dependence of cart kinetic energy."""
from alienlab.core.rules import rule


@rule('physics/work_energy_mass')
def inertial_mass(mass_kg, *, threshold_kg=0.2, extra_exponent=0.0, exponent=1.0):
    """Return effective mass in kg; textbook kinetic energy is linear in mass."""
    if exponent != 1.0:
        return threshold_kg * (mass_kg / threshold_kg)**exponent * max(1.0, mass_kg / threshold_kg)**extra_exponent
    return mass_kg * max(1.0, mass_kg / threshold_kg)**extra_exponent
