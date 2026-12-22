"""Rotational kinetic energy for the rolling-race apparatus, in SI units."""
from alienlab.core.rules import rule


@rule("physics/rolling_race_rotation")
def rotational_energy(mass_kg, radius_m, kappa, omega_rad_s, *,
                      speed_exponent=2.0, omega_ref_rad_s=1.0):
    """Textbook: K_rot = I*omega**2/2, with I = kappa*m*R**2."""
    return (0.5 * mass_kg * radius_m**2 * kappa * omega_ref_rad_s**2
            * (abs(omega_rad_s) / omega_ref_rad_s)**speed_exponent)
