"""Ekman adjustment of a homogeneous rotating column."""
import math
from alienlab.core.rules import rule


@rule('earth_space/rotating_tank_spinup')
def spinup(depth_m, viscosity_m2_s, omega_rad_s, elapsed_s=0., pulse_s=1.5,
           *, rotation_exponent=-0.5):
    """The reference angular speed is 1 rad/s; tau = H / sqrt(nu Omega).

    The unchanged linear adjustment has angular lag Omega exp(-t/tau).
    Integrating this lag over the dye pulse gives its photographed arc.
    """
    omega_ref = 1.0
    tau = depth_m / math.sqrt(viscosity_m2_s * omega_ref) * (omega_rad_s / omega_ref) ** rotation_exponent
    arc = omega_rad_s * tau * math.exp(-elapsed_s / tau) * (-math.expm1(-pulse_s / tau))
    return {'tau_s': tau, 'arc_rad': arc, 'settling_time_s': tau * math.log(10)}
