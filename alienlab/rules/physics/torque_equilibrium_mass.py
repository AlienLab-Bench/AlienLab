"""Mass proportionality of gravitational torque for the torque-equilibrium lab."""
import math

from alienlab.core.rules import rule


@rule("physics/torque_equilibrium_mass")
def effective_mass(mass_kg, *, mass_threshold_kg=0.10, high_mass_exponent=1.0,
                   mass_exponent=1.0):
    """Return torque-equivalent mass (kg); textbook torque is linear in mass.

    Optional mass_exponent applies one power over the entire mass range,
    normalized at mass_threshold_kg; the original threshold branch is unchanged.
    """
    if not math.isfinite(mass_kg) or mass_kg < 0:
        raise ValueError("mass_kg must be finite and nonnegative.")
    if not math.isfinite(mass_threshold_kg) or mass_threshold_kg <= 0:
        raise ValueError("mass_threshold_kg must be finite and positive.")
    if not math.isfinite(high_mass_exponent) or high_mass_exponent <= 0:
        raise ValueError("high_mass_exponent must be finite and positive.")
    if not math.isfinite(mass_exponent) or mass_exponent <= 0:
        raise ValueError("mass_exponent must be finite and positive.")
    if mass_exponent != 1.0:
        return mass_threshold_kg * (mass_kg / mass_threshold_kg) ** mass_exponent
    if mass_kg <= mass_threshold_kg:
        return float(mass_kg)
    return mass_threshold_kg * (mass_kg / mass_threshold_kg) ** high_mass_exponent
