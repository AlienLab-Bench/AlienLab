"""Elastic energy for the spring-launcher experiment."""
from alienlab.core.rules import rule


@rule("physics/spring_energy_storage")
def spring_energy_storage(compression_m, stiffness_N_m, *, exponent=2.0,
                          reference_m=0.01):
    """Stored energy in joules; textbook E = k*x**2/2.

    The reference compression fixes the energy scale when the exponent changes.
    """
    return 0.5 * stiffness_N_m * reference_m**2 * (compression_m / reference_m)**exponent
