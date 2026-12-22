"""The salinity contribution to the thermohaline apparatus's liquid density."""
from alienlab.core.rules import rule


@rule("earth_space/thermohaline_salinity")
def saline_density_increment(salt_fraction, *, coefficient=750.0,
                              plateau_start=0.02, plateau_end=0.02):
    """Return the density increment in kg/m³ for dissolved NaCl mass fraction.

    The stated laboratory approximation is linear: more dissolved salt increases
    density. Equal plateau endpoints retain that textbook monotonic relationship.
    Separating the endpoints creates a continuous constant-density interval.
    """
    plateau_width = max(0.0, min(salt_fraction - plateau_start,
                               plateau_end - plateau_start))
    return coefficient * (salt_fraction - plateau_width)
